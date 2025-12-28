from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Test Case Generator Demo")

class User(BaseModel):
    name: str
    email: str
    age: int

@app.get("/users/{id}")
def get_user(id: int):
    return {
        "id": id,
        "name": "Test User",
        "email": "test@mail.com"
    }

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created",
        "data": user
    }
