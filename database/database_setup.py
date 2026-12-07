import sqlite3
from contextlib import closing
from pathlib import Path

from .dao.connection import DATABASE_PATH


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


def insert_region(cursor, id):
    cursor.execute("INSERT INTO regions (id) VALUES (?)", (id,))


def insert_team(cursor, id, region_id):
    cursor.execute("INSERT INTO teams VALUES (?,?)", (id, region_id))


def insert_event(cursor, id, region_id, name=None):
    cursor.execute(
        "INSERT INTO events (id, name, region_id) VALUES (?, ?, ?)",
        (id, name, region_id),
    )


def insert_match(cursor, id, team1_id, team2_id, event_id, date):
    cursor.execute("INSERT INTO matches VALUES(?,?,?,?,?)", (id, team1_id, team2_id, event_id, date))


def insert_game(cursor, id, match_id, map):
    cursor.execute("INSERT INTO games VALUES(?,?,?)", (id, match_id, map))


def insert_round(cursor, round_number, game_id, atk_team_id, def_team_id, winner_team_id, economy_status, team_1_score, team_2_score):
    cursor.execute("INSERT INTO rounds VALUES(?,?,?,?,?,?,?,?)",
        (round_number, game_id, atk_team_id, def_team_id, winner_team_id, economy_status, team_1_score, team_2_score))
