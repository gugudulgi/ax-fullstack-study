from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}


# 경로 파라미터: /users/3  → user_id가 int로 자동 변환
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}


# 쿼리 파라미터: /search?q=fastapi&page=2  (page는 기본값 1)
@app.get("/search")
def search(q: str, page: int = 1, size: int = 10):
    return {"q": q, "page": page, "size": size}


# 선택 쿼리 파라미터: /items  또는  /items?category=book
@app.get("/items")
def items(category: str | None = None):
    if category:
        return {"filter": category}
    return {"filter": "전체"}


# 경로 + 쿼리 함께: /users/3/posts?limit=5
@app.get("/users/{user_id}/posts")
def user_posts(user_id: int, limit: int = 10):
    return {"user_id": user_id, "limit": limit}


# 같은 경로, 다른 메서드
@app.post("/ping")
def ping_post():
    return {"method": "POST"}


@app.delete("/ping")
def ping_delete():
    return {"method": "DELETE"}
