from flask import Blueprint, jsonify, request, abort
from ..db.session import db
from ..models import Game, GameAttempt, Session


games_bp = Blueprint('games', __name__, url_prefix='/games')


def seed_games():
    if Game.query.count() == 0:
        base_games = [
            Game(id='g1_logic_debugger', title='Logic Debugger', description='Fix the pseudo-code', timer_seconds=60, career_tags=['software_engineer'], config_json={'options': ['Fix loop', 'Change variable']}),
            Game(id='g2_pattern_insight', title='Pattern & Insight', description='Find insights', timer_seconds=60, career_tags=['data_analyst'], config_json={'question': 'Which bar is highest?'})
        ]
        db.session.bulk_save_objects(base_games)
        db.session.commit()


def get_games():
    seed_games()
    return Game.query.all()


@games_bp.route('/definitions', methods=['GET'])
def game_definitions():
    games = get_games()
    return jsonify([
        {
            'id': g.id,
            'title': g.title,
            'description': g.description,
            'timer_seconds': g.timer_seconds,
            'career_tags': g.career_tags,
            'config': g.config_json
        } for g in games
    ])


@games_bp.route('/<game_id>/results', methods=['POST'])
def submit_game(game_id):
    data = request.get_json() or {}
    session_id = data.get('session_id')
    session = Session.query.get(session_id)
    if not session:
        abort(404, description='Session not found')
    attempt = GameAttempt(
        session_id=session.id,
        game_id=game_id,
        performance_score=data.get('performance_score', 0),
        enjoyment_score=data.get('enjoyment_score', 0),
        raw_data=data.get('raw_data', {})
    )
    db.session.add(attempt)
    session.status = 'completed_games'
    db.session.commit()
    return jsonify({'status': 'recorded'})
