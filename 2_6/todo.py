from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Todo(BaseModel):
    title: str
    done: bool = False

todos: dict[int, Todo] = {}

@app.get("/todos")
def list_todos():
    return todos

@app.post("/todos")
def create_todo(todo: Todo):
    new_id = max(todos, default=0) + 1
    todos[new_id] = todo
    return {"id": new_id, "title": todo.title, "done": todo.done}

@app.delete("/todos/{id}")
def delete_todo(id: int):
    if id not in todos:
        raise HTTPException(404, "없는 ID")
    todo = todos.pop(id)
    return {"id": id, **todo.model_dump()}