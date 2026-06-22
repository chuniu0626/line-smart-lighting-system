# 基於 LINE Bot 與 Raspberry Pi 之智慧照明控制系統

## 專題名稱

基於 LINE Bot 與 Raspberry Pi 之智慧照明控制系統

## 專題簡介

本專題利用 Raspberry Pi 5、Python 與 LINE Messaging API 建立一套智慧照明控制系統。

使用者可透過 LINE 官方帳號遠端控制家中燈具的開啟與關閉，並即時查詢燈具運作狀態。系統透過 Raspberry Pi GPIO 腳位控制 LED 燈，模擬智慧家庭照明設備，並提供實體按鈕作為緊急總開關。

本系統展示了物聯網（IoT）技術中「雲端通訊」、「遠端控制」、「即時回饋」以及「嵌入式系統控制」的整合應用。

---

## 研究動機

隨著智慧家庭技術逐漸普及，透過網路遠端控制家電已成為現代生活的重要應用之一。

傳統照明系統需要使用者親自操作開關，而智慧照明系統能透過網路平台即時控制設備，提高便利性與管理效率。

因此本專題選擇使用 LINE 作為人機互動介面，結合 Raspberry Pi 建立智慧照明控制系統，實現遠端燈光管理功能。

---

## 研究目的

1. 建立 LINE 與 Raspberry Pi 的通訊機制。
2. 實作遠端照明設備控制功能。
3. 建立設備狀態即時查詢功能。
4. 整合 GPIO 控制與網路通訊技術。
5. 展示智慧家庭照明系統的基本架構。

---

## 系統架構

使用者透過 LINE 傳送控制指令。

LINE Official Account 接收訊息後，透過 Webhook 傳送至 Flask 伺服器。

Flask 解析指令後控制 Raspberry Pi GPIO 腳位，進而控制 LED 燈的開關狀態。

系統同時回傳執行結果與設備狀態至 LINE。

系統流程如下：

LINE User

↓

LINE Official Account

↓

Webhook

↓

Flask Server

↓

Raspberry Pi GPIO

↓

LED Device

---

## 系統功能

### 客廳燈控制

* 開客廳燈
* 關客廳燈

### 廚房燈控制

* 開廚房燈
* 關廚房燈

### 全域控制

* 全開
* 全關

### 狀態查詢

查詢目前所有燈具的開啟與關閉狀態。

### 實體總開關

按下 Raspberry Pi 所接按鈕後，可切換燈具狀態。

---

## 使用技術

### 硬體設備

* Raspberry Pi 5
* LED × 2
* 按鈕開關 × 1
* 麵包板
* 杜邦線

### 軟體工具

* Python 3
* Flask
* gpiozero
* python-dotenv
* LINE Messaging API

---

## GPIO 腳位配置

| 裝置    | GPIO   |
| ----- | ------ |
| 客廳燈   | GPIO24 |
| 廚房燈   | GPIO18 |
| 總開關按鈕 | GPIO23 |

---

## LINE 指令說明

| 指令   | 功能       |
| ---- | -------- |
| 開客廳燈 | 開啟客廳燈    |
| 關客廳燈 | 關閉客廳燈    |
| 開廚房燈 | 開啟廚房燈    |
| 關廚房燈 | 關閉廚房燈    |
| 全開   | 開啟所有燈具   |
| 全關   | 關閉所有燈具   |
| 狀態   | 查詢所有燈具狀態 |

---



## 安裝與執行

### 1. 下載專案


git clone https://github.com/你的帳號/line-smart-lighting-system.git
cd line-smart-lighting-system


---

### 2. 安裝相依套件


pip install -r requirements.txt


---

### 3. 設定環境變數

請於專案根目錄建立 `.env` 檔案：


LINE_CHANNEL_ACCESS_TOKEN=YOUR_ACCESS_TOKEN
LINE_CHANNEL_SECRET=YOUR_CHANNEL_SECRET


---

### 4. 啟動服務

開啟兩個終端機視窗：

#### 視窗一：啟動 ngrok


ngrok http 5000


成功後會看到：


https://xxxxxxxx.ngrok-free.app


---

#### 視窗二：啟動 Flask 伺服器


python line_interactive.py


---

### 5. 設定 LINE Webhook

進入 LINE Developers Console：

1. 開啟 Messaging API
2. 找到 Webhook URL
3. 輸入：


https://xxxxxxxx.ngrok-free.app/callback


4. 啟用 Use Webhook
5. 點擊 Verify 驗證

完成後即可透過 LINE 控制照明設備。




## 系統展示

### 開啟客廳燈

使用者輸入：

開客廳燈


系統回覆：


客廳燈已成功開啟。


---

### 查詢狀態

使用者輸入：

狀態

系統回覆：


智慧照明系統狀態

客廳燈： 開啟
廚房燈： 關閉

目前共有 1/2 個燈具正在運作


---

## 未來發展方向

本系統目前以 LED 模擬家庭照明設備，未來可擴充至：

* 溫濕度感測
* 光照感測
* 自動化排程控制
* 用電量統計
* 手機 App 控制


---

## 專題成果

本專題成功實現：

* LINE 與 Raspberry Pi 通訊
* GPIO 控制 LED
* 遠端燈具控制
* 即時設備狀態查詢
* 實體按鈕切換功能

驗證了智慧家庭照明控制系統的可行性。

---

## 專題成員

1120427 蔡承佑
1120413方如均

