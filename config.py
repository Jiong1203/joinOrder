"""
應用程式設定檔
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 載入環境變數
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)


class Config:
    """基礎設定類別"""
    # Flask 設定
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # LINE Bot 設定
    LINE_CHANNEL_ACCESS_TOKEN = os.getenv('LINE_CHANNEL_ACCESS_TOKEN', '')
    LINE_CHANNEL_SECRET = os.getenv('LINE_CHANNEL_SECRET', '')
    LIFF_ID = os.getenv('LIFF_ID', '')
    
    # 資料庫設定
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///joinorder.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False  # 設定為 True 可看到 SQL 查詢日誌
    
    # 時區設定
    TIMEZONE = os.getenv('TIMEZONE', 'Asia/Taipei')
    
    # 其他設定
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB


class DevelopmentConfig(Config):
    """開發環境設定"""
    DEBUG = True
    SQLALCHEMY_ECHO = True


class ProductionConfig(Config):
    """生產環境設定"""
    DEBUG = False
    SQLALCHEMY_ECHO = False


# 設定字典
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

