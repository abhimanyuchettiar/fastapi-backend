from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from utils import verify_password
from oauth2 import create_access_token
import models

router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(form: OAuth2PasswordRequestForm = Depends(),
          db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == form.username).first()
    if not db_user or not verify_password(form.password, db_user.password):
        raise HTTPException(status.HTTP_403_FORBIDDEN,
                            detail='Invalid credentials')
    token = create_access_token({'user_id': db_user.id})
    return {'access_token': token, 'token_type': 'bearer'}