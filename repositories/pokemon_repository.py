import json

import requests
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

def get_stats_from_db():
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT COUNT(*) FROM pokemon")
          total_pokemons = cursor.fetchone()[0]

          cursor.execute("SELECT COUNT(*) FROM pokemon WHERE number BETWEEN 1 AND 151")
          pokemon_1_to_151 = cursor.fetchone()[0]
          pokemon_absent_1_to_151 = 151 - pokemon_1_to_151
     finally:
          connection.close()

     return {
          "discovered": total_pokemons,
          "remaining": pokemon_absent_1_to_151,
          "completion_percentage": (total_pokemons / 151) * 100
     }


def get_types_from_db():
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT COUNT(*) FROM pokemon WHERE types LIKE 'Eau'")
          total_pokemons_eau = cursor.fetchone()[0]

          cursor = connection.cursor()
          cursor.execute("SELECT COUNT(*) FROM pokemon WHERE types LIKE 'Feu'")
          total_pokemons_feu = cursor.fetchone()[0]

          cursor = connection.cursor()
          cursor.execute("SELECT COUNT(*) FROM pokemon WHERE types LIKE 'Plante'")
          total_pokemons_plante = cursor.fetchone()[0]

     finally:
          connection.close()

     return {
          "Le pokemon eau": total_pokemons_eau,
          "Le pokemon feu": total_pokemons_feu,
          "Le pokemon plante": total_pokemons_plante
     }

def get_records_from_db():
     connection = get_connection()
     try:
          cursor = connection.cursor()

          cursor.execute("SELECT number, name_fr, height FROM pokemon WHERE height = (SELECT MAX(height) FROM pokemon)")
          tallest = cursor.fetchone()

          cursor.execute("SELECT number, name_fr, weight FROM pokemon WHERE weight = (SELECT MAX(weight) FROM pokemon)")
          heaviest = cursor.fetchone()

          cursor.execute("SELECT number, name_fr FROM pokemon WHERE number = (SELECT MAX(number) FROM pokemon)")
          highest_number = cursor.fetchone()
     finally:
          connection.close()

     return {
          "tallest": 
          {"number": tallest[0], 
          "name_fr": tallest[1], 
          "height": tallest[2]},
          "heaviest": 
          {"number": heaviest[0], 
          "name_fr": heaviest[1], 
     "weight": heaviest[2]},
          "highest_number": 
          {"number": highest_number[0],
           "name_fr": highest_number[1]}
     }

def get_search_from_db(name: Optional[str] = None, type: Optional[str] = None, min_height: Optional[int] = None, max_height: Optional[int] = None, min_weight: Optional[int] = None, max_weight : Optional[int] = None):
     connection = get_connection()
     connection.row_factory = sqlite3.Row
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT number, name_fr, types, height, weight FROM pokemon")
          rows = cursor.fetchall()
     finally:
          connection.close()

     results = []
     for row in rows:
          pokemon = {
               "number": row["number"],
               "name_fr": row["name_fr"],
               "types": json.loads(row["types"]),
               "height": row["height"],
               "weight": row["weight"]
          }
          valide = True
          if name is not None and name.lower() not in pokemon["name_fr"].lower():
               valide = False
          if type is not None and type not in pokemon["types"]:
               valide = False
          if min_height is not None and pokemon["height"] < min_height:
               valide = False
          if max_height is not None and pokemon["height"] > max_height:
               valide = False
          if min_weight is not None and pokemon["weight"] < min_weight:
               valide = False
          if max_weight is not None and pokemon["weight"] > max_weight:
               valide = False
          if valide:
               results.append(pokemon)

     return {"count": len(results), "results": results}

def get_evolution_chain_from_api(evolution_chain_url: str):
    response = requests.get(evolution_chain_url, timeout=10)
    response.raise_for_status()
    return response.json()

def import_evolution_2_db(from_number: int, to_number: int):
     connection = get_connection()
     try:
          cursor = connection.cursor()
          cursor.execute("SELECT from_number FROM pokemon_evolutions WHERE from_number = ? AND to_number = ?", (from_number, to_number))
          row = cursor.fetchone()
          if row is None:
               cursor.execute("INSERT INTO pokemon_evolutions (from_number, to_number) VALUES (?, ?)", (from_number, to_number))
               connection.commit()
     finally:
          connection.close()