# If imports fail in your environment, uncomment the next two lines:
# import sys, os
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    new_sheep = {
        "id": 7,
        "name": "Suffie",
        "breed": "Suffolk",
        "sex": "ewe"
    }
    response = client.post("/sheep", json=new_sheep)
    assert response.status_code == 201
    assert response.json() == new_sheep

    get_response = client.get(f"/sheep/{new_sheep['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == new_sheep



def test_read_all_sheep():
    resp = client.get("/sheep")
    assert resp.status_code == 200
    flock = resp.json()
    assert isinstance(flock, list)
    # Should include the seeded Spice (id=1)
    assert any(s["id"] == 1 and s["name"] == "Spice" for s in flock)



def test_update_sheep():

    new_id = 801
    create_payload = {"id": new_id, "name": "F1-Bella", "breed": "F1", "sex": "ewe"}
    client.post("/sheep", json=create_payload)

  
    updated_payload = {"id": new_id, "name": "F1-Bella-Updated", "breed": "F1", "sex": "ewe"}
    put_resp = client.put(f"/sheep/{new_id}", json=updated_payload)

   
    assert put_resp.status_code == 200
    assert put_resp.json() == updated_payload

 
    get_resp = client.get(f"/sheep/{new_id}")
    assert get_resp.status_code == 200
    assert get_resp.json() == updated_payload


def test_delete_sheep():

    new_id = 901
    create_payload = {"id": new_id, "name": "Babydoll-Bob", "breed": "Babydoll", "sex": "ram"}
    client.post("/sheep", json=create_payload)


    del_resp = client.delete(f"/sheep/{new_id}")
    assert del_resp.status_code == 200
    assert del_resp.json() == create_payload

    get_resp = client.get(f"/sheep/{new_id}")
    assert get_resp.status_code == 404
