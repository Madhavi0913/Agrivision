from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import hashlib
import uuid
from database import db

router = APIRouter()
users_collection = db["users"]

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register")
async def register(data: RegisterRequest):
    if users_collection.find_one({"email": data.email}):
        raise HTTPException(status_code=400, detail="Email already registered")
        
    user_id = str(uuid.uuid4())
    user_data = {
        "user_id": user_id,
        "name": data.name,
        "email": data.email,
        "password": hash_password(data.password)
    }
    users_collection.insert_one(user_data)
    
    return {"message": "User registered successfully", "user_id": user_id, "name": data.name}

@router.post("/login")
async def login(data: LoginRequest):
    user = users_collection.find_one({"email": data.email, "password": hash_password(data.password)})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
        
    return {"message": "Login successful", "user_id": user["user_id"], "name": user["name"]}
