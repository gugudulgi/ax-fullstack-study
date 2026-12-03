import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from main import app, reset_store

client = TestClient(app)

# 더미 데이터 (dummy_data.json)
DATA = json.loads((Path(__file__).parent / "dummy_data.json").read_text(encoding="utf-8"))
H = DATA["headers"]
LIB, M1, M2 = H["librarian"], H["member1"], H["member2"]


@pytest.fixture(autouse=True)
def clean():
    reset_store()


def add_book(title="어린 왕자", author="생텍쥐페리"):
    res = client.post("/books", json={"title": title, "author": author}, headers=LIB)
    assert res.status_code == 201
    return res.json()


def test_librarian_can_add_book():
    book = add_book()
    assert book == {"id": 1, "title": "어린 왕자", "author": "생텍쥐페리", "available": True}
    assert client.get("/books/1").json() == book


def test_member_cannot_add_book():
    res = client.post("/books", json={"title": "a", "author": "b"}, headers=M1)
    assert res.status_code == 403


def test_invalid_key():
    res = client.post("/books", json={"title": "a", "author": "b"},
                      headers=H["invalid"])
    assert res.status_code == 401


def test_book_not_found():
    assert client.get("/books/99").status_code == 404
    assert client.post("/books/99/borrow", headers=M1).status_code == 404


def test_borrow_return_flow():
    add_book()
    res = client.post("/books/1/borrow", headers=M1)
    assert res.status_code == 201
    assert res.json()["member_id"] == 1
    assert client.get("/books/1").json()["available"] is False
    assert client.get("/books", params={"available": True}).json() == []

    # 중복 대출
    assert client.post("/books/1/borrow", headers=M2).status_code == 409

    res = client.post("/books/1/return", headers=M1)
    assert res.status_code == 200
    assert res.json()["returned_at"] is not None
    assert client.get("/books/1").json()["available"] is True

    # 반납된 책 다시 반납
    assert client.post("/books/1/return", headers=M1).status_code == 409
    # 재대출
    assert client.post("/books/1/borrow", headers=M2).status_code == 201


def test_cannot_return_others_book():
    add_book()
    client.post("/books/1/borrow", headers=M1)
    assert client.post("/books/1/return", headers=M2).status_code == 403


def test_loan_lists():
    add_book()
    add_book("데미안", "헤세")
    client.post("/books/1/borrow", headers=M1)
    client.post("/books/2/borrow", headers=M2)

    mine = client.get("/loans/me", headers=M1).json()
    assert [l["book_id"] for l in mine] == [1]
    assert len(client.get("/loans", headers=LIB).json()) == 2
    assert client.get("/loans", headers=M1).status_code == 403
    assert client.get("/loans/me", headers=LIB).status_code == 403


def seed_books():
    for b in DATA["books"]:
        assert client.post("/books", json=b, headers=LIB).status_code == 201


@pytest.mark.parametrize("body", DATA["invalid_books"])
def test_invalid_book_body(body):
    assert client.post("/books", json=body, headers=LIB).status_code == 422


def test_seed_and_loan_scenario():
    seed_books()
    assert len(client.get("/books").json()) == len(DATA["books"])

    for step in DATA["loan_scenario"]:
        res = client.post(f"/books/{step['book_id']}/borrow", headers=H[step["member"]])
        assert res.status_code == 201

    borrowed = len(DATA["loan_scenario"])
    assert len(client.get("/books", params={"available": False}).json()) == borrowed
    assert len(client.get("/books", params={"available": True}).json()) == len(DATA["books"]) - borrowed
    assert len(client.get("/loans", headers=LIB).json()) == borrowed

    for name, header in (("member1", M1), ("member2", M2)):
        expected = sorted(s["book_id"] for s in DATA["loan_scenario"] if s["member"] == name)
        mine = sorted(l["book_id"] for l in client.get("/loans/me", headers=header).json())
        assert mine == expected


# ── 대여 권수 경계값 (MAX_LOANS) ──
from config import MAX_LOANS


def borrow_n(n, header=M1):
    """책을 n권 등록하고 차례로 빌린 뒤 각 응답 코드를 돌려준다."""
    for i in range(n):
        add_book(f"책{i + 1}", "저자")
    return [client.post(f"/books/{i + 1}/borrow", headers=header).status_code
            for i in range(n)]


def test_borrow_under_limit():
    # 경계 바로 아래: MAX_LOANS - 1권은 모두 성공
    assert borrow_n(MAX_LOANS - 1) == [201] * (MAX_LOANS - 1)


def test_borrow_exactly_limit():
    # 경계값: 정확히 MAX_LOANS권까지는 성공
    assert borrow_n(MAX_LOANS) == [201] * MAX_LOANS


def test_borrow_over_limit():
    # 경계 바로 위: MAX_LOANS + 1권째는 409로 거부되어야 한다
    codes = borrow_n(MAX_LOANS + 1)
    assert codes[:MAX_LOANS] == [201] * MAX_LOANS
    assert codes[MAX_LOANS] == 409, f"{MAX_LOANS + 1}권째 대출이 거부되지 않음: {codes}"


def test_limit_is_per_member():
    # 회원1이 한도까지 빌려도 회원2는 빌릴 수 있다
    borrow_n(MAX_LOANS)
    add_book("다른 책", "저자")
    assert client.post(f"/books/{MAX_LOANS + 1}/borrow", headers=M2).status_code == 201


def test_return_frees_slot():
    # 한도까지 빌린 뒤 1권 반납하면 다시 1권 빌릴 수 있다
    borrow_n(MAX_LOANS)
    assert client.post("/books/1/return", headers=M1).status_code == 200
    add_book("새 책", "저자")
    assert client.post(f"/books/{MAX_LOANS + 1}/borrow", headers=M1).status_code == 201


def test_limit_counts_only_active_loans():
    # 반납한 대출은 한도 계산에 들어가지 않는다
    borrow_n(MAX_LOANS)
    for i in range(MAX_LOANS):
        client.post(f"/books/{i + 1}/return", headers=M1)
    codes = [client.post(f"/books/{i + 1}/borrow", headers=M1).status_code
             for i in range(MAX_LOANS)]
    assert codes == [201] * MAX_LOANS


# ── 입력값 길이 경계값 (min_length=1) ──
@pytest.mark.parametrize("title,author,code", [
    ("", "저자", 422),     # 0자: 경계 바로 아래
    ("가", "저자", 201),   # 1자: 경계값
    ("가나", "저자", 201), # 2자: 경계 바로 위
    ("제목", "", 422),
    ("제목", "나", 201),
], ids=["title0", "title1", "title2", "author0", "author1"])
def test_text_length_boundary(title, author, code):
    res = client.post("/books", json={"title": title, "author": author}, headers=LIB)
    assert res.status_code == code


# ── 책 id 경계값 (등록된 책 1~2번) ──
@pytest.mark.parametrize("book_id,code", [
    (-1, 404), (0, 404), (1, 200), (2, 200), (3, 404),
], ids=["minus1", "zero", "first", "last", "last_plus1"])
def test_book_id_boundary(book_id, code):
    add_book()
    add_book("데미안", "헤세")
    assert client.get(f"/books/{book_id}").status_code == code
