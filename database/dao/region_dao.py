from typing import List, Optional

from .dao import DaoInterface
from .region import Region


_SELECT = "SELECT id FROM regions"


class RegionDao(DaoInterface):
    def find(self, identifier: str) -> Optional[Region]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()
        return Region(*row) if row is not None else None

    def find_all(self) -> List[Region]:
        return [Region(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Region) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO regions (id) VALUES (?)",
                (instance.identifier,),
            )

    def update(self, instance: Region) -> None:
        """Regions have no fields that can be updated without changing their key."""

    def delete(self, instance: Region) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM regions WHERE id = ?",
                (instance.identifier,),
            )
