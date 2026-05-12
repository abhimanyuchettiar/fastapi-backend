from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from utils import hash_password
import models
from pydantic import BaseModel

router = APIRouter(prefix='/users', tags=['Users'])

class UserCreate(BaseModel):
    email: str
    password: str

@router.post('/', status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status.HTTP_400_BAD_REQUEST,
                            detail='Email already registered')
    user.password = hash_password(user.password)
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {'id': new_user.id, 'email': new_user.email}