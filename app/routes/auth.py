from fastapi import APIRouter
from pydantic import BaseModel
from app.db.database import SessionLocal
from app.db.models import User

router = APIRouter()

class UserRequest(BaseModel):
    username: str
    password: str

@router.post("/signup")
def signup(user: UserRequest):
    db = SessionLocal()

    new_user = User(username=user.username, password=user.password)
    db.add(new_user)
    db.commit()

    return {"message": "User created"}

@router.post("/login")
def login(user: UserRequest):
    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.username == user.username,
        User.password == user.password
    ).first()

    if not existing_user:
        return {"error": "Invalid credentials"}

    return {"message": "Login successful", "user_id": existing_user.id}