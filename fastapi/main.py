from fastapi import FastAPI,Depends,HTTPException
from schemas import Todo as TodoSchema,TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal,engine,Base
from models import Todo

Base.metadata.create_all(bind=engine) # to create tables in database from the models
app=FastAPI()

#Dependency to get the database session
def get_db():
    db=SessionLocal() # to create a new database session
    try:
        yield db # to return the database session to the caller
    finally:
        db.close() # to close the database session after use
        
@app.post("/todos",response_model=TodoSchema) # to create a new todo item
def create(todo: TodoCreate,db:Session=Depends(get_db)):
    db_todo=Todo(**todo.dict()) # to create a new todo item from the request body
    db.add(db_todo) # to add the new todo item to the database session
    db.commit() # to commit the changes to the database
    db.refresh(db_todo) # to refresh the new todo item from the database and parameter db_todo to get the id of the new todo item and it is important to mention
    return db_todo # to return the new todo item to the client

@app.get("/todos",response_model=list[TodoSchema]) # to get all todo items
def read_all(db:Session=Depends(get_db)):
    return db.query(Todo).all() # to query all todo items from the database

#to get single todo item by id
@app.get("/todos/{todo_id}",response_model=TodoSchema)
def read_todo(todo_id:int,db:Session=Depends(get_db)):
    todo_list = db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo_list:
        raise HTTPException(status_code=404,detail="Todo id not found")
    return todo_list

# #to get single column 
# @app.get("/todos/titles")
# def get_titles(db: Session = Depends(get_db)):
#     titles = db.query(Todo.title).all()
#     return [t[0] for t in titles]

#update todo item by id
@app.put("/todos/{todo_id}",response_model=TodoSchema)
def update_todo(todo_id:int,updated:TodoCreate,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="Todo id not found")
    for key,value in updated.dict().items():
        setattr(todo,key,value)
    db.commit()
    db.refresh(todo)
    return todo

#delete todo item by id
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="Todo id not found")
    db.delete(todo)
    db.commit()
    return {
        "message":"Todo deleted successfully"
    }
    