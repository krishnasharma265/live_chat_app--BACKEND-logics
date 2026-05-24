from sqlalchemy.orm import Mapped
from sqlalchemy import Column,Integer,String
from app.database.database import Base

class User(Base):
    __tablename__="users"
    __allow_unmapped__=True

    id =Column(Integer,primary_key=True,index=True)
    username=Column(String,unique=True,index=True)
    password=Column(String)