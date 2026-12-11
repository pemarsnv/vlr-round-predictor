import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parents[2] / "database.db"


class Connection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            connection = sqlite3.connect(DATABASE_PATH)
            connection.execute("PRAGMA foreign_keys = ON")
            instance = super().__new__(cls)
            instance.connection = connection
            cls._instance = instance
        return cls._instance

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()
        return cls._instance

    def get_connection(self):
        return self.connection

    def get_cursor(self):
        return self.connection.cursor()
