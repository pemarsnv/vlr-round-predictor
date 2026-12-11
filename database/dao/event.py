from dataclasses import dataclass
from enumeration.region import Region


@dataclass
class Event:
    identifier: int
    name: str
    region: Region

    def __str__(self):
        return self.name + " (" + self.identifier.__str__() + ") [" + self.region.value + "]"
