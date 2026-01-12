# Blood Bowl Match Scorer

A Python application to fetch, process, and score Blood Bowl matches from the Fumbbl API. It applies custom scoring rules, tracks top performances, and generates summaries in both text and BBCode formats.

## Features

- **API Integration**: Fetches match data from the Fumbbl API with pagination and caching to minimize requests.
- **Filtering**: Supports filtering by division (e.g., Competitive), scheduler (e.g., Blackbox), roster (e.g., Gnome), and time periods (quarters).
- **Scoring System**:
  - Win: +10 points
  - Draw: +5 points
  - Touchdowns: +2 points each
  - Casualties: +2 points each
  - Kills: +5 points each
  - Shutout: +5 points
  - TV Bonus: +1 point per 1000 TV over 1000
  - Double score vs Dwarf or Chaos Dwarf rosters
  - Treeman TD Bonus: +10 points per TD scored by Treemen
- **Team Tracking**: Maintains top 5 scores per team with running totals.
- **Output Formats**: Provides detailed match logs, team summaries, and BBCode tables for forums.
- **Caching**: Disk-based caching for match, team, and player details to avoid API rate limits.
- **Command-Line Options**: Supports quarter selection (current or previous via offset).

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/blood-bowl-match-scorer.git
   cd blood-bowl-match-scorer
   ```

2. Install dependencies:
   ```bash
   pip install requests jinja2
   ```

## Usage

Run the script from the project directory:

```bash
python main.py [offset]
```

- `offset`: Optional integer (e.g., -1 for previous quarter, 0 or default for current quarter).

Example:
```bash
python main.py -1  # Process previous quarter
```

The script will output match details, team summaries, BBCode tables, and technical statistics.

## Project Structure

- `main.py`: Main entry point for processing data.
- `api/`: API-related modules for fetching data.
  - `match_iterator.py`: Iterator for match lists.
  - `match_details.py`: Detailed match data fetcher.
  - `team_details.py`: Team data fetcher.
  - `player_details.py`: Player data fetcher.
- `scoring.py`: Scoring logic and team score management.
- `bbcode.py`: BBCode output generation.
- `models.py`: Data models for matches, teams, etc.
- `bbcode_template.bbcode`: Template for BBCode output.

## Requirements

- Python 3.6+
- `requests` library

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Feel free to submit issues or pull requests for improvements.