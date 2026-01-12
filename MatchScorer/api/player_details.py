import requests
import json
import os

CACHE_DIR = 'player_cache'

def get_player_details(player_id):
    subfolder = str(player_id // 1000)
    sub_dir = os.path.join(CACHE_DIR, subfolder)
    file_path = os.path.join(sub_dir, f'{player_id}.json')
    
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    
    url = f"https://fumbbl.com/api/player/get/{player_id}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        os.makedirs(sub_dir, exist_ok=True)
        with open(file_path, 'w') as f:
            json.dump(data, f)
        return data
    else:
        return None