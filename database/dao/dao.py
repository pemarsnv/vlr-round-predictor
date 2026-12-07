from abc import ABC, abstractmethod
from sqlite3 import Connection as SQLiteConnection
from typing import Optional

from .connection import Connection


class DaoInterface(ABC):
    def __init__(self, connection: Optional[SQLiteConnection] = None):
        if connection is None:
            connection = Connection().get_connection()
        self.connection = connection

    @abstractmethod
    def find(self, identifier):
        """Return the model for the given key or None"""

    @abstractmethod
    def find_all(self):
        """Return all models in the table"""

    @abstractmethod
    def save(self, instance):
        """Insert an instance"""

    @abstractmethod
    def update(self, instance):
        """Update the non-key fields of a model"""

    @abstractmethod
    def delete(self, instance):
        """Delete a model by its key"""
