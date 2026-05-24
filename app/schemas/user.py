from pydantic import BaseModel,Field


class CreateUser(BaseModel):
    username:str=Field(min_length=3,max_length=30)
    password:str=Field(min_length=6)

class LoginUser(BaseModel):
    username:str
    password:str