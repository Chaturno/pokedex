from fastapi import FastAPI
import requests

from schemas.pokemon import Pokemon


BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
SPECIES_URL = "https://pokeapi.co/api/v2/pokemon-species/"
EVOLUTION_CHAIN_URL = "https://pokeapi.co/api/v2/evolution-chain/"
ATTACK_URL = "https://pokeapi.co/api/v2/move/"

def get_pokemon_from_api(pokemon_number: int):
    response = requests.get(
        BASE_URL + f"{pokemon_number}")
    response.raise_for_status()
    return response.json()

def get_species_from_api(pokemon_number: int):
    response = requests.get(
        SPECIES_URL + f"{pokemon_number}")    
    response.raise_for_status()
    return response.json()

def get_types_from_api(types_url: str):
    response = requests.get(types_url)
    response.raise_for_status()
    return response.json()

"""
## EXO 20.2 et EXO 20.3
    Pour récupérer la chaine d'évolution d'un pokemon, il faut : 
        -Récupérer dans la fiche du pokemon pokemon l'url de l'espèce (contenant les infos de l'espèce) : champ species
        -Récupérer dans la fiche de l'espèce l'url de la chaine d'évolution  : champ evolution-chain
    
    """

def get_evolution_chain_idurl_from_api(pokemon_number: int):   ## EXO 20.2
    pokemon_species = get_species_from_api(pokemon_number)
    evolution_chain_url = pokemon_species["evolution_chain"]["url"]
    response = requests.get(evolution_chain_url)
    response.raise_for_status()
    return response.json()

def get_pokemon_min_chaine(pokemon_number: int): ## EXO 20.2
    pokemon_chaine = get_evolution_chain_idurl_from_api(pokemon_number)
    chaine = pokemon_chaine["chain"]

    evolutions = []
    etapes = [chaine]  
    for etape in etapes:
        from_number = int(etape["species"]["url"].rstrip("/").split("/")[-1])
        for etape_suivante in etape["evolves_to"]:
            to_number = int(etape_suivante["species"]["url"].rstrip("/").split("/")[-1])
            if from_number <= 151 and to_number <= 151:
                evolutions.append({"from_number": from_number, "to_number": to_number})
            etapes.append(etape_suivante)

    return evolutions

def get_attack_from_api(attack_number: int):  ## EXO 21.2
    response = requests.get(ATTACK_URL + f"{attack_number}")
    response.raise_for_status()
    return response.json()



