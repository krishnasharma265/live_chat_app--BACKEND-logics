from fastapi import APIRouter,Depends,Query,HTTPException
from sqlalchemy.orm import Session

from app.schemas.response import APIResponse


router=APIRouter()

@router.get("/")
def home():
    return "hello"