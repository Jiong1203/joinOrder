"""
API 路由模組
"""
from flask import Blueprint

api_bp = Blueprint('api', __name__)

# 匯入路由（避免循環匯入）
from app.api import events, registrations, teams, actions

