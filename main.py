
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    username: str
    email: str
    password: str

@app.get("/")
def home():
    return {"message": "Signup API is running"}

@app.post("/signup")
def signup(user: User):
    return {
        "message": f"Signup successful! Welcome {user.username}"
    }
