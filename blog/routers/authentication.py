
from blog import schema , database , models , hashing , token
#from blog.token import create_access_token
from sqlalchemy.orm import Session
from fastapi import APIRouter , Depends , HTTPException , status
from blog.hashing import pwd_cxt
 
from fastapi.security import OAuth2PasswordRequestForm


 
router=APIRouter(
    tags=['authentication']
)

@router.post('/login')
def login(request: OAuth2PasswordRequestForm = Depends(), db:Session= Depends(database.get_db)):
    user= db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail='Invalid Credentials'
                        )
     
    if not pwd_cxt.verify(request.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect password")

    access_token =token.create_access_token(data={"sub": user.email})

    return {"access_token": access_token, "token_type": "bearer"}