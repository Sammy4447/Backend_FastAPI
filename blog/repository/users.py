from fastapi import APIRouter , HTTPException,status,Depends
from blog import database,schema,models
from sqlalchemy.orm import Session
from blog.database import get_db
from blog.hashing import Hash


def add_user(request:schema.User, db:Session):
    new_user = models.User(name=request.name,email=request.email,password=Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def show_user(id:int,db: Session):
 user= db.query(models.User).filter(models.User.id==id).first()
 if not user:
  raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'user with id  {id} is not availabele')
 return user