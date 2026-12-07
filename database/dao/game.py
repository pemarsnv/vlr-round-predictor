from dataclasses import dataclass
from typing import Optional


@dataclass
class Game:
    identifier: int
    match_id: Optional[int]
    map_name: str
