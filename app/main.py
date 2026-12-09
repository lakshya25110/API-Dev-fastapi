from fastapi import Body, FastAPI,Response,status,HTTPException,Depends
from pydantic import BaseModel,EmailStr
from typing import Optional
from random import randint
import psycopg2
from  psycopg2.extras import RealDictCursor 
import time
from .import models,schema,utils
from .database import engine,get_db
from sqlalchemy.orm import Session
from .router import post,user,auth,vote
from fastapi.middleware.cors import CORSMiddleware


#I deleted the post table in pgadmin and created it again using the models.py file and the command below , THIS automatically created the table in the database using the models.py file and the engine created in the database.py file
#this will no longer be required when we start using alembic , u can comment out 
models.Base.metadata.create_all(bind=engine)
app = FastAPI()
#only for two , follow next one for all
#origins = ["https://www.google.com","https://www.youtube.com"]
origins = ["*"] #this allows all origins to access the api , this is not recommended for production use but for development use it is fine
# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}, {"title": "favorite foods", "content": "I like pizza", "id": 2}]

# this class inherits from BaseModel and is used to validate the data that is sent to the API and also to convert the data to a dictionary so that it can be stored in the database , it defines ur schema for the post and also provides default values for the published column and rating column

#below code is no longer required as we no longer using database to work instead we are working with sqlalchemy(querying sql in code is no longer done here)
#u can use below code if u using sql code 
#also change those names with settings.database_hostname so and so for each 
# while True:
     
#      try:
#          conn = psycopg2.connect(host='localhost', database='fastapi', user='postgres', password='postgres', cursor_factory=RealDictCursor)
#          cursor = conn.cursor()
#          print("Database connection was successful")
#          break
#      except Exception as error:
#          print("Connecting to database failed")
#          print("Error:", error)
#          time.sleep(2)

def find_post(id):
    for p in my_posts:
        if p['id']==id:
            return p            

#function to delete a post by id and return the index of the post in the list
#by using enumerate we can get the index of the post in the list and return it
def find_post_index(id):
    for i,p in enumerate(my_posts):
        if p['id']==id:
            return i 
    return None

#this helps to include the routes defined in the post.py and user.py files in the main.py file so that we can access them from the main.py file
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
async def root():
    return {"message": "hello world"} 

