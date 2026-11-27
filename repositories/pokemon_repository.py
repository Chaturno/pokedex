import json
from db.database_connexion import get_connection
from schemas.pokemon import Pokemon


def import_from_api_2_db(pokemon: Pokemon):
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("INSERT OR REPLACE INTO Pokemon (number, name, name_fr, types, image_url, height, weight, evolves_from_number) VALUES (?,?,?,?,?,?,?,?)",
          (pokemon.number, pokemon.name, pokemon.name_fr, json.dumps(pokemon.types), pokemon.image_url, pokemon.height, pokemon.weight, pokemon.evolves_from_number))
          connection.commit()
     finally:
          connection.close()


def presence_francaise(pokemon_number : int):
     print("Fonction presence française appelée")
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT name_fr FROM pokemon WHERE number = ?", (pokemon_number,))
          row = cursor.fetchone()
     finally:
          connection.close()

     if row is None:
          return False
     name_fr = row[0]
     return name_fr is not None

def get_pokemon_from_db(pokemon_number: int):
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT * FROM pokemon WHERE number = ?", (pokemon_number,))
          row = cursor.fetchone()
     finally:
          connection.close()

     if row is None:
          return None
     
     return Pokemon(
          number=row[0],
          name=row[1],
          name_fr=row[2],
          types=json.loads(row[3]),
          image_url=row[4],
          height=row[5],
          weight=row[6],
          evolves_from_number=row[7],
     )


def get_all_pokemons_from_db():
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT * FROM pokemon ORDER BY number")
          rows = cursor.fetchall()
     finally:
          connection.close()

     return [
          Pokemon(
               number=row[0],
               name=row[1],
               name_fr=row[2],
               types=json.loads(row[3]),
               image_url=row[4],
               height=row[5],
               weight=row[6],
               evolves_from_number=row[7],
          )
          for row in rows
     ]