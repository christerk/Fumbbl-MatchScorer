import requests
from models import Match

class MatchIterator:
    def __init__(self):
        self.url = "https://fumbbl.com/api/match/list"
        self.matches = []
        self.index = 0
        self.last_id = None
        self.request_count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.matches):
            self._fetch_next_page()
            if self.index >= len(self.matches):
                raise StopIteration
        match = self.matches[self.index]
        self.index += 1
        return Match.from_dict(match)

    def _fetch_next_page(self):
        self.request_count += 1
        response = requests.get(self.url)
        if response.status_code != 200:
            raise StopIteration
        data = response.json()
        if isinstance(data, dict):
            self.matches = [data]
        else:
            self.matches = data
        if not self.matches:
            raise StopIteration
        self.index = 0
        try:
            self.last_id = self.matches[-1]['id']
        except (TypeError, KeyError):
            print(f"Unexpected data structure for last match: {self.matches[-1]}")
            raise StopIteration
        self.url = f"https://fumbbl.com/api/match/list/{self.last_id - 1}"