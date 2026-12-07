from typing import List, Optional, Tuple

from .dao import DaoInterface
from .round import Round


_SELECT = (
    "SELECT round_number, game_id, atk_team_id, def_team_id, winner_team_id, "
    "economy_status, team_1_score, team_2_score FROM rounds"
)


class RoundDao(DaoInterface):
    def find(self, identifier: Tuple[int, int]) -> Optional[Round]:
        row = self.connection.execute(
            f"{_SELECT} WHERE round_number = ? AND game_id = ?", identifier
        ).fetchone()
        return Round(*row) if row is not None else None

    def find_all(self) -> List[Round]:
        return [Round(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Round) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO rounds (round_number, game_id, atk_team_id, def_team_id, "
                "winner_team_id, economy_status, team_1_score, team_2_score) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    instance.round_number,
                    instance.game_id,
                    instance.atk_team_id,
                    instance.def_team_id,
                    instance.winner_team_id,
                    instance.economy_status,
                    instance.team_1_score,
                    instance.team_2_score,
                ),
            )

    def update(self, instance: Round) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE rounds SET atk_team_id = ?, def_team_id = ?, winner_team_id = ?, "
                "economy_status = ?, team_1_score = ?, team_2_score = ? "
                "WHERE round_number = ? AND game_id = ?",
                (
                    instance.atk_team_id,
                    instance.def_team_id,
                    instance.winner_team_id,
                    instance.economy_status,
                    instance.team_1_score,
                    instance.team_2_score,
                    instance.round_number,
                    instance.game_id,
                ),
            )

    def delete(self, instance: Round) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM rounds WHERE round_number = ? AND game_id = ?",
                (instance.round_number, instance.game_id),
            )
