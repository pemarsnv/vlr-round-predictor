import time
import re
from pprint import pprint

import requests

from sqlite3 import Connection as SQLite3Connection

import database.database_setup
from database.dao.event import Event
from database.dao.event_dao import EventDao
from enumeration.region import Region
from round import Round

TIER_1_PATTERNS = [
    r"VCT \d{4}: Americas",
    r"VCT \d{4}: EMEA",
    r"VCT \d{4}: Pacific",
    r"VCT \d{4}: China",
    "Valorant Masters",
    r"Valorant Champions \d{4}",
    r"Champions Tour",
]

# database connection and DAOs initialisation
db_connection = database.database_setup.get_connection()
event_dao = EventDao(db_connection)


def is_tier_1_before_2027(event):
    if re.search("2027", event["title"]):
        return False
    return any(
        re.search(pattern, event["title"])
        for pattern in TIER_1_PATTERNS
    )


def is_tier_1_after_2027(event):
    if re.search("2027", event["title"]):
        return any(
            re.search(pattern, event["title"])
            for pattern in TIER_1_PATTERNS
        )
    return False


def fetch_all_events():
    url = "http://127.0.0.1:3001/v2/events"
    response = []

    for page in range(1, 3):
        request_success = False
        tries = 0

        while tries < 10:
            # execute the request
            response = requests.get(url, params={"q": "completed", "page": page}, timeout=60, )

            # if response = 429 -> rate limited, retry after waiting
            if response.status_code == 429:
                tries += 1
                print(f"Rate limited on page {page}. Retry {tries}/10")
                time.sleep(5)
                continue

            response.raise_for_status()
            request_success = True
            break

        # if the request was not a success after 10 tries, onto the next page
        if not request_success:
            print(f"Giving up on page {page}.")
            continue

        # getting the data from the response
        data = response.json()["data"]["segments"]
        for event_line in data:
            if is_tier_1_before_2027(event_line):
                title, event_id, region = (event_line['title'], event_line['event_id'],
                                           Region.get_value_from_string(event_line['region']))
                event = Event(event_id, title, region)
                event_dao.save(event)
                print(event)

        print(f"Page {page}/100 processed")


def fetch_all_matches_from_events():
    url = "http://127.0.0.1:3001/v2/events/matches"
    response = []

    for event in event_dao.find_all():
        request_success = False
        tries = 0

        while tries < 10:
            response = requests.get(url, params={"event_id": event.identifier}, timeout=60, )

            # if response = 429 -> rate limited, retry after waiting
            if response.status_code == 429:
                tries += 1
                print(f"Rate limited on event {event.identifier}. Retry {tries}/10")
                time.sleep(5)
                continue

            response.raise_for_status()
            request_success = True
            break

        if not request_success:
            print(f"Giving up on event {event.identifier}.")
            continue

        data = response.json()["data"]["segments"]
        print(data)

        for match_line in data:
            match_id = match_line["match_id"]
            team_1_id, team_2_id = get_team_ids_from_match(match_id)
            fetch_teams_from_id(team_1_id)
            fetch_teams_from_id(team_2_id)

        print(f"Event {event.identifier} processed")


def fetch_match_from_id(match_id):
    return


def fetch_teams_from_id(team_id):
    url = "http://127.0.0.1:3001/v2/team/"+team_id
    response = []
    request_success = False
    tries = 0

    while tries < 10:
        response = requests.get(url, params={}, timeout=60, )

        # if response = 429 -> rate limited, retry after waiting
        if response.status_code == 429:
            tries += 1
            print(f"Rate limited on team {team_id}. Retry {tries}/10")
            time.sleep(5)
            continue

        print("URL:", response.url)
        print("Status:", response.status_code)
        print("Response:", response.text)

        response.raise_for_status()
        request_success = True
        break

    if not request_success:
        print(f"Giving up on team {team_id}.")
        return

    data = response.json()["data"]["segments"]
    print(data)


def get_team_ids_from_match(match_id):
    url = "http://127.0.0.1:3001/v2/match/logs"

    request_success = False
    tries = 0
    response = None

    while tries < 10:
        response = requests.get(url, params={"match_id": match_id}, timeout=60, )

        if response.status_code == 429:
            tries += 1
            print(f"Rate limited on match {match_id}. Retry {tries}/10")
            time.sleep(5)
            continue

        response.raise_for_status()
        request_success = True
        break

    # error cases
    if not request_success:
        print(f"Giving up on match {match_id}.")
        return "", ""

    if response is None:
        print(f"No data found for match {match_id}.")
        return "", ""

    data = response.json()

    if not data["data"]["segments"]:
        print(f"No data found for match {match_id}.")
        return "", ""

    game = data["data"]["segments"][0]

    if not game["rounds"]:
        print(f"Empty game {match_id}, ignoring it.")
        return "", ""

    team1_id = game["teams"]["team1"]["tag"]
    team2_id = game["teams"]["team2"]["tag"]

    return team1_id, team2_id


def retrieve_rounds():
    fetch_all_events()
    fetch_all_matches_from_events()
    ##get_all_rounds_from_matches(vct_matches)
