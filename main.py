from fastapi import FastAPI, HTTPException
from starlette import status
from routes.todo import app_todo
from utils.security import get_hashed_password, verify_password, create_jwt_token
from models.user import User
import sqlite3


# create the fastapi app
app = FastAPI(
)

connection = sqlite3.connect(database="users.db", check_same_thread=False)

app.include_router(
    app_todo,
    prefix="/todo",
)

# for checking the app is working
@app.get("/healthcheck")
def healthcheck():
    return "ok"

# register the user
@app.post("/register")
def register(user: User):
    hashed_password = get_hashed_password(user.password)
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ((user.username, hashed_password,)))
    connection.commit()
    cursor.close()
    return {"message": "user registered"}

# authorization for user
@app.post("/login")
def login(user : User):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", ((user.username,)))
    row = cursor.fetchone()
    cursor.close()
    if row and verify_password(user.password, row[2]):
        jwt_token = create_jwt_token(user)
        return {"access_token": jwt_token}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="login failed")

