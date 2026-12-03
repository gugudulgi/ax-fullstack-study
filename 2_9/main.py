# 동네 도서관 대출 API (메모리 저장)
from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException

from dependencies import librarian_only, member_only
from schemas import Book, BookIn, Loan

app = FastAPI(title="동네 도서관 대출 API")

# ── 메모리 저장소 (서버를 끄면 사라짐) ──
books: dict[int, Book] = {}
loans: dict[int, Loan] = {}
next_ids = {"book": 1, "loan": 1}


def reset_store():
    books.clear()
    loans.clear()
    next_ids.update(book=1, loan=1)


def find_book(book_id: int) -> Book:
    book = books.get(book_id)
    if book is None:
        raise HTTPException(404, "책을 찾을 수 없습니다.")
    return book


def now() -> str:
    return datetime.now().isoformat(timespec="seconds")


# ── books ──
@app.post("/books", response_model=Book, status_code=201)
def create_book(data: BookIn, _: dict = Depends(librarian_only)):
    book = Book(id=next_ids["book"], **data.model_dump())
    books[book.id] = book
    next_ids["book"] += 1
    return book


@app.get("/books", response_model=list[Book])
def list_books(available: bool | None = None):
    result = list(books.values())
    if available is not None:
        result = [b for b in result if b.available == available]
    return result


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    return find_book(book_id)


@app.post("/books/{book_id}/borrow", response_model=Loan, status_code=201)
def borrow_book(book_id: int, user: dict = Depends(member_only)):
    book = find_book(book_id)
    if not book.available:
        raise HTTPException(409, "이미 대출 중인 책입니다.")
    loan = Loan(id=next_ids["loan"], book_id=book_id,
                member_id=user["id"], borrowed_at=now())
    loans[loan.id] = loan
    next_ids["loan"] += 1
    book.available = False
    return loan


@app.post("/books/{book_id}/return", response_model=Loan)
def return_book(book_id: int, user: dict = Depends(member_only)):
    book = find_book(book_id)
    active = next((l for l in loans.values()
                   if l.book_id == book_id and l.returned_at is None), None)
    if active is None:
        raise HTTPException(409, "대출 중인 책이 아닙니다.")
    if active.member_id != user["id"]:
        raise HTTPException(403, "본인이 빌린 책만 반납할 수 있습니다.")
    active.returned_at = now()
    book.available = True
    return active


# ── loans ──
@app.get("/loans/me", response_model=list[Loan])
def my_loans(user: dict = Depends(member_only)):
    return [l for l in loans.values() if l.member_id == user["id"]]


@app.get("/loans", response_model=list[Loan])
def all_loans(_: dict = Depends(librarian_only)):
    return list(loans.values())
