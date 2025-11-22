from ..db.session import db
from ..models import Career


CAREER_SEED = [
    {
        'id': 'software_engineer',
        'name': 'Software Engineer',
        'cluster': 'Technology',
        'description': 'Builds and maintains software systems.',
        'key_skills': ['problem solving', 'coding'],
        'personality_target': ['Investigative', 'Realistic'],
        'values_profile': ['innovation', 'growth'],
        'market_demand_weight': 0.9,
        'game_ids': ['g1_logic_debugger']
    },
    {
        'id': 'data_analyst',
        'name': 'Data Analyst',
        'cluster': 'Data',
        'description': 'Interprets data to generate insights.',
        'key_skills': ['analysis', 'communication'],
        'personality_target': ['Investigative'],
        'values_profile': ['impact'],
        'market_demand_weight': 0.8,
        'game_ids': ['g2_pattern_insight']
    }
]


def seed_careers():
    if Career.query.count() == 0:
        careers = [Career(**item) for item in CAREER_SEED]
        db.session.bulk_save_objects(careers)
        db.session.commit()


def load_careers():
    seed_careers()
    return [career_to_dict(c) for c in Career.query.all()]


def career_to_dict(career: Career):
    return {
        'id': career.id,
        'name': career.name,
        'cluster': career.cluster,
        'description': career.description,
        'key_skills': career.key_skills,
        'personality_target': career.personality_target,
        'values_profile': career.values_profile,
        'market_demand_weight': career.market_demand_weight,
        'game_ids': career.game_ids or []
    }
