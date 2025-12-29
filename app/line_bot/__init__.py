"""
LINE Bot 處理模組
"""
from flask import Blueprint

line_bot_bp = Blueprint('line_bot', __name__)

# 匯入處理器（避免循環匯入）
from app.line_bot import handlers

