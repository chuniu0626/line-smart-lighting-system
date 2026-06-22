import os
from flask import Flask, request, abort
from dotenv import load_dotenv

from gpiozero import LED, Button

from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

# =========================
# 載入 LINE BOT 金鑰
# =========================

load_dotenv()

line_bot_api = LineBotApi(
    os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
)

handler = WebhookHandler(
    os.getenv('LINE_CHANNEL_SECRET')
)

app = Flask(__name__)

# =========================
# GPIO 設定
# =========================

living_room_led = LED(24)   # 客廳燈
kitchen_led = LED(18)       # 廚房燈

master_button = Button(
    23,
    bounce_time=0.3
)

# =========================
# 實體按鈕：單獨控制廚房燈（切換狀態）
# =========================
def kitchen_button_pressed():
    # toggle() 會讓亮變暗、暗變亮
    kitchen_led.toggle()
    
    status_str = "開啟" if kitchen_led.is_active else "關閉"
    print(f"[硬體日誌] 現場按下了【廚房開關】，目前廚房燈狀態改為：{status_str}")

# 綁定廚房開關事件
master_button.when_pressed = kitchen_button_pressed

# =========================
# LINE Webhook
# =========================

@app.route("/callback", methods=["POST"])
def callback():

    signature = request.headers["X-Line-Signature"]

    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)

    except InvalidSignatureError:
        abort(400)

    return "OK"

# =========================
# 訊息處理
# =========================

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):

    user_msg = event.message.text.strip()

    # -------------------------
    # 開客廳燈
    # -------------------------

    if user_msg == "開客廳燈":

        if living_room_led.is_active:

            reply = (
                " 客廳燈目前已經是開啟狀態。"
            )

        else:

            living_room_led.on()

            reply = (
                " 客廳燈已成功開啟。"
            )

    # -------------------------
    # 關客廳燈
    # -------------------------

    elif user_msg == "關客廳燈":

        if not living_room_led.is_active:

            reply = (
                " 客廳燈目前已經是關閉狀態。"
            )

        else:

            living_room_led.off()

            reply = (
                " 客廳燈已成功關閉。"
            )

    # -------------------------
    # 開廚房燈
    # -------------------------

    elif user_msg == "開廚房燈":

        if kitchen_led.is_active:

            reply = (
                " 廚房燈目前已經是開啟狀態。"
            )

        else:

            kitchen_led.on()

            reply = (
                " 廚房燈已成功開啟。"
            )

    # -------------------------
    # 關廚房燈
    # -------------------------

    elif user_msg == "關廚房燈":

        if not kitchen_led.is_active:

            reply = (
                " 廚房燈目前已經是關閉狀態。"
            )

        else:

            kitchen_led.off()

            reply = (
                " 廚房燈已成功關閉。"
            )

    # -------------------------
    # 全開
    # -------------------------

    elif user_msg == "全開":

        changed = []

        if not living_room_led.is_active:
            living_room_led.on()
            changed.append("客廳燈")

        if not kitchen_led.is_active:
            kitchen_led.on()
            changed.append("廚房燈")

        if len(changed) == 0:

            reply = (
                " 目前所有燈具皆已開啟。"
            )

        else:

            reply = (
                " 已開啟：" +
                "、".join(changed)
            )

    # -------------------------
    # 全關
    # -------------------------

    elif user_msg == "全關":

        changed = []

        if living_room_led.is_active:
            living_room_led.off()
            changed.append("客廳燈")

        if kitchen_led.is_active:
            kitchen_led.off()
            changed.append("廚房燈")

        if len(changed) == 0:

            reply = (
                " 目前所有燈具皆已關閉。"
            )

        else:

            reply = (
                " 已關閉：" +
                "、".join(changed)
            )

    # -------------------------
    # 狀態查詢
    # -------------------------

    elif user_msg == "狀態":

        lr_status = (
            " 開啟"
            if living_room_led.is_active
            else " 關閉"
        )

        kt_status = (
            "開啟"
            if kitchen_led.is_active
            else " 關閉"
        )

        opened_count = 0

        if living_room_led.is_active:
            opened_count += 1

        if kitchen_led.is_active:
            opened_count += 1

        reply = (
            f"客廳燈：{lr_status}\n"
            f"廚房燈：{kt_status}\n\n"
            f"目前共有 {opened_count}/2 個燈具正在運作"
        )

    # -------------------------
    # 未知指令
    # -------------------------

    else:

        reply = (
            "可使用以下指令：\n\n"
            "開客廳燈\n"
            "關客廳燈\n\n"
            "開廚房燈\n"
            "關廚房燈\n\n"
            "全開\n"
            "全關\n\n"
            "狀態"
        )

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply)
    )

# =========================
# 啟動 Flask
# =========================

if __name__ == "__main__":

    print("智慧照明系統啟動中...")

    app.run(
        host="0.0.0.0",
        port=5000,
        threaded=True
    )