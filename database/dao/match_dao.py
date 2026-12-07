from typing import List, Optional

from .dao import DaoInterface
from .match import Match


_SELECT = "SELECT id, team1_id, team2_id, event_id, date FROM matches"


class MatchDao(DaoInterface):
    def find(self, identifier: int) -> Optional[Match]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()
        return Match(*row) if row is not None else None

    def find_all(self) -> List[Match]:
        return [Match(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Match) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO matches (id, team1_id, team2_id, event_id, date) VALUES (?, ?, ?, ?, ?)",
                (instance.identifier, instance.team1_id, instance.team2_id, instance.event_id, instance.date),
            )

    def update(self, instance: Match) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE matches SET team1_id = ?, team2_id = ?, event_id = ?, date = ? WHERE id = ?",
                (instance.team1_id, instance.team2_id, instance.event_id, instance.date, instance.identifier),
            )

    def delete(self, instance: Match) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM matches WHERE id = ?",
                (instance.identifier,),
            )
