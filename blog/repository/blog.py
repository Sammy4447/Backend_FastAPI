from sqlalchemy.orm import Session
from blog import models , schema
from fastapi import HTTPException , status , Depends
from blog.oauth2 import get_current_user
from fastapi.security import oauth2



def get_all(db:Session):
    blogs=db.query(models.Blog).all()
    return blogs


def create(request:schema.Blog,db: Session):
  new_blog= models.Blog(title=request.title, body=request.body)
  db.add(new_blog)
  db.commit()
  db.refresh(new_blog)
  return new_blog


def destroy (id:int,db: Session):
 blog= db.query(models.Blog).filter(models.Blog.id==id)      
 if not blog.first():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f'blog with id {id} doesnt exist'
    )
 blog.delete(synchronize_session=False)
 db.commit()
 return 'done'

 

def update(id: int, request: schema.Blog, db: Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Blog with id {id} does not exist'
        )

    blog.title = request.title
    blog.body = request.body

    db.commit()
    db.refresh(blog)

    return blog

def get_id(id:int,db: Session):
  blog = db.query(models.Blog).filter(models.Blog.id==id).first()

  if not blog:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , 
                         detail=f'blog with {id} not found'
                         )
     
  return blog


