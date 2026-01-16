from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    username: str
    password: str
    role: str

@app.post("/register/")
async def register(user: User):
    return {"message": "User registered successfully!", "user": user}

@app.post("/login/")
async def login(user: User):
    return {"message": "User logged in successfully!", "user": user}
