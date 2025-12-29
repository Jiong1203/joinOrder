"""
使用者模型
"""
from app import db
from datetime import datetime


class User(db.Model):
    """使用者資料表"""
    __tablename__ = 'users'
    
    user_id = db.Column(db.String(255), primary_key=True)  # LINE userId
    display_name = db.Column(db.String(255))
    status = db.Column(db.String(20), default='正常')  # 正常/觀察/封鎖
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 關聯
    registrations = db.relationship('Registration', backref='user', lazy='dynamic')
    organized_teams = db.relationship('TeamOrganizer', backref='user', lazy='dynamic')
    action_logs = db.relationship('ActionLog', backref='operator_user', lazy='dynamic', foreign_keys='ActionLog.operator_id')
    
    def __repr__(self):
        return f'<User {self.user_id}: {self.display_name}>'
    
    def to_dict(self):
        """轉換為字典格式"""
        return {
            'user_id': self.user_id,
            'display_name': self.display_name,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

