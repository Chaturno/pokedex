import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "pokedex.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_db():
    connexion = get_connection()
    try:
        yield connexion
    finally:
        connexion.close()
