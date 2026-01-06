from pydantic import BaseModel, EmailStr

# What client sends
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

# What API returns
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

class UserLogin(BaseModel):
    email : EmailStr
    password : str
class LogCreate(BaseModel):
    title: str
    description: str
    user_id: int

class LogResponse(BaseModel):
    id: int
    title: str
    description: str
    user_id: int
    
    class Config:
        from_attributes = True

