"""
操作紀錄模型
"""
from app import db
from datetime import datetime
import json


class ActionLog(db.Model):
    """操作紀錄資料表"""
    __tablename__ = 'action_logs'
    
    action_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    action_type = db.Column(db.String(50), nullable=False)  # 報名/取消/調整順位/強制取消等
    operator_type = db.Column(db.String(20))  # 系統/團長
    operator_id = db.Column(db.String(255), db.ForeignKey('users.user_id'))  # 操作者 user_id
    target_type = db.Column(db.String(20))  # 活動/報名/使用者
    target_id = db.Column(db.String(255))  # 目標 ID
    event_id = db.Column(db.Integer, db.ForeignKey('events.event_id'))
    details = db.Column(db.JSON)  # 詳細資訊（SQLite 使用 TEXT，PostgreSQL 使用 JSONB）
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ActionLog {self.action_id}: {self.action_type} by {self.operator_id}>'
    
    def to_dict(self):
        """轉換為字典格式"""
        return {
            'action_id': self.action_id,
            'action_type': self.action_type,
            'operator_type': self.operator_type,
            'operator_id': self.operator_id,
            'target_type': self.target_type,
            'target_id': self.target_id,
            'event_id': self.event_id,
            'details': self.details,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @staticmethod
    def create_log(action_type, operator_type, operator_id, target_type, target_id, event_id=None, details=None):
        """建立操作紀錄的便利方法"""
        log = ActionLog(
            action_type=action_type,
            operator_type=operator_type,
            operator_id=operator_id,
            target_type=target_type,
            target_id=target_id,
            event_id=event_id,
            details=details or {}
        )
        db.session.add(log)
        return log

