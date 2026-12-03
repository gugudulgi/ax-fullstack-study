"""규칙 R1~R4 테스트. 모든 에러는 {"code","message"} 형식이어야 한다."""


def assert_error(res, status, code):
    assert res.status_code == status
    body = res.json()
    assert set(body) == {"code", "message"}
    assert body["code"] == code


# R1 없는 책·대출 → 404
def test_r1_loan_unknown_book(client, borrow):
    assert_error(borrow(999), 404, "BOOK_NOT_FOUND")


def test_r1_return_unknown_loan(client):
    assert_error(client.post("/loans/999/return"), 404, "LOAN_NOT_FOUND")


# R2 이미 대출 중인 책 → 409
def test_r2_book_on_loan(client, make_book, borrow):
    b1 = make_book()
    assert borrow(b1, "kim").status_code == 201
    assert_error(borrow(b1, "lee"), 409, "BOOK_ON_LOAN")


# R3 한 회원 동시 최대 3권 → 409
def test_r3_loan_limit(client, make_book, borrow):
    ids = [make_book(f"책{i}") for i in range(4)]
    for b in ids[:3]:
        assert borrow(b, "kim").status_code == 201
    assert_error(borrow(ids[3], "kim"), 409, "LOAN_LIMIT")
    assert borrow(ids[3], "lee").status_code == 201  # 다른 회원은 영향 없음


def test_r3_limit_released_after_return(client, make_book, borrow):
    ids = [make_book(f"책{i}") for i in range(4)]
    loan_ids = [borrow(b, "kim").json()["id"] for b in ids[:3]]
    client.post(f"/loans/{loan_ids[0]}/return")
    assert borrow(ids[3], "kim").status_code == 201


# R4 이미 반납한 대출 재반납 → 409
def test_r4_already_returned(client, make_book, borrow):
    loan_id = borrow(make_book()).json()["id"]
    assert client.post(f"/loans/{loan_id}/return").status_code == 200
    assert_error(client.post(f"/loans/{loan_id}/return"), 409, "ALREADY_RETURNED")
