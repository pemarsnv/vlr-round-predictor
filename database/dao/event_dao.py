from typing import List, Optional

from database.dao.dao import DaoInterface
from database.dao.event import Event
from enumeration.region import Region



_SELECT = "SELECT id, name, region_id FROM events"


class EventDao(DaoInterface):
    def find(self, identifier: int) -> Optional[Event]:
        row = self.connection.execute(
            f"{_SELECT} WHERE id = ?", (identifier,)
        ).fetchone()

        if row is None:
            return None
        return Event(row[0], row[1], Region.get_value_from_string(row[2]))

    def find_all(self) -> List[Event]:
        event_list = []
        for row in self.connection.execute(_SELECT):
            event_list.append(Event(row[0], row[1], Region.get_value_from_string(row[2])))
        return event_list

    def save(self, instance: Event) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO events (id, name, region_id) VALUES (?, ?, ?)",
                (instance.identifier, instance.name, instance.region.value),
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
