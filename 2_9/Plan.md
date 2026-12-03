# 동네 도서관 대출 API (2_9)

## Context
README 요구사항은 세 가지다.
- FastAPI로 만든다.
- 사서는 책을 등록하고, 회원은 책을 빌리고 반납한다.
- 저장은 메모리에만 한다. 그래서 서버를 끄면 데이터가 사라진다.

스타일은 2_7을 따른다. Pydantic `XxxIn` / `Xxx` 스키마를 쓰고, `X-API-Key` 헤더로 역할을 구분하고, 에러 메시지는 한글로 쓴다.

---

## 파일 구성

| 파일 | 역할 |
|---|---|
| `requirements.txt` | fastapi, uvicorn, pydantic, httpx, pytest (2_8과 동일) |
| `config.py` | API 키 → 사용자 매핑 |
| `schemas.py` | Pydantic 데이터 모델 |
| `dependencies.py` | 인증·권한 의존성 |
| `main.py` | FastAPI 앱, 메모리 저장소, 엔드포인트 |
| `test_main.py` | pytest 테스트 (TestClient) |

---

## 사용자 / 인증 (`config.py`)

| API 키 (`X-API-Key`) | 이름 | 역할 | member_id |
|---|---|---|---|
| `librarian-key` | 사서 | librarian | - |
| `member1-key` | 김철수 | member | 1 |
| `member2-key` | 이영희 | member | 2 |

없는 키로 요청하면 **401**, 역할이 맞지 않으면 **403**을 돌려준다.

---

## 데이터 모델 (`schemas.py`)

**BookIn** (책 등록 요청)
| 필드 | 타입 | 규칙 |
|---|---|---|
| title | str | 1자 이상 |
| author | str | 1자 이상 |

**Book** (BookIn에 아래 필드를 더한 것)
| 필드 | 타입 | 기본값 |
|---|---|---|
| id | int | 자동 증가 |
| available | bool | True |

**Loan** (대출 기록)
| 필드 | 타입 | 설명 |
|---|---|---|
| id | int | 자동 증가 |
| book_id | int | 빌린 책 |
| member_id | int | 빌린 회원 |
| borrowed_at | str | 대출 시각 (ISO) |
| returned_at | str \| None | 반납 시각, 반납 전이면 None |

**메모리 저장소** (`main.py`): `books: dict[int, Book]`, `loans: dict[int, Loan]`, id 카운터

---

## 엔드포인트

| 메서드 | 경로 | 권한 | 설명 | 주요 응답 |
|---|---|---|---|---|
| POST | `/books` | 사서 | 책 등록 | 201 Book |
| GET | `/books?available=` | 누구나 | 책 목록 (대출 가능 여부로 필터) | 200 list[Book] |
| GET | `/books/{id}` | 누구나 | 책 상세 | 200 / 404 |
| POST | `/books/{id}/borrow` | 회원 | 대출 | 201 Loan / 404 / 409 이미 대출 중 |
| POST | `/books/{id}/return` | 회원 | 반납 (본인이 빌린 책만) | 200 Loan / 404 / 409 대출 중 아님 / 403 남의 대출 |
| GET | `/loans/me` | 회원 | 내 대출 기록 | 200 list[Loan] |
| GET | `/loans` | 사서 | 전체 대출 기록 | 200 list[Loan] |

---

## 대출 흐름

```
[사서] POST /books ──▶ Book(available=True)
[회원] POST /books/{id}/borrow ──▶ Loan 생성, available=False
        └─ 이미 빌려진 책이면 409
[회원] POST /books/{id}/return ──▶ returned_at 기록, available=True
        └─ 다른 회원이 빌린 책이면 403
```

---

## 테스트 (`test_main.py`)
- 각 테스트 전에 fixture로 저장소를 초기화한다.
- 권한: 회원이 책을 등록하면 403, 잘못된 키로 요청하면 401
- 흐름: 등록, 대출, 중복 대출(409), 반납, 재대출 성공
- 다른 회원이 반납을 시도하면 403
- `/loans/me`에는 내 기록만 나온다.

## 검증
1. `cd 2_9 && pip install -r requirements.txt && pytest -q`
2. `uvicorn main:app --reload`를 실행하고 `/docs`에서 `X-API-Key`를 넣어 직접 호출해 본다.
