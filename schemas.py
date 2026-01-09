from pydantic import BaseModel
 
class RegisterSchema(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
 
    class Config:
        orm_mode = True
 