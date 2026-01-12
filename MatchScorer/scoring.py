from api.match_details import get_match_details
from models import Match
from api.player_details import get_player_details

def is_treeman(player):
    # Check player position
    position = player.get('position')
    return position == 'Altern Forest Treeman'

def compute_score(team, opponent, tv_bonus, match_id):
    is_win = team.score > opponent.score
    is_draw = team.score == opponent.score
    is_shutout = opponent.score == 0
    score = 0
    if is_win:
        score += 10
    if is_draw:
        score += 5
    score += 2 * team.score  # TD
    cas = team.casualties.bh + team.casualties.si + team.casualties.rip
    score += 2 * cas  # Cas
    score += 5 * team.casualties.rip  # Kill
    # TD with a tree
    if team.score > 0:
        details = get_match_details(match_id)
        if details and 'match' in details:
            match_obj = Match.from_dict(details['match'])
            for t in [match_obj.team1, match_obj.team2]:
                if t.id == team.id:
                    player_dict = {p['id']: p for p in t.players}
                    for perf_player_id, perf in t.performances.items():
                        if perf.td > 0:
                            player = player_dict.get(perf_player_id)
                            if player is None:
                                player = get_player_details(perf_player_id)
                            if player and is_treeman(player):
                                score += 10 * perf.td
                    break
    if is_shutout:
        score += 5  # Shut out
    if opponent.roster.name in ['Dwarf', 'Chaos Dwarf']:
        score *= 2
    return score

def update_team_scores(team_scores, team_id, score, match_id):
    scores = team_scores[team_id]['scores']
    current_sum = team_scores[team_id]['sum']
    scores.append((score, match_id))
    scores.sort(key=lambda x: x[0], reverse=True)
    if len(scores) > 5:
        removed = scores.pop()
        if removed[1] != match_id:
            current_sum += score
        current_sum -= removed[0]
    else:
        current_sum += score
    team_scores[team_id]['scores'] = scores
    team_scores[team_id]['sum'] = current_sum

def process_team_score(match, t1, t2, tv_bonus, roster_name, team_scores):
    score = compute_score(t1, t2, tv_bonus, match.id)
    if t1.roster.name == roster_name:
        update_team_scores(team_scores, t1.id, score, match.id)
    return score