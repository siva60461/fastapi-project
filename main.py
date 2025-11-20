from fastapi import FastAPI
from passlib.context import CryptContext
from database import SessionLocal
from models import User
from schemas import RegisterSchema
 
app = FastAPI()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
 
 
@app.post("/register_service")
def register_user(data: RegisterSchema):
    db = SessionLocal()
    hashed = pwd_context.hash(str(data.password))
    user = User(username=data.username, password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return {"message": "User registered successfully", "user_id": user.id}
