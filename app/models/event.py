"""
活動模型
"""
from app import db
from datetime import datetime, date, time
import json


class Event(db.Model):
    """活動資料表"""
    __tablename__ = 'events'
    
    event_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.team_id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    event_date = db.Column(db.Date, nullable=False)
    event_time = db.Column(db.Time)
    location = db.Column(db.String(255))
    max_participants = db.Column(db.Integer, nullable=False)
    fee = db.Column(db.Numeric(10, 2), default=0)
    status = db.Column(db.String(20), default='草稿')  # 草稿/招募中/額滿/截止/進行中/已結束/取消
    custom_fields = db.Column(db.JSON)  # 擴充欄位（SQLite 使用 TEXT，PostgreSQL 使用 JSONB）
    esm_message_id = db.Column(db.String(255))  # 官方狀態訊息 ID
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 關聯
    registrations = db.relationship('Registration', backref='event', lazy='dynamic', cascade='all, delete-orphan')
    action_logs = db.relationship('ActionLog', backref='event', lazy='dynamic')
    
    def __repr__(self):
        return f'<Event {self.event_id}: {self.title}>'
    
    def to_dict(self):
        """轉換為字典格式"""
        return {
            'event_id': self.event_id,
            'team_id': self.team_id,
            'title': self.title,
            'event_date': self.event_date.isoformat() if self.event_date else None,
            'event_time': self.event_time.strftime('%H:%M:%S') if self.event_time else None,
            'location': self.location,
            'max_participants': self.max_participants,
            'fee': float(self.fee) if self.fee else 0,
            'status': self.status,
            'custom_fields': self.custom_fields,
            'esm_message_id': self.esm_message_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def get_registered_count(self):
        """取得已報名正取人數"""
        return self.registrations.filter_by(status='正取').count()
    
    def get_waitlist_count(self):
        """取得候補人數"""
        return self.registrations.filter_by(status='候補').count()
    
    def is_full(self):
        """檢查是否額滿"""
        return self.get_registered_count() >= self.max_participants

