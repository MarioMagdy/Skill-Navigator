import sys
from pathlib import Path
import os

sys.path.append(str(Path(__file__).resolve().parents[2]))

from app.services.scoring_service import build_user_scores


def test_build_user_scores_handles_tags():
    answers = [
        {'question_id': 'p1', 'value': 5, 'tags': ['Investigative', 'tech']},
        {'question_id': 'p2', 'value': 3, 'tags': ['Realistic']}
    ]
    games = [
        {'game_id': 'g1_logic_debugger', 'performance_score': 80, 'enjoyment_score': 4, 'raw_data': {}}
    ]
    careers = [
        {'id': 'software_engineer', 'game_ids': ['g1_logic_debugger']}
    ]
    scores = build_user_scores(answers, games, careers)
    assert 'Investigative' in scores['traits']
    assert scores['traits']['Investigative'] > 0
    assert scores['game_performance']['software_engineer'] == 0.8
