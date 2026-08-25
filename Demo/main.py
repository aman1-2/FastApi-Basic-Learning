from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI() # Create an instance of FASTAPI

# The app instance is the main component of our FASTAPI application. It is used to configure the application.

# '/ping' is the path of the endpoint.
# The @app.get() decorator is used to define an endpoint.
@app.get("/ping")
async def root() :
    return {"message": "Hello World"}

@app.get("/")
async def root() :
    return {"message": "Welcome"}

@app.get("/blogs/comments")
async def read_blogs_comments() :
    return {"comments": "No comments yet"}

# Path-Params
@app.get("/blog/{blog_id}")
async def read_blog(blog_id: int) :
    return {"blog_id": blog_id}

'''Will not work since we blogs so it will try to match the first regex 
matching route and serve that and hence can get wrong output.
# Path-Params
@app.get("/blogs/comments")
async def read_blogs_comments() :
    return {"comments": "No comments yet"}
'''

# Query-Params
@app.get("blogs/{blog_id}")
async def read_blog(blog_id: int, key:str = None, name:str = '') :
    print(key, name)
    return {"blog_id": blog_id}
# Url will look like - localhost:8000/blogs/ket=aman\name=singh

# Request body for that we need to use pydantic for the validation of request bodies through base class
class custom(BaseModel):
    name: str
    age: int

@app.get("blogs/{blog_id}")
async def read_blog(blog_id: int, request_body: custom, key: str = '') :
    print(request_body)
    print(request_body.name)
    print(request_body.age)
    print(key)
    return {"blog_id": blog_id}