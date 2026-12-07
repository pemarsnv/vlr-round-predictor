from typing import List, Optional

from .dao import DaoInterface
from .team import Team


_SELECT = "SELECT id, region_id FROM teams"


class TeamDao(DaoInterface):
    def find(self, identifier: str) -> Optional[Team]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()
        return Team(*row) if row is not None else None

    def find_all(self) -> List[Team]:
        return [Team(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Team) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO teams (id, region_id) VALUES (?, ?)",
                (instance.identifier, instance.region_id),
            )

    def update(self, instance: Team) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE teams SET region_id = ? WHERE id = ?",
                (instance.region_id, instance.identifier),
            )

    def delete(self, instance: Team) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM teams WHERE id = ?",
                (instance.identifier,),
            )
