from pydantic import BaseModel
 

class Blog(BaseModel):
    title:str
    body:str


class Config:
    orm_mode=True
    

class ShowBlog(BaseModel):
    id: int
    title: str
    body: str

    class Config:
        orm_mode = True 


    
    
class User(BaseModel):
 name:str
 email:str
 password:str
    
class ShowUser(BaseModel):
    name:str
    email:str
class Config:
 orm_mode=True
     
    
class Login(BaseModel):
    username:str
    password:str
    
class Token(BaseModel):
    access_token: str
    token_type: str

class User(BaseModel):
    username: str