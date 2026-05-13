from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

todos=[]



class Todo(BaseModel):
    title:str
    complete:bool=False

@app.post("/create_todos")

def create_todo(todo:Todo):
    todos.append(todo.dict())
    return{
        "message":"Todo created",
        "data":todo
    }

@app.get("/todos")

def home():
    return{
        "message":"Todo API Running",
        "alldata":todos,
        "length":len(todos)
    }

@app.put("/todos/{todo_id}")

def update_todo(todo_id: int,update_todo: Todo):
    if todo_id>=len(todos):
        return{"error":"Todo not found"}
    todos[todo_id]=update_todo.dict()
    return{
        "message":"Todo updated",
        "data": todos[todo_id]
    }

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    if todo_id>=len(todos) or todo_id<0:
        return{
             "error":"Todo not found"
        }
    delete_todo=todos.pop(todo_id)
    return{
        "message":"Todo deleted",
        "data":delete_todo
    }
    