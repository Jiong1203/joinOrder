"""
Flask 應用程式初始化
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import config
import os

# 初始化擴充套件
db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name=None):
    """
    應用程式工廠函數
    
    Args:
        config_name: 設定名稱（development/production），預設從環境變數讀取
    """
    app = Flask(__name__)
    
    # 載入設定
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    app.config.from_object(config[config_name])
    
    # 初始化擴充套件
    db.init_app(app)
    migrate.init_app(app, db)
    
    # 註冊 Blueprint
    from app.api import api_bp
    from app.line_bot import line_bot_bp
    
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(line_bot_bp, url_prefix='/webhook')
    
    # 匯入 LINE Bot 處理器（觸發裝飾器註冊）
    import app.line_bot.handlers  # noqa: F401
    
    # 建立資料表（僅在開發環境）
    with app.app_context():
        if config_name == 'development':
            db.create_all()
    
    return app

