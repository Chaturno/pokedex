from fastapi import FastAPI
import requests

from schemas.pokemon import Pokemon


BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
SPECIES_URL = "https://pokeapi.co/api/v2/pokemon-species/"
EVOLUTION_CHAIN_URL = "https://pokeapi.co/api/v2/evolution-chain/"

def get_pokemon_from_api(pokemon_number: int):
    response = requests.get(
        BASE_URL + f"{pokemon_number}",
        timeout=10
    )
    response.raise_for_status()
    return response.json()

def get_species_from_api(pokemon_number: int):
    response = requests.get(
        SPECIES_URL + f"{pokemon_number}",
        timeout=10
    )    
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
    







        




"""
            previous_species = pokemon_species["evolves_from_species"]
        if previous_species is not None:
            previous_number = int(previous_species["url"].rstrip("/").split("/")[-1])
            if previous_number > 151:
                previous_number = None

        pokemon = Pokemon(
            number=pokemon_data["id"],
            name=pokemon_data["name"],
            name_fr=next(nom["name"] for nom in pokemon_species["names"] if nom["language"]["name"] == "fr"),
            types=pokemon_types,
            image_url=pokemon_data["sprites"]["front_default"] or "",
            height=pokemon_data["height"],
            weight=pokemon_data["weight"],
            evolves_from_number=previous_number,
        )
        import_from_api_2_db(pokemon)
        return pokemon

"""
    


"""
else:
        print("Absent dans le SQL")
        pokemon_data = get_pokemon_from_api(pokemon_number)
        pokemon_species = get_species_from_api(pokemon_number)

        pokemon_types = []
        for element in pokemon_data["types"]:
            types_data = get_types_from_api(element["type"]["url"])
            nom_fr = next(nom["name"] for nom in types_data["names"] if nom["language"]["name"] == "fr")
            pokemon_types.append(nom_fr)

        previous_number = None
        previous_species = pokemon_species["evolves_from_species"]
        if previous_species is not None:
            previous_number = int(previous_species["url"].rstrip("/").split("/")[-1])
            if previous_number > 151:
                previous_number = None

        pokemon = Pokemon(
            number=pokemon_data["id"],
            name=pokemon_data["name"],
            name_fr=next(nom["name"] for nom in pokemon_species["names"] if nom["language"]["name"] == "fr"),
            types=pokemon_types,
            image_url=pokemon_data["sprites"]["front_default"] or "",
            height=pokemon_data["height"],
            weight=pokemon_data["weight"],
            evolves_from_number=previous_number,
        )
        import_from_api_2_db(pokemon)
        return pokemon


"""






