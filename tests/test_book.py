import json
from app import app, mongo

def test_create_book():
    client = app.test_client()
    author_id = str(mongo.db.authors.insert_one({"name": "Author X"}).inserted_id)

    payload = {
        "title": "Book 1",
        "authorId": author_id,
        "genre": "Fiction",
        "yearPublished": 2023
    }
    response = client.post("/books",
                           data=json.dumps(payload),
                           content_type="application/json")

    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Book 1"
    assert data["author"]["name"] == "Author X"

def test_get_books():
    client = app.test_client()

    response = client.get("/books")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
