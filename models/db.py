# models/db.py
from models.models import Sheep

class FakeDB:
    def __init__(self):
        self.data = {}

    def get_sheep(self, sheep_id: int):
        return self.data.get(sheep_id)

    def add_sheep(self, sheep: Sheep):
        self.data[sheep.id] = sheep
        return sheep

    def list_sheep(self):
        # Return a stable list of Sheep instances
        return list(self.data.values())

    def update_sheep(self, sheep_id: int, updates: dict):
        sheep = self.data.get(sheep_id)
        if not sheep:
            return None
        # pydantic v2 (model_dump) vs v1 (dict) compatibility
        try:
            base = sheep.model_dump()
        except AttributeError:
            base = sheep.dict()
        updated = Sheep(**{**base, **updates})
        self.data[sheep_id] = updated
        return updated

    def delete_sheep(self, sheep_id: int):
        return self.data.pop(sheep_id, None)


# Seed data
db = FakeDB()
db.data = {
    1: Sheep(id=1, name="Spice",  breed="Gotland",          sex="ewe"),
    2: Sheep(id=2, name="Blondie",breed="Polypay",          sex="ram"),
    3: Sheep(id=3, name="Deedee", breed="Jacobs Four Horns",sex="ram"),
    4: Sheep(id=4, name="Rommy",  breed="Romney",           sex="ewe"),
    5: Sheep(id=5, name="Vala",   breed="Valais Blacknose", sex="ewe"),
    6: Sheep(id=6, name="Esther", breed="Border Leicester", sex="ewe"),
}
