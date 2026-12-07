from dataclasses import dataclass
from typing import Optional


@dataclass
class Round:
    round_number: int
    game_id: int
    atk_team_id: Optional[str]
    def_team_id: Optional[str]
    winner_team_id: Optional[str]
    economy_status: int
    team_1_score: int
    team_2_score: int
