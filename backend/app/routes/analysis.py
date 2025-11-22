from flask import Blueprint, request, jsonify, abort
from ..models import Session, AnalysisResult, Answer, GameAttempt, Question
from ..services.scoring_service import build_user_scores
from ..services.gemini_service import GeminiService
from ..services.career_service import load_careers
from ..db.session import db

analysis_bp = Blueprint('analysis', __name__, url_prefix='/analysis')


def serialize_answer(ans: Answer, questions):
    question = next((q for q in questions if q.id == ans.question_id), None)
    return {'question_id': ans.question_id, 'value': ans.value, 'tags': question.tags if question else []}


@analysis_bp.route('/run', methods=['POST'])
def run_analysis():
    data = request.get_json() or {}
    session_id = data.get('session_id')
    session = Session.query.get(session_id)
    if not session:
        abort(404, description='Session not found')

    answers = Answer.query.filter_by(session_id=session.id).all()
    questions = Question.query.all()
    game_attempts = GameAttempt.query.filter_by(session_id=session.id).all()

    answers_serialized = [serialize_answer(a, questions) for a in answers]
    games_serialized = [
        {
            'game_id': g.game_id,
            'performance_score': g.performance_score,
            'enjoyment_score': g.enjoyment_score,
            'raw_data': g.raw_data
        } for g in game_attempts
    ]

    user_profile = {
        'age': session.age,
        'country': session.country,
        'education_level': session.education_level,
        'previous_major': session.previous_major
    }

    careers = load_careers()
    user_scores = build_user_scores(answers_serialized, games_serialized, careers)

    gemini = GeminiService()
    ai_response = gemini.generate_recommendations(user_profile, user_scores, careers)

    result = AnalysisResult(session_id=session.id, user_profile_json=user_profile, user_scores_json=user_scores, ai_response_json=ai_response)
    db.session.add(result)
    session.status = 'analyzed'
    db.session.commit()
    return jsonify(ai_response)


@analysis_bp.route('/results/<session_id>', methods=['GET'])
def get_results(session_id):
    result = AnalysisResult.query.filter_by(session_id=session_id).order_by(AnalysisResult.created_at.desc()).first()
    if not result:
        abort(404, description='Result not found')
    return jsonify(result.ai_response_json)
