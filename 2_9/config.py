# API 키 → 사용자 매핑 (X-API-Key 헤더로 전달)
API_KEYS = {
    "librarian-key": {"name": "사서", "role": "librarian"},
    "member1-key": {"id": 1, "name": "김철수", "role": "member"},
    "member2-key": {"id": 2, "name": "이영희", "role": "member"},
}

# 회원 1명이 동시에 빌릴 수 있는 최대 권수
MAX_LOANS = 3
