from fastapi import FastAPI, HTTPException
import requests
from services.pokemon_service import pokemon_service
from repositories.pokemon_repository import get_pokemon_from_db, get_all_pokemons_from_db
from schemas.pokemon import Pokemon
from db.database_connexion import get_connection
import json
#from repositories.pokemon_repository import get_pokemon_by_number
from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_types_from_api, get_evolution_pokemon_from_api
#from services.pokemon_service import get_pokemon_from_api, get_species_from_api, get_types_from_api, get_evolution_pokemon_from_api

# L'import fonctionne car nous faisons appel au fichier schemas/pokemon.py puis nous récupérons la classe Pokémon

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
app = FastAPI()

@app.get("/pokemon/{number}")
def get_pokemon(number: int):
    # 1. Recherche dans SQLite via le repository
    pokemon = get_pokemon_from_db(number)
    # 3. Absent -> 404
    if pokemon is None:
        raise HTTPException(status_code=404, detail=f"Pokémon n°{number} introuvable")
    return pokemon


@app.get("/pokemon/{number}/scan")
def scan_pokemon(number: int):
    print("Appel du scan du Pokémon")
    return pokemon_service(number)
    

@app.get("/pokemons/")
def get_all_pokemons():
    print("Appel des Pokémons de la base SQL")
    return get_all_pokemons_from_db()


'''

Le code suivant était associé à main.py avant la partie Service métier. Il est obsolète. 
if Presence_Interne==0:
    pokemon_data = get_pokemon_from_api(number)
    species_data = get_species_from_api(number)
    ##evolution_data = get_evolution_pokemon_from_api(pokemon_data["species"]["url"])
    types_fr=[]
        
    for element in pokemon_data["types"]:
        types_data = get_types_from_api(element["type"]["url"])
        types_fr.append(next(nom["name"] 
                for nom in types_data["names"] 
                if nom["language"]["name"] == "fr")
        )


    previous_species = species_data["evolves_from_species"]
    previous_number = None

    if previous_species is not None:
        previous_url = previous_species["url"]
        previous_url = previous_url.rstrip("/")
        url_parts = previous_url.split("/")

        # Le dernier élément du tableau contient le numéro de l'espèce.
        number_text = url_parts[-1]
        previous_number = int(number_text)

        if previous_number > 151:
            previous_number = None


    pokemon = Pokemon(
        number=pokemon_data["id"],
        name=pokemon_data["name"],
        name_fr=next(nom["name"] for nom in species_data["names"] if nom["language"]["name"] == "fr"),
        types = types_fr,
        image_url=pokemon_data["sprites"]["front_default"] or "",
        height=pokemon_data["height"],
        weight=pokemon_data["weight"],
        evolves_from_number=previous_number)
    return 0

'''



## Désormais la fonction devra appeler Service métier. 
#''' Service métier demandera au départ à Repository de la présence du Pokémon dans la base de donnée 
#Si Repository est présent alors on retourne une valeur positive 
#Si Repository n'a pas la valeur alors il demande à Client API pour récupérer les valeurs 

#Ensuite, on récupère les valeurs pour les envoyer au service métier. Le service métier les envoie à Repo pour les héberger. '''











