from typing import List, Optional

from .dao import DaoInterface
from .event import Event


_SELECT = "SELECT id, name, region_id FROM events"


class EventDao(DaoInterface):
    def find(self, identifier: int) -> Optional[Event]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()
        return Event(*row) if row is not None else None

    def find_all(self) -> List[Event]:
        return [Event(*row) for row in self.connection.execute(_SELECT)]

    def save(self, instance: Event) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO events (id, name, region_id) VALUES (?, ?, ?)",
                (instance.identifier, instance.name, instance.region),
            )

    def update(self, instance: Event) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE events SET name = ?, region_id = ? WHERE id = ?",
                (instance.name, instance.region, instance.identifier),
            )

    def delete(self, instance: Event) -> None:
        with self.connection:
            self.connection.execute(
                "DELETE FROM events WHERE id = ?",
                (instance.identifier,),
            )
