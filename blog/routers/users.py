from fastapi import APIRouter , HTTPException,status,Depends
from blog import database,schema,models
from sqlalchemy.orm import Session
from blog.database import get_db
from blog.hashing import Hash
from blog.repository import users

router=APIRouter(
    prefix='/user',
    tags=['Users'])


@router.post('/')
def create_user(request: schema.User, db: Session = Depends(get_db)):
    return users.add_user(request,db)

@router.get('/',response_model=schema.ShowUser)
def get_user(id:int,db: Session=Depends(get_db)):
 return users.show_user(id,db)