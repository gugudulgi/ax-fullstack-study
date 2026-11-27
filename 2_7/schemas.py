# 요청·응답 데이터 모델 (Pydantic)
from pydantic import BaseModel, EmailStr, Field


# ── users ──
class Address(BaseModel):
    city: str
    zipcode: str


class UserIn(BaseModel):
    name: str = Field(min_length=2, max_length=20)
    age: int = Field(ge=0, le=150)
    email: EmailStr
    password: str = Field(min_length=8)
    tags: list[str] = []
    address: Address | None = None


class UserOut(BaseModel):  # password 제외
    id: int
    name: str
    age: int
    email: EmailStr
    tags: list[str]
    address: Address | None


# ── products ──
class ProductIn(BaseModel):
    name: str = Field(min_length=1)
    price: int = Field(ge=0)
    stock: int = Field(default=0, ge=0)


class Product(ProductIn):
    id: int


# ── memos ──
class MemoIn(BaseModel):
    title: str = Field(min_length=1)
    body: str = ""


class Memo(MemoIn):
    id: int
    created_at: str


# ── todos ──
class TodoIn(BaseModel):
    title: str = Field(min_length=1)


class Todo(TodoIn):
    id: int
    done: bool = False