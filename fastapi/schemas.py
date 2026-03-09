from pydantic import BaseModel

class TodoBase(BaseModel): #BaseModel is used to define the base schema for the todo item from pydantic for validation and serialization
    title:str # this column is mandatory and it's type is string
    description:str | None=None # this column's type is String and it is optional
    # if title : str=None means default value is None
    completed:bool=False
     
class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id:int

    class Config: #this Config class is nested class in Base class
        orm_mode=True # to tell pydantic to work with ORM models and convert them to dicts and jsons
        #orm_mode is replaced by from_attributes in pydantic v2, so we can use from_attributes instead of orm_mode
        