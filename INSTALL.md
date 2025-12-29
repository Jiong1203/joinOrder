# 安裝說明

## 一般安裝

直接執行以下命令即可：

```bash
pip install -r requirements.txt
```

`line-bot-sdk` 是純 Python 套件，通常不需要編譯器即可安裝。

## 特殊情況

### 如果遇到編譯錯誤

某些套件（如 `psycopg2-binary`）可能需要編譯器。如果遇到編譯錯誤：

1. **安裝 Microsoft Visual C++ Build Tools**
   - 訪問：https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - 下載並執行安裝程式
   - 勾選「C++ 建置工具」工作負載

2. **重新安裝依賴**
   ```bash
   pip install -r requirements.txt
   ```

### PostgreSQL 支援（生產環境）

如果需要使用 PostgreSQL（生產環境），需要安裝 `psycopg2-binary`：

```bash
pip install psycopg2-binary
```

**注意：** `psycopg2-binary` 可能需要編譯器。如果安裝失敗，請先安裝 Visual C++ Build Tools。

## 注意事項

- **開發環境**：使用 SQLite，不需要 `psycopg2-binary`
- **生產環境**：使用 PostgreSQL 時才需要 `psycopg2-binary`
- **LINE Bot SDK**：通常可以直接安裝，不需要編譯器

## 驗證安裝

安裝完成後，可以執行以下命令驗證：

```bash
python -c "import flask; print('Flask OK')"
python -c "import linebot; print('LINE Bot SDK OK')"
python -c "import sqlalchemy; print('SQLAlchemy OK')"
```

