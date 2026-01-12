import os

def generate_bbcode(team_summaries, team_info):
    template_path = os.path.join(os.path.dirname(__file__), 'bbcode_template.bbcode')
    with open(template_path, 'r') as f:
        template = f.read()
    
    # Find the loop
    loop_start = template.find('{% for team in teams %}')
    loop_end = template.find('{% endfor %}')
    if loop_start == -1 or loop_end == -1:
        # Fallback to hardcoded
        return fallback_generate_bbcode(team_summaries, team_info)
    
    header = template[:loop_start].rstrip()
    row_template = template[loop_start + len('{% for team in teams %}'):loop_end].strip()
    footer = template[loop_end + len('{% endfor %}'):].lstrip()
    
    rows = ''
    for team_id, total, scores_list in team_summaries:
        info = team_info[team_id]
        row = row_template.replace('{{ team.total }}', str(total))
        row = row.replace('{{ team.name }}', info['name'])
        row = row.replace('{{ team.coach }}', info['coach'])
        row = row.replace('{{ team.scores }}', str(scores_list))
        rows += row + '\n'
    
    return header + '\n' + rows + footer

def fallback_generate_bbcode(team_summaries, team_info):
    output = "[table]\n[tr][td]Total[/td][td]Team Name[/td][td]Coach[/td][td]Top 5 Scores[/td][/tr]\n"
    for team_id, total, scores_list in team_summaries:
        info = team_info[team_id]
        output += f"[tr][td]{total}[/td][td]{info['name']}[/td][td]{info['coach']}[/td][td]{scores_list}[/td][/tr]\n"
    output += "[/table]"
    return output