import bcrypt
from datetime import datetime, timedelta
from utils.const import (
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    JWT_EXPIRATION_TIME_MINUTES,
    JWT_EXPIRED_MSG,
    JWT_INVALID_MSG,
)
from models.user import User
import time
import jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from starlette.status import HTTP_401_UNAUTHORIZED


oauth_schema = OAuth2PasswordBearer(tokenUrl="/token")


# create hashed password
def get_hashed_password(password: str):
    password_bytes = password.encode("utf-8")
    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    # Convert bytes to string before returning so it saves correctly in DB
    return hashed_password.decode("utf-8")


# verify hashed password with plain password
def verify_password(plain_password: str, hashed_password: str):
    try:
        # plain_password comes from the login form
        # hashed_password comes from the database
        return bcrypt.checkpw(
            plain_password.encode("utf-8"), hashed_password.encode("utf-8")
        )
    except Exception as e:
        print(f"Error verifying password: {e}")
        return False

# Create access JWT token
def create_jwt_token(user: User):
    expiration = datetime.utcnow() + timedelta(minutes=JWT_EXPIRATION_TIME_MINUTES)
    jwt_payload = {"sub": user.username, "exp": expiration}
    jwt_token = jwt.encode(jwt_payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    return jwt_token

# check weather the token is valid
async def check_jwt_token(token: str = Depends(oauth_schema)):
    try:
        data = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Bad or expired token")
    return data["sub"]


# print(get_hashed_password("secret"))
