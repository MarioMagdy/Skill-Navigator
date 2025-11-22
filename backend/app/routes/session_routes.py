from flask import Blueprint, request, jsonify
from ..db.session import db
from ..models import Session

session_bp = Blueprint('session', __name__)


@session_bp.route('/session', methods=['POST'])
def create_session():
    data = request.get_json() or {}
    session = Session(
        age=data.get('age'),
        country=data.get('country'),
        education_level=data.get('education_level'),
        previous_major=data.get('previous_major'),
        status='started'
    )
    db.session.add(session)
    db.session.commit()
    return jsonify({'session_id': str(session.id)})
