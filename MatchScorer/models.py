from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Casualties:
    bh: int
    si: int
    rip: int

    @classmethod
    def from_dict(cls, data):
        return cls(
            bh=data['bh'],
            si=data['si'],
            rip=data['rip']
        )

@dataclass
class Roster:
    id: int
    name: str

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data['id'],
            name=data['name']
        )

@dataclass
class Rating:
    pre: dict
    post: dict

    @classmethod
    def from_dict(cls, data):
        return cls(
            pre=data['pre'],
            post=data['post']
        )

@dataclass
class Coach:
    id: int
    name: str
    rating: Optional[Rating] = None

    @classmethod
    def from_dict(cls, data):
        rating = None
        if 'rating' in data:
            rating = Rating.from_dict(data['rating'])
        return cls(
            id=data['id'],
            name=data['name'],
            rating=rating
        )

@dataclass
class PlayerPerformance:
    blocks: int
    cas: int
    comp: int
    fouls: int
    int: int
    mvp: int
    pass_: int  # 'pass' is keyword
    rush: int
    td: int
    turns: int

    @classmethod
    def from_dict(cls, data):
        return cls(
            blocks=int(data['blocks']),
            cas=int(data['cas']),
            comp=int(data['comp']),
            fouls=int(data['fouls']),
            int=int(data['int']),
            mvp=int(data['mvp']),
            pass_=int(data['pass']),
            rush=int(data['rush']),
            td=int(data['td']),
            turns=int(data['turns'])
        )

@dataclass
class Team:
    id: int
    name: str
    roster: Roster
    score: int
    casualties: Casualties
    fanfactor: int
    teamValue: int
    currentTeamValue: int
    coach: Coach
    winnings: int
    gate: int
    tournamentWeight: str
    performances: dict[int, PlayerPerformance] = field(default_factory=dict)
    injuries: Optional[list] = None
    players: list[dict] = field(default_factory=list)
    bio: dict = field(default_factory=dict)
    league: int = 0
    rerolls: int = 0
    ruleset: int = 0
    status: str = ""
    treasury: int = 0
    fanFactor: int = 0
    assistantCoaches: int = 0
    cheerleaders: int = 0
    apothecary: str = ""
    record: dict = field(default_factory=dict)
    lastMatch: Optional[dict] = None
    specialRules: dict = field(default_factory=dict)
    seasonInfo: dict = field(default_factory=dict)
    tvLimit: int = 0
    options: dict = field(default_factory=dict)
    skillLimits: dict = field(default_factory=dict)
    redrafting: dict = field(default_factory=dict)
    redraftingLimits: dict = field(default_factory=dict)
    firedPlayers: list = field(default_factory=list)

    @classmethod
    def from_dict(cls, data):
        performances = {}
        if 'performances' in data:
            performances = {int(k): PlayerPerformance.from_dict(v) for k, v in data['performances'].items()}
        return cls(
            id=data['id'],
            name=data['name'],
            roster=Roster.from_dict(data['roster']),
            score=data['score'],
            casualties=Casualties.from_dict(data['casualties']),
            fanfactor=data['fanfactor'],
            teamValue=data['teamValue'],
            currentTeamValue=data['currentTeamValue'],
            coach=Coach.from_dict(data['coach']),
            winnings=data['winnings'],
            gate=data['gate'],
            tournamentWeight=data['tournamentWeight'],
            performances=performances,
            injuries=data.get('injuries'),
            players=data.get('players', []),
            bio=data.get('bio', {}),
            league=data.get('league', 0),
            rerolls=data.get('rerolls', 0),
            ruleset=data.get('ruleset', 0),
            status=data.get('status', ""),
            treasury=data.get('treasury', 0),
            fanFactor=data.get('fanFactor', 0),
            assistantCoaches=data.get('assistantCoaches', 0),
            cheerleaders=data.get('cheerleaders', 0),
            apothecary=data.get('apothecary', ""),
            record=data.get('record', {}),
            lastMatch=data.get('lastMatch'),
            specialRules=data.get('specialRules', {}),
            seasonInfo=data.get('seasonInfo', {}),
            tvLimit=data.get('tvLimit', 0),
            options=data.get('options', {}),
            skillLimits=data.get('skillLimits', {}),
            redrafting=data.get('redrafting', {}),
            redraftingLimits=data.get('redraftingLimits', {}),
            firedPlayers=data.get('firedPlayers', [])
        )

@dataclass
class Match:
    id: int
    replayId: int
    tournamentId: int
    divisionId: int
    division: str
    scheduler: str
    date: str
    time: str
    gate: int
    conceded: str
    hasComments: str
    team1: Team
    team2: Team

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data['id'],
            replayId=data['replayId'],
            tournamentId=data['tournamentId'],
            divisionId=data['divisionId'],
            division=data['division'],
            scheduler=data['scheduler'],
            date=data['date'],
            time=data['time'],
            gate=data['gate'],
            conceded=data['conceded'],
            hasComments=data['hasComments'],
            team1=Team.from_dict(data['team1']),
            team2=Team.from_dict(data['team2'])
        )