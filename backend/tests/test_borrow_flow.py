from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_full_flow():
    member = client.post("/members", json={"name": "Test"}).json()
    book = client.post("/books", json={"title": "Clean Code", "author": "Uncle Bob"}).json()

    r = client.post("/borrow", json={"member_id": member["id"], "book_id": book["id"]})
    assert r.status_code == 200

    borrowed = client.get(f"/members/{member['id']}/borrowed-books").json()
    assert len(borrowed) == 1

    client.post("/return", json={"member_id": member["id"], "book_id": book["id"]})
