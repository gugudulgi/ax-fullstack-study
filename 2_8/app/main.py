"""도서 대출 API (메모리 저장)."""
from itertools import count

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

MAX_LOANS_PER_MEMBER = 3

app = FastAPI(title="Library API")


# ---------- 저장소 (메모리) ----------
books: dict[int, dict] = {}
loans: dict[int, dict] = {}
_book_seq = count(1)
_loan_seq = count(1)


def reset_store() -> None:
    """테스트용 저장소 초기화."""
    global _book_seq, _loan_seq
    books.clear()
    loans.clear()
    _book_seq = count(1)
    _loan_seq = count(1)


# ---------- 에러: 모든 응답을 {"code", "message"} 형식으로 ----------
class ApiError(Exception):
    def __init__(self, status_code: int, code: str, message: str):
        self.status_code = status_code
        self.code = code
        self.message = message


def _error(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"code": code, "message": message})


@app.exception_handler(ApiError)
async def api_error_handler(_: Request, exc: ApiError):
    return _error(exc.status_code, exc.code, exc.message)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_: Request, exc: RequestValidationError):
    errors = exc.errors()
    first = errors[0] if errors else {}
    loc = ".".join(str(p) for p in first.get("loc", []))
    return _error(422, "VALIDATION_ERROR", f"{loc}: {first.get('msg', 'invalid request')}")


@app.exception_handler(StarletteHTTPException)
async def http_error_handler(_: Request, exc: StarletteHTTPException):
    codes = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}
    return _error(exc.status_code, codes.get(exc.status_code, "HTTP_ERROR"), str(exc.detail))


@app.exception_handler(Exception)
async def unhandled_error_handler(_: Request, exc: Exception):
    return _error(500, "INTERNAL_ERROR", "서버 내부 오류가 발생했습니다.")


# ---------- 스키마 ----------
class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)


class LoanCreate(BaseModel):
    book_id: int
    member_name: str = Field(min_length=1)


# ---------- 헬퍼 ----------
def _active_loan_for_book(book_id: int) -> dict | None:
    return next((l for l in loans.values() if l["book_id"] == book_id and not l["returned"]), None)


def _active_loans_for_member(member_name: str) -> list[dict]:
    return [l for l in loans.values() if l["member_name"] == member_name and not l["returned"]]


def _book_view(book: dict) -> dict:
    return {**book, "available": _active_loan_for_book(book["id"]) is None}


# ---------- 라우트 ----------
@app.post("/books", status_code=201)
def create_book(body: BookCreate):
    book_id = next(_book_seq)
    books[book_id] = {"id": book_id, "title": body.title, "author": body.author}
    return _book_view(books[book_id])


@app.get("/books")
def list_books(available: bool | None = None):
    result = [_book_view(b) for b in books.values()]
    if available is not None:
        result = [b for b in result if b["available"] == available]
    return result


@app.post("/loans", status_code=201)
def create_loan(body: LoanCreate):
    if body.book_id not in books:  # R1
        raise ApiError(404, "BOOK_NOT_FOUND", f"책을 찾을 수 없습니다: {body.book_id}")
    if _active_loan_for_book(body.book_id):  # R2
        raise ApiError(409, "BOOK_ON_LOAN", f"이미 대출 중인 책입니다: {body.book_id}")
    if len(_active_loans_for_member(body.member_name)) >= MAX_LOANS_PER_MEMBER:  # R3
        raise ApiError(409, "LOAN_LIMIT", f"회원당 최대 {MAX_LOANS_PER_MEMBER}권까지 대출할 수 있습니다.")

    loan_id = next(_loan_seq)
    loans[loan_id] = {
        "id": loan_id,
        "book_id": body.book_id,
        "member_name": body.member_name,
        "returned": False,
    }
    return loans[loan_id]


@app.post("/loans/{loan_id}/return")
def return_loan(loan_id: int):
    loan = loans.get(loan_id)
    if loan is None:  # R1
        raise ApiError(404, "LOAN_NOT_FOUND", f"대출을 찾을 수 없습니다: {loan_id}")
    if loan["returned"]:  # R4
        raise ApiError(409, "ALREADY_RETURNED", f"이미 반납된 대출입니다: {loan_id}")
    loan["returned"] = True
    return loan


@app.get("/members/{member_name}/loans")
def member_loans(member_name: str):
    return _active_loans_for_member(member_name)
