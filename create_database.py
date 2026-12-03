import sqlite3

connection = sqlite3.connect("pokedex.db")
cursor = connection.cursor()
cursor.execute("""  CREATE TABLE IF NOT EXISTS pokemon_evolutions (    from_number INTEGER NOT NULL,    to_number INTEGER NOT NULL)""")
connection.commit()
connection.close()

print("Base de données créée avec succès.")

