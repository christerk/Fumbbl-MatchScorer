from api.match_iterator import MatchIterator
from datetime import datetime
from collections import defaultdict
import sys
import time
from scoring import process_team_score
from bbcode import generate_bbcode

def print_match(match, t1, t2, home_score):
    cas1 = f"{t1.casualties.bh}/{t1.casualties.si}/{t1.casualties.rip}"
    cas2 = f"{t2.casualties.bh}/{t2.casualties.si}/{t2.casualties.rip}"
    print(f"{match.id} - {match.date} - {match.scheduler} - {t1.id} {t1.roster.name} vs {t2.roster.name} - {t1.score}-{t2.score} - Cas: {cas1} - {cas2} - CTV: {t1.currentTeamValue}-{t2.currentTeamValue} - Score: {home_score}")

def process_data(quarter, year, roster_name):
    if quarter == 1:
        months = [1, 2, 3]
    elif quarter == 2:
        months = [4, 5, 6]
    elif quarter == 3:
        months = [7, 8, 9]
    elif quarter == 4:
        months = [10, 11, 12]

    iterator = MatchIterator()
    team_scores = defaultdict(lambda: {'scores': [], 'sum': 0})
    team_info = {}
    start_time = time.time()
    for match in iterator:
        if match.divisionId != 2:
            continue
        if match.scheduler != 'Blackbox':
            continue
        match_date = datetime.strptime(match.date, '%Y-%m-%d')
        if match_date.year > year or (match_date.year == year and match_date.month > max(months)):
            continue  # skip newer matches
        elif match_date.year < year or (match_date.year == year and match_date.month < min(months)):
            break  # older than target quarter
        # else, in target quarter, process
        team1 = match.team1
        team2 = match.team2
        is_roster1 = team1.roster.name == roster_name
        is_roster2 = team2.roster.name == roster_name
        max_ctv = max(team1.currentTeamValue, team2.currentTeamValue)
        tv_bonus = max(0, (max_ctv - 1000) // 1000)
        to_print = []
        if is_roster1 and is_roster2:
            to_print.append((team1, team2))
            to_print.append((team2, team1))
        elif is_roster1:
            to_print.append((team1, team2))
        elif is_roster2:
            to_print.append((team2, team1))
        for t1, t2 in to_print:
            score = process_team_score(match, t1, t2, tv_bonus, roster_name, team_scores)
            print_match(match, t1, t2, score)
            if t1.roster.name == roster_name:
                if t1.id not in team_info:
                    team_info[t1.id] = {'name': t1.name, 'coach': t1.coach.name}

    print(f"\nTeam Scores Summary for Q{quarter} {year} ({roster_name}):")
    team_summaries = []
    for team_id in team_scores:
        total = team_scores[team_id]['sum']
        scores_list = [s for s, mid in team_scores[team_id]['scores']]
        team_summaries.append((team_id, total, scores_list))
    team_summaries.sort(key=lambda x: x[1], reverse=True)
    for team_id, total, scores_list in team_summaries:
        info = team_info[team_id]
        print(f"Total {total} - {info['name']} ({info['coach']}): Top 5: {scores_list}")

    bbcode_output = generate_bbcode(team_summaries, team_info)
    print("\nBBCode Output:")
    print(bbcode_output)

    end_time = time.time()
    processing_time = end_time - start_time
    print(f"\nTechnical Summary: API requests: {iterator.request_count}, Processing time: {processing_time:.2f} seconds")

# Determine quarter
current = datetime.now()
current_year = current.year
current_month = current.month
quarter = ((current_month - 1) // 3) + 1

offset = 0
if len(sys.argv) > 1:
    offset = int(sys.argv[1])

if offset == -1:
    quarter -= 1
    if quarter == 0:
        quarter = 4
        current_year -= 1

process_data(quarter, current_year, 'Gnome')
