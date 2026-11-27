from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message:": "hello world!"}

@app.get("/hello/{name}")
def helloname(name: str):
    return {"message": f"안녕하세요, {name}님!"}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}



# 실행
# uvicorn server:app --reload