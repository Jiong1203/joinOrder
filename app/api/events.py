"""
活動管理 API
"""
from flask import request, jsonify
from app.api import api_bp
from app import db
from app.models.event import Event
from app.models.team import Team


@api_bp.route('/events', methods=['GET'])
def get_events():
    """取得活動列表"""
    team_id = request.args.get('team_id', type=int)
    status = request.args.get('status')
    
    query = Event.query
    if team_id:
        query = query.filter_by(team_id=team_id)
    if status:
        query = query.filter_by(status=status)
    
    events = query.order_by(Event.event_date.desc()).all()
    
    return jsonify({
        'success': True,
        'data': [event.to_dict() for event in events]
    })


@api_bp.route('/events/<int:event_id>', methods=['GET'])
def get_event(event_id):
    """取得單一活動"""
    event = Event.query.get_or_404(event_id)
    return jsonify({
        'success': True,
        'data': event.to_dict()
    })


@api_bp.route('/events', methods=['POST'])
def create_event():
    """建立活動"""
    data = request.get_json()
    
    # 基本驗證
    required_fields = ['team_id', 'title', 'event_date', 'max_participants']
    for field in required_fields:
        if field not in data:
            return jsonify({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': f'缺少必要欄位: {field}'
                }
            }), 400
    
    event = Event(
        team_id=data['team_id'],
        title=data['title'],
        event_date=data['event_date'],
        event_time=data.get('event_time'),
        location=data.get('location'),
        max_participants=data['max_participants'],
        fee=data.get('fee', 0),
        status=data.get('status', '草稿'),
        custom_fields=data.get('custom_fields')
    )
    
    db.session.add(event)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': event.to_dict(),
        'message': '活動建立成功'
    }), 201


@api_bp.route('/events/<int:event_id>', methods=['PUT'])
def update_event(event_id):
    """更新活動"""
    event = Event.query.get_or_404(event_id)
    data = request.get_json()
    
    # 更新欄位
    updatable_fields = ['title', 'event_date', 'event_time', 'location', 
                       'max_participants', 'fee', 'status', 'custom_fields']
    for field in updatable_fields:
        if field in data:
            setattr(event, field, data[field])
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': event.to_dict(),
        'message': '活動更新成功'
    })


@api_bp.route('/events/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    """刪除活動"""
    event = Event.query.get_or_404(event_id)
    db.session.delete(event)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': '活動刪除成功'
    })


@api_bp.route('/events/<int:event_id>/publish', methods=['POST'])
def publish_event(event_id):
    """發布活動（將狀態改為招募中）"""
    event = Event.query.get_or_404(event_id)
    
    if event.status != '草稿':
        return jsonify({
            'success': False,
            'error': {
                'code': 'INVALID_STATUS',
                'message': f'活動狀態為 {event.status}，無法發布'
            }
        }), 400
    
    event.status = '招募中'
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': event.to_dict(),
        'message': '活動發布成功'
    })

