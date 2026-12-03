import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_store


@pytest.fixture
def client():
    reset_store()
    return TestClient(app)


@pytest.fixture
def make_book(client):
    def _make(title="책", author="저자"):
        res = client.post("/books", json={"title": title, "author": author})
        assert res.status_code == 201
        return res.json()["id"]
    return _make


@pytest.fixture
def borrow(client):
    def _borrow(book_id, member="kim"):
        return client.post("/loans", json={"book_id": book_id, "member_name": member})
    return _borrow
