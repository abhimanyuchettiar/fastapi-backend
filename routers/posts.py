from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from oauth2 import get_current_user
import models
from pydantic import BaseModel

router = APIRouter(prefix='/posts', tags=['Posts'])

class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True

@router.get('/')
def get_posts(db: Session = Depends(get_db)):
    return db.query(models.Post).all()

@router.post('/', status_code=201)
def create_post(post: PostCreate, db: Session = Depends(get_db),
                current_user: dict = Depends(get_current_user)):
    new_post = models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get('/{post_id}')
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                            detail=f'Post {post_id} not found')
    return post

@router.put('/{post_id}')
def update_post(post_id: int, post: PostCreate, db: Session = Depends(get_db),
                current_user: dict = Depends(get_current_user)):
    query = db.query(models.Post).filter(models.Post.id == post_id)
    if not query.first():
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail='Post not found')
    query.update(post.dict())
    db.commit()
    return query.first()

@router.delete('/{post_id}', status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db),
                current_user: dict = Depends(get_current_user)):
    query = db.query(models.Post).filter(models.Post.id == post_id)
    if not query.first():
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail='Post not found')
    query.delete(synchronize_session=False)
    db.commit()