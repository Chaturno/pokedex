from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_types_from_api, get_evolution_chain_from_api
from repositories.pokemon_repository import presence_francaise, get_pokemon_from_db, import_from_api_2_db, import_evolution_2_db
from schemas.pokemon import Pokemon


## Créer la route FastAPI
## Service métier 

INTERNE_URL = "127.0.0.1"
POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

def pokemon_service(pokemon_number: int):
    if presence_francaise(pokemon_number):
        print("Présent dans le SQL en français")
        result = get_pokemon_from_db(pokemon_number)
        return result
    # Vérification de la présence du Pokémon dans la base de données interne _ REPOSITORY:
    result = get_pokemon_from_db(pokemon_number)
    if result:
        print("Présent dans le SQL")
        return result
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

def save_evolutions(etape):
    from_number = etape["from_number"]
    to_number = etape["to_number"]
    import_evolution_2_db(from_number, to_number)


