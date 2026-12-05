from pydantic import BaseModel

class Pokemon(BaseModel):
    number: int
    name: str
    name_fr: str
    types: list[str]
    image_url: str
    height: int
    weight: int
    evolves_from_number: int | None = None

class PokemonType(BaseModel):
    id: int
    name: str
    name_fr: str

class Attack(BaseModel):
    id: int
    name: str
    name_fr: str
    type: str
    power: int | None = None
    accuracy: int | None = None
    pp: int | None = None