"""
操作紀錄 API
"""
from flask import request, jsonify
from app.api import api_bp
from app.models.action_log import ActionLog
from app.models.event import Event


@api_bp.route('/events/<int:event_id>/logs', methods=['GET'])
def get_event_logs(event_id):
    """取得活動的操作紀錄"""
    event = Event.query.get_or_404(event_id)
    
    logs = ActionLog.query.filter_by(event_id=event_id)\
        .order_by(ActionLog.created_at.desc()).all()
    
    return jsonify({
        'success': True,
        'data': {
            'event_id': event_id,
            'logs': [log.to_dict() for log in logs]
        }
    })


@api_bp.route('/users/<user_id>/logs', methods=['GET'])
def get_user_logs(user_id):
    """取得使用者的操作紀錄"""
    logs = ActionLog.query.filter_by(operator_id=user_id)\
        .order_by(ActionLog.created_at.desc()).limit(100).all()
    
    return jsonify({
        'success': True,
        'data': {
            'user_id': user_id,
            'logs': [log.to_dict() for log in logs]
        }
    })

