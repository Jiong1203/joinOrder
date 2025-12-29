"""
團隊模型
"""
from app import db
from datetime import datetime


class Team(db.Model):
    """團隊資料表"""
    __tablename__ = 'teams'
    
    team_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255), nullable=False)
    line_group_id = db.Column(db.String(255), unique=True)  # LINE 群組 ID
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 關聯
    events = db.relationship('Event', backref='team', lazy='dynamic')
    organizers = db.relationship('TeamOrganizer', backref='team', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Team {self.team_id}: {self.name}>'
    
    def to_dict(self):
        """轉換為字典格式"""
        return {
            'team_id': self.team_id,
            'name': self.name,
            'line_group_id': self.line_group_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'organizers': [org.user_id for org in self.organizers]
        }


class TeamOrganizer(db.Model):
    """團隊管理者關聯表（多對多）"""
    __tablename__ = 'team_organizers'
    
    team_id = db.Column(db.Integer, db.ForeignKey('teams.team_id'), primary_key=True)
    user_id = db.Column(db.String(255), db.ForeignKey('users.user_id'), primary_key=True)
    
    def __repr__(self):
        return f'<TeamOrganizer team_id={self.team_id}, user_id={self.user_id}>'

