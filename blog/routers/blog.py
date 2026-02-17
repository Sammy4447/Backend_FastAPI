from fastapi import APIRouter ,Depends , HTTPException , status
from typing import List
from blog import schema , models  , oauth2
from blog.database import get_db
from sqlalchemy.orm import Session
from blog.repository import blog
from blog.oauth2 import get_current_user
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm



router=APIRouter(
    prefix='/blog',
    tags=['Blogs'])


 
 

@router.get('/',response_model=list[schema.ShowBlog])
def all(db:Session=Depends(get_db), get_current_user: schema.User = Depends(oauth2.get_current_user)):
   return blog.get_all(db)


@router.post('/' , status_code=status.HTTP_201_CREATED )
def create(request:schema.Blog, db: Session = Depends(get_db)):
 return blog.create(request , db)
 

@router.get('/')
def all(db:Session=Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def destroy(id,db: Session=Depends(get_db)):
    return blog.destroy(id,db)
   


@router.get('/{id}', status_code=200)
def show(id ,db: Session = Depends(get_db)):
  return blog.get_id(id,db)


    
    
@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)
def update(id,request: schema.Blog, db: Session = Depends(get_db)):
   return blog.update(id,request,db)
