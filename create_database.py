import sqlite3

connection = sqlite3.connect("pokedex.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS attacks (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        name_fr TEXT NOT NULL,
        type TEXT NOT NULL,
        power INTEGER,
        accuracy INTEGER,
        pp INTEGER
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS pokemon_attacks (
        pokemon_id INTEGER NOT NULL,
        attack_id INTEGER NOT NULL
    )
""")
connection.commit()
connection.close()

print("Base de données créée avec succès.")

