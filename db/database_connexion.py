import sqlite3
from pathlib import Path

# Chemin absolu vers pokedex.db (à la racine du projet), quel que soit le dossier de lancement
DB_PATH = Path(__file__).resolve().parent.parent / "pokedex.db"


def get_connection():
    """Renvoie directement une connexion sqlite (à fermer soi-même avec .close())."""
    return sqlite3.connect(DB_PATH)


def get_db():
    """Version générateur, à utiliser avec FastAPI : def route(db = Depends(get_db))."""
    connexion = get_connection()
    try:
        yield connexion
    finally:
        connexion.close()
