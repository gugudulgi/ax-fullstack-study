# 백엔드 서버 (Python + FastAPI)

## 설치

```bash
pip install -r requirements.txt
```

## 실행

개발 모드 (자동 재시작):

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

또는

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API 문서

서버 실행 후 브라우저에서 접속:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 디렉토리 구조

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # 애플리케이션 진입점
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py        # 설정 관리
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # 의존성 주입
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── users.py     # 사용자 라우트
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py          # DB 모델
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── user.py          # Pydantic 스키마
│   ├── services/
│   │   ├── __init__.py
│   │   └── user_service.py  # 비즈니스 로직
│   └── db/
│       ├── __init__.py
│       └── session.py       # DB 세션 설정
├── .env                     # 환경 변수 (로컬 전용)
├── .env.example             # 환경 변수 예시
├── .gitignore
├── requirements.txt
└── README.md
```

## 주요 API 엔드포인트

| 메서드 | 경로 | 설명 |
|--------|------|------|
| GET | `/` | 서버 상태 확인 |
| GET | `/api/users` | 사용자 전체 조회 |
| GET | `/api/users/{user_id}` | 사용자 상세 조회 |
| POST | `/api/users` | 사용자 생성 |