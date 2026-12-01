from pydantic import BaseModel, Field

'''
Este modelo se usa para recibir datos en el API
'''
class UserCreate(BaseModel):
    name:str = Field(min_length=3, max_length=100)
    email:str = Field(min_length=6, max_length=150)
    surname:str = Field(min_length=2, max_length=100)
    address:str = Field(default=None, max_length=255)

class UserResponse(UserCreate):
    id: int