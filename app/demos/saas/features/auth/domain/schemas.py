from pydantic import BaseModel

class LoginRequest(BaseModel):
    email: str

class User(BaseModel):
    id: str
    email: str
    name: str
    role: str

class LoginResponse(BaseModel):
    access_token: str
    user: User