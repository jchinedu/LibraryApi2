import json
from app import app, mongo

def test_create_author():
    client = app.test_client()

    payload = {"name": "Test Author", "bio": "Sample bio"}
    response = client.post("/authors",
                           data=json.dumps(payload),
                           content_type="application/json")

    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Test Author"

def test_get_authors():
    client = app.test_client()

    response = client.get("/authors")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
