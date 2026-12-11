from dataclasses import dataclass
from typing import Optional

from database.dao.team import Team


@dataclass
class Match:
    identifier: int
    team1_id: str
    team2_id: str
    event_id: Optional[int]
    winner_id: Optional[str]
    date: str
    time: str
