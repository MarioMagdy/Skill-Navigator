import json
import logging
import random


class GeminiService:
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.logger = logging.getLogger(self.__class__.__name__)

    def generate_recommendations(self, user_profile, user_scores, careers):
        # In absence of external connectivity, simulate deterministic recommendations
        sorted_careers = sorted(careers, key=lambda c: c.get('market_demand_weight', 0), reverse=True)
        top = sorted_careers[:5]
        recommendations = []
        for career in top:
            base_score = int(career.get('market_demand_weight', 0) * 100)
            trait_boost = int(10 * len(user_scores.get('traits', {})))
            fit = min(100, base_score + trait_boost)
            recommendations.append({
                'career_id': career['id'],
                'career_name': career['name'],
                'fit_score': fit,
                'reasoning': f"Based on your profile and market demand for {career['name']}",
                'main_supporting_factors': list(user_scores.get('traits', {}).keys())[:3],
                'possible_risks_or_drawbacks': ['Requires continuous learning']
            })
        return {'top_careers': recommendations}
