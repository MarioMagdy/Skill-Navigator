from flask import Blueprint, jsonify, request, abort
from ..db.session import db
from ..models import Career
from ..services.career_service import seed_careers
from ..config import get_config

careers_bp = Blueprint('careers', __name__, url_prefix='/admin')


def require_admin(req):
    token = req.headers.get('X-Admin-Token')
    if token != get_config().ADMIN_TOKEN:
        abort(401, description='Unauthorized')


@careers_bp.route('/careers', methods=['GET'])
def list_careers():
    require_admin(request)
    seed_careers()
    careers = Career.query.all()
    return jsonify([career_to_dict(c) for c in careers])


@careers_bp.route('/careers/<career_id>', methods=['PUT'])
def update_career(career_id):
    require_admin(request)
    career = Career.query.get(career_id)
    if not career:
        abort(404, description='Career not found')
    data = request.get_json() or {}
    for field in ['name', 'cluster', 'description', 'key_skills', 'personality_target', 'values_profile', 'market_demand_weight']:
        if field in data:
            setattr(career, field, data[field])
    db.session.commit()
    return jsonify(career_to_dict(career))


def career_to_dict(career: Career):
    return {
        'id': career.id,
        'name': career.name,
        'cluster': career.cluster,
        'description': career.description,
        'key_skills': career.key_skills,
        'personality_target': career.personality_target,
        'values_profile': career.values_profile,
        'market_demand_weight': career.market_demand_weight
    }
