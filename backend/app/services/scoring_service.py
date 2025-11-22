from collections import defaultdict


def normalize_likert(val):
    try:
        return (float(val) - 1) / 4.0
    except Exception:
        return 0.0


def build_user_scores(answers, game_attempts, careers):
    tag_scores = defaultdict(list)
    for ans in answers:
        value = ans.get('value')
        tags = ans.get('tags', [])
        if isinstance(value, list):
            scores = [normalize_likert(v) for v in value]
            val = sum(scores) / len(scores) if scores else 0
        else:
            val = normalize_likert(value)
        for tag in tags:
            tag_scores[tag].append(val)

    averaged = {tag: sum(vals) / len(vals) for tag, vals in tag_scores.items() if vals}

    game_performance = defaultdict(list)
    game_enjoyment = defaultdict(list)
    for attempt in game_attempts:
        careers_for_game = []
        for career in careers:
            if attempt['game_id'] in career.get('game_ids', []):
                careers_for_game.append(career['id'])
        for cid in careers_for_game:
            game_performance[cid].append((attempt.get('performance_score', 0) or 0) / 100.0)
            game_enjoyment[cid].append(((attempt.get('enjoyment_score', 0) or 0) - 1) / 4.0)

    game_perf_avg = {cid: sum(vals)/len(vals) for cid, vals in game_performance.items() if vals}
    game_enjoy_avg = {cid: sum(vals)/len(vals) for cid, vals in game_enjoyment.items() if vals}

    return {
        'traits': averaged,
        'game_performance': game_perf_avg,
        'game_enjoyment': game_enjoy_avg
    }
