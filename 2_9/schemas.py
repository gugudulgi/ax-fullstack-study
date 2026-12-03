# 요청·응답 데이터 모델 (Pydantic)
from pydantic import BaseModel, Field


# ── books ──
class BookIn(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)


class Book(BookIn):
    id: int
    available: bool = True


# ── loans ──
class Loan(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrowed_at: str
    returned_at: str | None = None
