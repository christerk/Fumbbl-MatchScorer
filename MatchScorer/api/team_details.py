import requests
import json
import os

CACHE_DIR = 'team_cache'

def get_team_details(team_id):
    subfolder = str(team_id // 1000)
    sub_dir = os.path.join(CACHE_DIR, subfolder)
    file_path = os.path.join(sub_dir, f'{team_id}.json')
    
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    
    url = f"https://fumbbl.com/api/team/get/{team_id}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        os.makedirs(sub_dir, exist_ok=True)
        with open(file_path, 'w') as f:
            json.dump(data, f)
        return data
    else:
        return None