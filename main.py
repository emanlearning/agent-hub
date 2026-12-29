from fastapi import FastAPI, HTTPException
from starlette import status
from pythantic import Task
import sqlite3


app = FastAPI(
)
connection = sqlite3.connect(database="todos.db", check_same_thread=False)


@app.get("/hey")
def hello_world():
    word = "hello"
    return word

@app.get("/todo")
def todos():
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks")
    todos = cursor.fetchall()
    return todos

@app.post("/addtodo")
def add_todo(todo: Task):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", ((todo.task,)))

    connection.commit()
    cursor.close()
    # connection.close()

    return f"{todo.task} added to list"

@app.delete("/deltodo")
def del_todo(todo: int):
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM tasks WHERE task = ?",
        ((todo,))
    )
    connection.commit()
    cursor.close()
    return f"Task {todo} deleted from list"
    # if todo in todo_list:
    #     todo_list.remove(todo)
    # else:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)
    # return todo_list
