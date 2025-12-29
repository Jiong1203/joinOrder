"""
報名模型
"""
from app import db
from datetime import datetime


class Registration(db.Model):
    """報名資料表（核心）"""
    __tablename__ = 'registrations'
    
    registration_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    event_id = db.Column(db.Integer, db.ForeignKey('events.event_id'), nullable=False)
    user_id = db.Column(db.String(255), db.ForeignKey('users.user_id'), nullable=False)
    registered_at = db.Column(db.DateTime, default=datetime.utcnow)  # 報名時間（排序依據）
    status = db.Column(db.String(20), default='正取')  # 正取/候補/取消/強制取消
    position = db.Column(db.Integer)  # 順位（候補用）
    is_manual_adjustment = db.Column(db.Boolean, default=False)  # 是否人工調整
    adjusted_by = db.Column(db.String(255), db.ForeignKey('users.user_id'))  # 調整者
    adjusted_at = db.Column(db.DateTime)  # 調整時間
    notes = db.Column(db.Text)  # 備註
    
    def __repr__(self):
        return f'<Registration {self.registration_id}: event={self.event_id}, user={self.user_id}, status={self.status}>'
    
    def to_dict(self):
        """轉換為字典格式"""
        return {
            'registration_id': self.registration_id,
            'event_id': self.event_id,
            'user_id': self.user_id,
            'registered_at': self.registered_at.isoformat() if self.registered_at else None,
            'status': self.status,
            'position': self.position,
            'is_manual_adjustment': self.is_manual_adjustment,
            'adjusted_by': self.adjusted_by,
            'adjusted_at': self.adjusted_at.isoformat() if self.adjusted_at else None,
            'notes': self.notes
        }

