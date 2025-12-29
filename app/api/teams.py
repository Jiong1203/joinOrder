"""
團隊管理 API
"""
from flask import request, jsonify
from app.api import api_bp
from app import db
from app.models.team import Team, TeamOrganizer


@api_bp.route('/teams', methods=['GET'])
def get_teams():
    """取得團隊列表"""
    teams = Team.query.all()
    return jsonify({
        'success': True,
        'data': [team.to_dict() for team in teams]
    })


@api_bp.route('/teams/<int:team_id>', methods=['GET'])
def get_team(team_id):
    """取得單一團隊"""
    team = Team.query.get_or_404(team_id)
    return jsonify({
        'success': True,
        'data': team.to_dict()
    })


@api_bp.route('/teams', methods=['POST'])
def create_team():
    """建立團隊"""
    data = request.get_json()
    
    required_fields = ['name', 'line_group_id']
    for field in required_fields:
        if field not in data:
            return jsonify({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': f'缺少必要欄位: {field}'
                }
            }), 400
    
    team = Team(
        name=data['name'],
        line_group_id=data['line_group_id']
    )
    
    db.session.add(team)
    db.session.commit()
    
    # 如果有指定管理者，建立關聯
    if 'organizer_ids' in data:
        for user_id in data['organizer_ids']:
            organizer = TeamOrganizer(team_id=team.team_id, user_id=user_id)
            db.session.add(organizer)
        db.session.commit()
    
    return jsonify({
        'success': True,
        'data': team.to_dict(),
        'message': '團隊建立成功'
    }), 201

