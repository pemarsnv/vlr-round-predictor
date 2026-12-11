import os.path
import sqlite3
from contextlib import closing
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "database.db"


def create_tables(connection):
    schema = Path(__file__).with_name("create.txt").read_text(encoding="utf-8")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(schema)


def create_database():
    try:
        with closing(sqlite3.connect(DATABASE_PATH)) as connection:
            create_tables(connection)
        print("Database successfully created or opened")
    except sqlite3.Error as e:
        print("Database could not be created or opened: ", e)


def get_connection():
    return sqlite3.connect(DATABASE_PATH)