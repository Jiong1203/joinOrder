"""
報名管理 API
"""
from flask import request, jsonify
from datetime import datetime
from app.api import api_bp
from app import db
from app.models.registration import Registration
from app.models.event import Event
from app.models.user import User


@api_bp.route('/events/<int:event_id>/registrations', methods=['GET'])
def get_registrations(event_id):
    """取得活動的報名列表"""
    event = Event.query.get_or_404(event_id)
    
    registrations = Registration.query.filter_by(event_id=event_id)\
        .order_by(Registration.registered_at.asc()).all()
    
    return jsonify({
        'success': True,
        'data': {
            'event': event.to_dict(),
            'registrations': [reg.to_dict() for reg in registrations]
        }
    })


@api_bp.route('/events/<int:event_id>/registrations', methods=['POST'])
def create_registration(event_id):
    """報名活動"""
    event = Event.query.get_or_404(event_id)
    data = request.get_json()
    
    user_id = data.get('user_id')
    if not user_id:
        return jsonify({
            'success': False,
            'error': {
                'code': 'VALIDATION_ERROR',
                'message': '缺少 user_id'
            }
        }), 400
    
    # 檢查活動狀態
    if event.status not in ['招募中', '額滿']:
        return jsonify({
            'success': False,
            'error': {
                'code': 'INVALID_STATUS',
                'message': f'活動狀態為 {event.status}，無法報名'
            }
        }), 400
    
    # 檢查是否已報名
    existing = Registration.query.filter_by(
        event_id=event_id,
        user_id=user_id
    ).filter(Registration.status.in_(['正取', '候補'])).first()
    
    if existing:
        return jsonify({
            'success': False,
            'error': {
                'code': 'ALREADY_REGISTERED',
                'message': '您已經報名此活動'
            }
        }), 400
    
    # 確保使用者存在
    user = User.query.get(user_id)
    if not user:
        user = User(user_id=user_id, display_name=data.get('display_name', '未知使用者'))
        db.session.add(user)
    
    # 建立報名記錄
    registration = Registration(
        event_id=event_id,
        user_id=user_id,
        notes=data.get('notes')
    )
    
    # 判斷是否額滿（檢查當前正取人數）
    current_confirmed_count = Registration.query.filter_by(
        event_id=event_id,
        status='正取'
    ).count()
    
    if current_confirmed_count >= event.max_participants:
        registration.status = '候補'
        # TODO: 計算候補順位
    else:
        registration.status = '正取'
    
    db.session.add(registration)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': registration.to_dict(),
        'message': f'報名成功，狀態：{registration.status}'
    }), 201


@api_bp.route('/registrations/<int:registration_id>', methods=['DELETE'])
def cancel_registration(registration_id):
    """取消報名"""
    registration = Registration.query.get_or_404(registration_id)
    event = registration.event
    
    # 檢查是否可以取消
    if event.status == '截止':
        return jsonify({
            'success': False,
            'error': {
                'code': 'CANNOT_CANCEL',
                'message': '活動已截止，無法取消報名'
            }
        }), 400
    
    registration.status = '取消'
    db.session.commit()
    
    # TODO: 處理候補遞補邏輯
    
    return jsonify({
        'success': True,
        'message': '取消報名成功'
    })


@api_bp.route('/registrations/<int:registration_id>/position', methods=['PUT'])
def adjust_position(registration_id):
    """調整候補順位（團長操作）"""
    registration = Registration.query.get_or_404(registration_id)
    data = request.get_json()
    
    new_position = data.get('position')
    operator_id = data.get('operator_id')  # 團長 user_id
    
    if new_position is None:
        return jsonify({
            'success': False,
            'error': {
                'code': 'VALIDATION_ERROR',
                'message': '缺少 position 參數'
            }
        }), 400
    
    registration.position = new_position
    registration.is_manual_adjustment = True
    registration.adjusted_by = operator_id
    registration.adjusted_at = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': registration.to_dict(),
        'message': '順位調整成功'
    })

