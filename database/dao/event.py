from dataclasses import dataclass
from typing import Optional


@dataclass
class Event:
    identifier: int
    name: Optional[str]
    region: Optional[str]
