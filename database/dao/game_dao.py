from typing import List, Optional

from .dao import DaoInterface
from .game import Game


_SELECT = "SELECT id, match_id, map FROM games"


class GameDao(DaoInterface):
    def find(self, identifier: int) -> Optional[Game]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()
        return Game(*row) if row is not None else None

    def find_all(self) -> List[Game]:
        return [Game(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Game) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO games (id, match_id, map) VALUES (?, ?, ?)",
                (instance.identifier, instance.match_id, instance.map_name),
            )

    def update(self, instance: Game) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE games SET match_id = ?, map = ? WHERE id = ?",
                (instance.match_id, instance.map_name, instance.identifier),
            )

    def delete(self, instance: Game) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM games WHERE id = ?",
                (instance.identifier,),
            )
