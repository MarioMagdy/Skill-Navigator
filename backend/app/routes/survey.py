from flask import Blueprint, jsonify, request, abort
from ..db.session import db
from ..models import Question, Answer, Session

survey_bp = Blueprint('survey', __name__, url_prefix='/survey')


def get_or_seed_questions(section):
    if Question.query.filter_by(section=section).count() == 0:
        sample = [
            Question(id=f"{section}_q1", section=section, type='likert_1_5', text_en=f"How do you feel about {section}?", tags=[section]),
            Question(id=f"{section}_q2", section=section, type='likert_1_5', text_en=f"Rate your confidence in {section}", tags=[section])
        ]
        db.session.bulk_save_objects(sample)
        db.session.commit()
    return Question.query.filter_by(section=section).all()


@survey_bp.route('/<section>', methods=['GET'])
def get_survey(section):
    questions = get_or_seed_questions(section)
    return jsonify([
        {
            'id': q.id,
            'section': q.section,
            'type': q.type,
            'text_en': q.text_en,
            'tags': q.tags
        } for q in questions
    ])


@survey_bp.route('/<section>/answers', methods=['POST'])
def submit_answers(section):
    data = request.get_json() or {}
    session_id = data.get('session_id')
    answers = data.get('answers', [])
    session = Session.query.get(session_id)
    if not session:
        abort(404, description='Session not found')
    for ans in answers:
        entry = Answer(session_id=session.id, question_id=ans.get('question_id'), value=ans.get('value'))
        db.session.add(entry)
    session.status = f"completed_{section}"
    db.session.commit()
    return jsonify({'status': 'ok'})
