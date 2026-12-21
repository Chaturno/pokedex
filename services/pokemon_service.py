from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_types_from_api, get_pokemon_min_chaine, get_attack_from_api
from repositories.pokemon_repository import presence_francaise, get_pokemon_from_db, import_from_api_2_db, save_evolutions_in_db, get_type_from_db, save_type_in_db, get_attack_from_db, save_attack_in_db, save_pokemon_attack_in_db
from schemas.pokemon import Pokemon, PokemonType, Attack


## Créer la route FastAPI
## Service métier 

INTERNE_URL = "127.0.0.1"
POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

def pokemon_service(pokemon_number: int):
    evolutions = get_pokemon_min_chaine(pokemon_number)
    save_evolutions_in_db(evolutions)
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
            pokemon_types.append(get_type_fr(element["type"]["name"], element["type"]["url"]))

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
            height=pokemon_data["height"]*10,
            weight=pokemon_data["weight"]*100,
            evolves_from_number=previous_number,
        )
        import_from_api_2_db(pokemon)
        
        ## EXO 21.2 : attaques du Pokémon
        liste_attaques = pokemon_data["moves"]

        for element in liste_attaques:
            attack_url = element["move"]["url"]
            attack_number = int(attack_url.rstrip("/").split("/")[-1])

            attack = get_attack_from_db(attack_number)

            if attack is None:
                print("Attaque absente de la base :", attack_number)
                attack_data = get_attack_from_api(attack_number)

                attack_name_fr = attack_data["name"]
                for nom in attack_data["names"]:
                    if nom["language"]["name"] == "fr":
                        attack_name_fr = nom["name"]

                attack_type_fr = get_type_fr(attack_data["type"]["name"], attack_data["type"]["url"])

                attack = Attack(
                    id=attack_data["id"],
                    name=attack_data["name"],
                    name_fr=attack_name_fr,
                    type=attack_type_fr,
                    power=attack_data["power"],
                    accuracy=attack_data["accuracy"],
                    pp=attack_data["pp"],
                )
                save_attack_in_db(attack)
            else:
                print("Attaque déjà dans la base :", attack_number)

            # Étape 4 : on enregistre le lien entre le Pokémon et l'attaque
            save_pokemon_attack_in_db(pokemon.number, attack.id)

        return pokemon
    

def get_type_fr(type_name: str, type_url: str):  ## EXO 12.5
    pokemon_type = get_type_from_db(type_name)
    if pokemon_type is None:
        types_data = get_types_from_api(type_url)
        pokemon_type = PokemonType(
            id=types_data["id"],
            name=types_data["name"],
            name_fr=next((nom["name"] for nom in types_data["names"] if nom["language"]["name"] == "fr"), types_data["name"]),
        )
        save_type_in_db(pokemon_type)
    else:
        print("Type trouvé dans la db")
    return pokemon_type.name_fr


