import sqlite3

connection = sqlite3.connect("pokedex.db")
cursor = connection.cursor()
cursor.execute("""  CREATE TABLE IF NOT EXISTS pokemon_types (
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
name_fr TEXT NOT NULL
)""")
connection.commit()
connection.close()

print("Base de données créée avec succès.")

