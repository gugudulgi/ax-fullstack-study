"""기본 API 동작 테스트."""


def test_create_book_201(client):
    res = client.post("/books", json={"title": "클린 코드", "author": "로버트 마틴"})
    assert res.status_code == 201
    body = res.json()
    assert body["title"] == "클린 코드"
    assert body["available"] is True


def test_list_books_available_filter(client, make_book, borrow):
    b1, b2 = make_book("A"), make_book("B")
    borrow(b1)
    assert {b["id"] for b in client.get("/books").json()} == {b1, b2}
    assert [b["id"] for b in client.get("/books?available=true").json()] == [b2]
    assert [b["id"] for b in client.get("/books?available=false").json()] == [b1]


def test_create_loan_201_and_member_loans(client, make_book, borrow):
    b1 = make_book()
    res = borrow(b1, "lee")
    assert res.status_code == 201
    assert res.json()["returned"] is False
    loans = client.get("/members/lee/loans").json()
    assert [l["book_id"] for l in loans] == [b1]


def test_return_frees_book_and_member_list(client, make_book, borrow):
    b1 = make_book()
    loan_id = borrow(b1).json()["id"]
    res = client.post(f"/loans/{loan_id}/return")
    assert res.status_code == 200
    assert res.json()["returned"] is True
    assert client.get("/members/kim/loans").json() == []
    assert borrow(b1, "park").status_code == 201  # 반납 후 재대출 가능


def test_validation_error_format(client):
    res = client.post("/books", json={"title": "제목만"})
    assert res.status_code == 422
    assert set(res.json()) == {"code", "message"}
    assert res.json()["code"] == "VALIDATION_ERROR"
