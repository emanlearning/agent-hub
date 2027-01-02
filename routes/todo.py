from fastapi import HTTPException, APIRouter
from fastapi.params import Depends
from starlette import status
from models.pythantic import Task
import sqlite3
from utils.security import check_jwt_token

# connect with sqlite database
connection = sqlite3.connect(database="todos.db", check_same_thread=False)

app_todo = APIRouter()

# show the to-do list
@app_todo.get("/todos")
def todos(username: str = Depends(check_jwt_token)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks WHERE username = ?", ((username),))
    todos = cursor.fetchall()
    cursor.close()
    return todos

# add the task to-do list
@app_todo.post("/addtodo")
def add_todo(todo: Task, username: str = Depends(check_jwt_token)):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO tasks (task, username) VALUES (?, ?)", ((todo.task, username)))

    connection.commit()
    cursor.close()

    return f"{todo.task} added to list"

# delete the task from to-do list
@app_todo.delete("/deltodo")
def del_todo(todo: str, username: str = Depends(check_jwt_token)):
    cursor = connection.cursor()
    result = cursor.execute(
        "DELETE FROM tasks WHERE task = ? AND username = ?",
        ((todo, username)),
    )
    connection.commit()

    if result.rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    else:
        cursor.close()
        return f"Task {todo} deleted from list"
