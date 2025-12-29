# 通用型運動揪團 LINE BOT

> 以 LINE 群組為核心入口，結合 BOT + LIFF 的嚴謹活動管理系統

## 專案簡介

這是一個基於 Python Flask 開發的 LINE Bot 應用程式，主要功能為協助運動群組進行活動報名與管理。

## 技術架構

- **後端框架**: Flask 3.0+
- **資料庫 ORM**: SQLAlchemy 2.0+
- **資料庫**: SQLite (開發) / PostgreSQL (生產)
- **LINE Bot SDK**: line-bot-sdk 3.5.0
- **資料驗證**: Pydantic 2.5.2

## 專案結構

```
joinOrder/
├── app/
│   ├── __init__.py              # Flask app 初始化
│   ├── models/                   # 資料模型
│   │   ├── user.py
│   │   ├── team.py
│   │   ├── event.py
│   │   ├── registration.py
│   │   └── action_log.py
│   ├── services/                 # 業務邏輯層
│   ├── api/                      # API 路由
│   │   ├── events.py
│   │   ├── registrations.py
│   │   ├── teams.py
│   │   └── actions.py
│   ├── line_bot/                 # LINE Bot 處理
│   │   ├── handlers.py
│   │   └── flex_messages.py
│   ├── utils/                    # 工具函數
│   └── database/                 # 資料庫相關
├── config.py                     # 設定檔
├── requirements.txt              # 依賴套件
├── run.py                        # 啟動腳本
└── README.md
```

## 安裝與設定

### 1. 安裝依賴套件

```bash
pip install -r requirements.txt
```

**注意：** 如果遇到安裝問題，請參考 [INSTALL.md](./INSTALL.md) 的詳細說明。

### 2. 設定環境變數

複製 `.env.example` 並重新命名為 `.env`，然後填入您的 LINE Bot 憑證：

```bash
cp .env.example .env
```

編輯 `.env` 檔案，填入以下資訊：
- `LINE_CHANNEL_ACCESS_TOKEN`: LINE Bot Channel Access Token
- `LINE_CHANNEL_SECRET`: LINE Bot Channel Secret
- `LIFF_ID`: LIFF App ID（可選）
- `SECRET_KEY`: Flask 密鑰（生產環境請使用強密鑰）

### 3. 初始化資料庫

```bash
# 使用 Flask-Migrate 建立資料庫遷移
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

或直接執行應用程式（開發環境會自動建立資料表）：

```bash
python run.py
```

## 執行應用程式

### 開發環境

```bash
python run.py
```

應用程式將在 `http://localhost:5000` 啟動。

### Webhook 設定

1. 在 LINE Developers Console 設定 Webhook URL：
   ```
   https://your-domain.com/webhook/callback
   ```

2. 本地開發可使用 ngrok：
   ```bash
   ngrok http 5000
   ```
   然後將 ngrok 提供的 HTTPS URL 設定到 LINE Webhook。

## API 端點

### 活動管理
- `GET /api/events` - 取得活動列表
- `POST /api/events` - 建立活動
- `GET /api/events/{event_id}` - 取得單一活動
- `PUT /api/events/{event_id}` - 更新活動
- `DELETE /api/events/{event_id}` - 刪除活動
- `POST /api/events/{event_id}/publish` - 發布活動

### 報名管理
- `GET /api/events/{event_id}/registrations` - 取得報名列表
- `POST /api/events/{event_id}/registrations` - 報名活動
- `DELETE /api/registrations/{registration_id}` - 取消報名
- `PUT /api/registrations/{registration_id}/position` - 調整順位

### 團隊管理
- `GET /api/teams` - 取得團隊列表
- `POST /api/teams` - 建立團隊
- `GET /api/teams/{team_id}` - 取得單一團隊

### 操作紀錄
- `GET /api/events/{event_id}/logs` - 取得活動操作紀錄
- `GET /api/users/{user_id}/logs` - 取得使用者操作紀錄

## 開發進度

### ✅ 已完成
- [x] 專案結構建立
- [x] 資料庫模型設計
- [x] 基礎 API 框架
- [x] LINE Bot Webhook 處理基礎

### 🚧 進行中
- [ ] 報名與候補邏輯實作
- [ ] ESM (Event Status Message) 完整實作
- [ ] 群組訊息處理
- [ ] 關鍵字指令處理

### 📋 待開發
- [ ] 團長管理介面 (LIFF)
- [ ] 操作紀錄系統
- [ ] 費用管理功能
- [ ] 測試覆蓋

## 相關文件

- [需求與系統設計總覽](./通用型運動揪團_line_bot－第一版需求與系統設計總覽.md)
- [技術架構設計](./技術架構設計.md)

## 授權

本專案為內部專案。

