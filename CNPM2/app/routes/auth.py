
from fastapi import APIRouter, HTTPException
from passlib.hash import bcrypt
import jwt, os
from app.config import db
from app.models import User

router = APIRouter()
SECRET_KEY = os.getenv("SECRET_KEY", "secret123")

@router.post("/register")
def register(user: User):
    if db.users.find_one({"email": user.email}):
        raise HTTPException(400, "Email already registered")
    hashed_pw = bcrypt.hash(user.password)
    db.users.insert_one({"email": user.email, "password": hashed_pw})
    return {"msg": "User registered successfully"}

@router.post("/login")
def login(user: User):
    db_user = db.users.find_one({"email": user.email})
    if not db_user or not bcrypt.verify(user.password, db_user["password"]):
        raise HTTPException(401, "Invalid credentials")
    token = jwt.encode({"email": user.email}, SECRET_KEY, algorithm="HS256")
    return {"access_token": token}
