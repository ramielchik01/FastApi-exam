from pydantic import BaseModel
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Boolean


class Base(DeclarativeBase):
    pass
class UserDB(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key= True, index = True)
    username = Column(String, unique= True)
    email = Column(String, unique= True)
    full_name = Column(String)
    hashed_password = Column(String)
    disabled = Column(Boolean, default= False)
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str
    
class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str | None = None
    password: str