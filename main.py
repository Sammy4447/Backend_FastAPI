from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app= FastAPI()



# @app.get('/blog')

def index(limit=10, published : bool = True , sort:Optional[str] = None ):
    
    #only get 10 published blogs
    if published:
     return {'data': f'{limit} published blogs from the db' }

    else:
     return{'data': f'{limit} blogs fromm the db'}






@app.get('/blog/{id}')
 
def show (id):
     return {'data': id}
 
 
@app.get('/blog/{id}/comments')
def comments(id, limit=10):
     return limit
     return {'data': {'1','2'}}
 
 
 
 
class Blog(BaseModel):
     title: str
     body: str
     published: Optional[bool] = False
 
 
@app.post('/blog')
def create_blog(request: Blog):
 
 
     return{'data':f"blog is created with title {request.title}"}
 
