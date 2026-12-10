import os
import subprocess
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

from database import data_fetcher
from database import database_setup

API_DIR = Path(__file__).resolve().parent / "vlrggapi"
API_PYTHON = API_DIR / ".venv" / (
    "Scripts/python.exe" if os.name == "nt" else "bin/python"
)
API_URL = "http://127.0.0.1:3001"

def main():

    api = subprocess.Popen(
        [
            str(API_PYTHON), "-m", "uvicorn", "main:app",
            "--host", "127.0.0.1", "--port", "3001",
        ],
        cwd=API_DIR,
     )

    try:
        # start the vlrggapi
        wait_for_api(api)
        # start data retrieval
        if os.path.exists("database/database.db"):
            answer = input("Database found. Do you want to delete and re-create the database? [Y/N]")
            if answer.lower() == "y":
                print("Removing database...")
                os.remove("database/database.db")
                database_setup.create_database()
            answer = input("Database found. Do you want to create the tables on the existing database? [Y/N]")
            if answer.lower() == "y":
                print("Creating tables...")
                database_setup.create_database()
        else:
            print("No database found, creating the database")
            database_setup.create_database()
        answer = input("Do you want to fetch the data from VLRGGAPI and insert data in the database? [Y/N]")
        if answer.lower() == "y":
            print("Retrieving rounds...")
            data_fetcher.retrieve_rounds()

    finally:
        if api.poll() is None:
            api.terminate()
            try:
                api.wait(timeout=5)
            except subprocess.TimeoutExpired:
                api.kill()
                api.wait()


def wait_for_api(api):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if api.poll() is not None:
            raise RuntimeError(f"vlrggapi exited with code {api.returncode}")

        try:
            with urlopen(f"{API_URL}/version", timeout=1):
                return
        except (URLError, TimeoutError):
            time.sleep(0.25)

    raise TimeoutError(f"vlrggapi did not start at {API_URL}")


if __name__ == "__main__":
    main()
