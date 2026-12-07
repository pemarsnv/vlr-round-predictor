from dataclasses import dataclass
from typing import Optional


@dataclass
class Match:
    identifier: int
    team1_id: Optional[str]
    team2_id: Optional[str]
    event_id: Optional[int]
    date: str
