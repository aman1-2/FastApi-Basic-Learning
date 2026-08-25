# import os # For environment variable
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session
'''from dotenv import load_dotenv

load_dotenv()
print(os.getenv("ENV")) #os.getenv is independent of dotenv the need of dotenv is so that we don't have to do environment setup manually
'''

from models import TodoModel
from database import Sessionlocal

app = FastAPI() # Create an instance of FASTAPI

TodoModel.metadata.create_all(bind=engine) # Create the table in the database

# todos = [] # Create an Empty list to store todos, in memory db

class TodoBase(BaseModel) :
    title: str
    description: Optional[str] = ''
    completed: bool = False

class TodoCreate(TodoBase) :
    pass

class TodoUpdate(TodoBase) :
    pass

class TodoResponse(TodoBase) :
    id: int

    class Config :
        orm_mode = True

def get_db():
    db = Sessionlocal
    try :
        yield db
    finally :
        db.close()

@app.get("/todos", response_model=List[TodoResponse])
def get_todos(db: Session = Depends(get_db)) :
    todos = db.query(TodoModel).all()
    return todos

@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)) :
    '''for todo in todos :
        if todo['id'] == todo_id :
            return todo

    return {"error": "Todo Not Found"}'''

    todo = db.query(TodoModel).filter(TodoModel.id == todo_id)
    print(todo)
    return todo.first()

@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoBase, db: Session = Depends(get_db)) :
    '''todos.append(todo.dict())
    return todos[-1] # -1 index will return the last entry'''

    db_todo = TodoModel(title=todo.title, description=todo.description, completed=todo.completed)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

@app.delete("/todos/{todo_id}", response_model=TodoResponse) 
def delete_todo(todo_id: int, db: Session = Depends(get_db)) :
    '''for todo in todos : 
        if todo['id'] == todo_id :
            todos.remove(todo_id)
            return {"message": "Successfully removed the message"}

    return {"error": "No Todo found with follwoing id"}'''

    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first
    db.delete(todo)
    db.commit()
    return todo

# Add we can test all these routes from the Postman.

'''
Running the commands on terminal 
env
exprot key=value

And then we can directly access this key value.
'''