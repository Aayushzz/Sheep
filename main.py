# main.py
from fastapi import FastAPI, HTTPException, status
from models.models import Sheep
from models.db import db

app = FastAPI()

# Read by ID (you already have this)
@app.get("/sheep/{sheep_id}", response_model=Sheep)
def get_sheep(sheep_id: int):
    sheep = db.get_sheep(sheep_id)
    if not sheep:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return sheep

# Create (you likely already added this)
@app.post("/sheep", response_model=Sheep, status_code=status.HTTP_201_CREATED)
def create_sheep(sheep: Sheep):
    db.add_sheep(sheep)
    return sheep

# ✅ Read all
@app.get("/sheep", response_model=list[Sheep])
def get_all_sheep():
    return db.list_sheep()

# ✅ Update (full update via PUT)
@app.put("/sheep/{sheep_id}", response_model=Sheep)
def update_sheep(sheep_id: int, payload: Sheep):
    if sheep_id != payload.id:
        raise HTTPException(status_code=400, detail="Path id and body id must match")
    updated = db.update_sheep(sheep_id, updates={
        "id": payload.id,
        "name": payload.name,
        "breed": payload.breed,
        "sex": payload.sex,
    })
    if not updated:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return updated

# ✅ Delete
@app.delete("/sheep/{sheep_id}", response_model=Sheep)
def delete_sheep(sheep_id: int):
    removed = db.delete_sheep(sheep_id)
    if not removed:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return removed
