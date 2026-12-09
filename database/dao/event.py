from dataclasses import dataclass
from typing import Optional


@dataclass
class Event:
    identifier: int
    name: str
    region: str

    def __str__(self):
        return self.name + " (" + self.identifier.__str__() + ") [" + self.region + "]"
