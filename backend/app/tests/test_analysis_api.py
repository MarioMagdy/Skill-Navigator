import sys
from pathlib import Path
import os

sys.path.append(str(Path(__file__).resolve().parents[2]))

import json
from app import create_app, db
from app.models import Session


def setup_app():
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    app = create_app()
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
    return app


def test_analysis_flow():
    app = setup_app()
    client = app.test_client()
    with app.app_context():
        session = Session(age='20', country='UAE', education_level='University')
        db.session.add(session)
        db.session.commit()
        sid = str(session.id)

    client.post('/survey/personality/answers', json={
        'session_id': sid,
        'answers': [{'question_id': 'personality_q1', 'value': 5}]
    })
    client.post('/games/g1_logic_debugger/results', json={
        'session_id': sid,
        'performance_score': 70,
        'enjoyment_score': 4,
        'raw_data': {}
    })
    resp = client.post('/analysis/run', json={'session_id': sid})
    assert resp.status_code == 200
    data = resp.get_json()
    assert 'top_careers' in data
    assert len(data['top_careers']) > 0
