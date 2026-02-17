from fastapi import Depends , HTTPException , status
from blog.token import SECRET_KEY,ALGORITHM
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt , JWTError

 
 
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

 
def get_current_user(data: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(data, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")

        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return email
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")