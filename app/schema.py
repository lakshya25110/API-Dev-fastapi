from pydantic import BaseModel,EmailStr, Field, conint
from datetime import datetime
from typing import Optional
from pydantic.types import conint
from typing import Annotated

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
    
    #default value is true if not provided
    #rating: Optional[int] = None

#this is the class that we will use to create a new post and it will inherit from the PostBase class so that we dont have to expect the users to provide the id and created_at values when creating a new post , so it will run without eeror even if one doesn't provide the id and created_at values when creating a new post if not given it will take the default values of the id and created_at values which are set in the database
class PostCreate(PostBase):
    pass


#we created the response for our user functionality without displayying the password in the response so that we can keep the password safe and not expose it to the public
class UserOut(BaseModel):
    email: EmailStr
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id:int
    owner:UserOut

    #this class helps to convert the sqlalchemy model to pydantic model so that we can return the data in the response and it will be converted to json format automatically by fastapi
    class Config:
        orm_mode = True

class PostOut(BaseModel):
    Post: Post
    votes: int

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    id: int




class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

#this class is used to store the data of the user in the token so that we can access it later when we need to verify the user and also to get the user id from the token so that we can use it to get the user details from the database
class TokenData(BaseModel):
    id: Optional[int] = None

class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge=0, le=1)]#this means that the value of dir can be either 0 or 1 and it cannot be greater than 1


