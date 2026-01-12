import os
from jinja2 import Template

def generate_bbcode(team_summaries, team_info):
    template_path = os.path.join(os.path.dirname(__file__), 'bbcode_template.bbcode')
    with open(template_path, 'r') as f:
        template_content = f.read()
    
    template = Template(template_content)
    
    teams = []
    for team_id, total, scores_list in team_summaries:
        info = team_info[team_id]
        scores = [{'score': s, 'match_id': mid} for s, mid in scores_list]
        teams.append({
            'total': total,
            'name': info['name'],
            'id': info['id'],
            'coach': info['coach'],
            'scores': scores
        })
    
    return template.render(teams=teams)

def fallback_generate_bbcode(team_summaries, team_info):
    output = "[table]\n[tr][td]Total[/td][td]Team Name[/td][td]Coach[/td][td]Top 5 Scores[/td][/tr]\n"
    for team_id, total, scores_list in team_summaries:
        info = team_info[team_id]
        scores_str = ', '.join(f"{s} ({mid})" for s, mid in scores_list)
        output += f"[tr][td]{total}[/td][td]{info['name']}[/td][td]{info['coach']}[/td][td]{scores_str}[/td][/tr]\n"
    output += "[/table]"
    return output