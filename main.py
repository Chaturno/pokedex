from fastapi import Depends, FastAPI, HTTPException
import requests
from services.pokemon_service import pokemon_service
from repositories.pokemon_repository import get_pokemon_from_db, get_stats_from_db, get_types_from_db, get_records_from_db, get_search_from_db, get_evolution_root_from_db, get_evolution_tree_from_db, get_all_pokemons_from_db
from schemas.pokemon import Pokemon
from db.database_connexion import get_connection
import json
from core.security import verify_token
#from repositories.pokemon_repository import get_pokemon_by_number
from clients.pokeapi import get_pokemon_from_api, get_evolution_chain_idurl_from_api,get_species_from_api, get_types_from_api
#from services.pokemon_service import get_pokemon_from_api, get_species_from_api, get_types_from_api
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional


BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
app = FastAPI()

app.add_middleware(    
    CORSMiddleware,    
    allow_origins=["*"],    
    allow_methods=["*"],    
    allow_headers=["*"],)

@app.get("/pokemons/{number}")
def get_pokemon(number: int):
    pokemon = get_pokemon_from_db(number)
    if pokemon is None:
        raise HTTPException(status_code=404, detail=f"Pokémon n°{number} introuvable")
    return pokemon

@app.get("/pokemons_from_API/{number}")
def get_pokemon_byAPI(number: int): ### Fonction volontairement créée pour récupérer les infos du Pokémon depuis l'API du serveur
    pokemon = get_pokemon_from_api(number)
    if pokemon is None:
        raise HTTPException(status_code=404, detail=f"Pokémon n°{number} introuvable")
    return pokemon



@app.get("/pokemons/{number}/scan", dependencies=[Depends(verify_token)])
def scan_pokemon(number: int):

    print("Appel du scan du Pokémon")
    return pokemon_service(number)
    

@app.get("/pokemons")
def get_all_pokemons():
    print("Appel des Pokémons de la base SQL")
    return get_all_pokemons_from_db()


@app.get("/",dependencies=[Depends(verify_token)])
def secu():
    return {"message": "Bienvenue !"}



@app.get("/stats/")
def get_stats():
    print("Appel des Pokémons de la base SQL")
    return get_stats_from_db()


@app.get("/stats/types")
def get_stats():
    print("Appel des Pokémons de la base SQL")
    return get_types_from_db()


@app.get("/stats/records")
def get_stats():
    print("Appel des Pokémons de la base SQL")
    return get_records_from_db()

@app.get("/search")
def search_pokemons(
type: Optional[str] = None,
min_height: Optional[int] = None,
max_height: Optional[int] = None, 
min_weight: Optional[int] = None,
max_weight: Optional[int] = None
):
    print("Appel des Pokémons de la base SQL")
    return get_search_from_db(type=type, min_height=min_height, max_height=max_height, min_weight=min_weight, max_weight=max_weight)


@app.get("/pokemons/{number}/evolutions")  ## EXO 20.3
def pokemons_evolution(number: int):
    print("Appel des évolutions du Pokémon")
    if get_pokemon_from_db(number) is None:
        raise HTTPException(status_code=404, detail=f"Pokémon n°{number} introuvable")
    print("Sortie de l'appel de la fonction get_pokemon_from_db")
    racine = get_evolution_root_from_db(number)
    print("Sortie de l'appel de la fonction get_evolution_root_from_db")
    return get_evolution_tree_from_db(racine)



'''
app.add_middleware(    
    CORSMiddleware,    
    allow_origins=["*"],    
    allow_methods=["*"],    
    allow_headers=["*"],)
'''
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











