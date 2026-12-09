
from ..import models,schema,oauth2
from fastapi import Body, FastAPI,Response,status,HTTPException,Depends,APIRouter
from ..database import engine,get_db
from sqlalchemy.orm import Session
from typing import List
from typing import Optional
from sqlalchemy import func

router = APIRouter(tags=["Posts"])  #this is used to group the routes in the documentation and also to avoid repeating the prefix in every route
#u can use the below query if u know that default prefix is posts
# router = APIRouter(prefix="/posts")  #this is used to group the routes in the documentation and also to avoid repeating the prefix in every route
#with database connection we can get the posts from the database and return them as a list of dictionaries
# @router.get("/posts")
# def get_posts():
#     post=cursor.execute("SELECT * FROM posts")
#     my_posts=cursor.fetchall()
#     print(my_posts)
#     return my_posts


# @router.get("/posts/latest")
# def get_latest_post():
#     post=my_posts[len(my_posts)-1]
#     return  post  

#  
# @app.get("/posts/{id}")
# def get_post(id):
#     #this conversion of id to int is important because the path parameter is always a string and we need to convert it to int to compare it with the id in the list of posts
#     post=find_post(int(id))
#     return {"post_detail": post}
# to avoid this follow the one below
# below code will help u to throw an error if the id is not an integer and will not even call the function if the id is not an integer if user gives string it throws error
# @router.get("/posts/{id}")
# def get_post(id:int,response:Response):
#     #this conversion of id to int is important because the path parameter is always a string and we need to convert it to int to compare it with the id in the list of posts
#     post=find_post(id)
#     # this is to show the status in postman as 404 if the post is not found
#     # if not post:
#     #     response.status_code=status.HTTP_404_NOT_FOUND
#     # return {"post_detail": post}
#     #or 
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")

# @router.get("/posts_with_db/{id}")
# def get_post_with_db(id:int):
#     cursor.execute("SELECT * FROM posts WHERE id = %s", (id,))  
#     post = cursor.fetchone()
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     return  post



@router.get("/posts_with_orm/{id}",response_model=schema.PostOut)
def get_post_with_orm(id:int, db: Session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):
    #first() is used here so it stops searching when first value is found and returns it, if not found it returns None
    post = db.query(models.Post).filter(models.Post.id == id).first()
    #post with votes also displayed so we use the same joins in getting all  posts with votes
    post=db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    return  post
#@app.post("/create_post")
#def create_post(payLoad:dict=Body(...)):
 #   print(payLoad)
  #  return {"newpost": f"Title:{payLoad['title']} Content:{payLoad['content']}"}

#this db: thing provides a session to the database and we can use it to query the database and return the posts, also testing becomes easier
#this below code is used to test the database connection and return the posts from the database using sqlalchemy orm so not required in the final code but it is useful for testing the database connection and also to test the sqlalchemy orm
#tthe below code isnt working when i want a list of user details hence commented
#noite : response_model should be in the decorator, not as a function parameter.
# @router.get("/sqlalchemy") 
# def test_posts(db: Session = Depends(get_db),response_model=list[schema.Post],current_user:int = Depends(oauth2.get_current_user)):
#     post=db.query(models.Post).all()
#     #if u want just posts by that owner id use this but not recommended 
#     #post=db.query(models.Post).filter(models.Post.owner_id==current_user.id).all()
#     return {"message": post}

# @router.get("/sqlalchemy", response_model=list[schema.Post])
@router.get("/sqlalchemy")
def test_posts(db: Session = Depends(get_db),current_user = Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):

    #posts = db.query(models.Post).filter(models.Post.title.contains(search)).all()
    
    #to apply limit and skip use this 
    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    #just use ?limit=2/3/ to get limited value
    #print(limit)
    # by default join in left join and if u want to use right join use isouter=True in the join function and isouter for telling left outer join 
    results=db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    #results are (Post ORM object, votes) rows which FastAPI can't serialize directly (this caused the 500), so convert them to plain dict
    #there was coversion to pydantic model to convert the sqlalchemy model to pydantic model so that we can return the data in the response and it will be converted to json format automatically by fastapi
    return [schema.PostOut(Post=schema.Post.model_validate(post, from_attributes=True), votes=votes) for post, votes in results]



# this is one way of posting       
@router.post("/posts")  
def  create_post(Post: schema.PostCreate):                  
    print(Post)
    print(Post.title)
    print(Post.dict())
    #convert pydantic model to dictionary using .dict() method
    return Post     

#now newly we have added a dictionary to store the posts in memory not in database , we append to it the one we we done in the class
# @router.post("/posts/createpostwithappend")
# def create_post(Post: schema.PostCreate):
#     my_posts.append(Post.dict())
#     return  my_posts

#here we are creating a post with an id and appending it to the list of posts
#by explicitly giving the status code of 201 created to the response
# @app.post("/posts/createpostwithappendandid",status_code=status.HTTP_201_CREATED)
# def create_posts(Post: post):
#     post_dict=Post.dict()
#     post_dict['id']=randint(0,1000000)
#     my_posts.append(post_dict)  
#     return {"newpost": my_posts}

# @router.post("/posts/createpostwithappendandid",status_code=status.HTTP_201_CREATED)
# def create_posts(Post: schema.PostCreate):
#     cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,(Post.title, Post.content, Post.published))
#     new_post = cursor.fetchone()
#     conn.commit()
#     return new_post

#this method uses post.title, post.content everytime so to avoid follow below method
# @app.post("/posts_with_orm",status_code=status.HTTP_201_CREATED)
# def create_post_orm(Post: post, db: Session = Depends(get_db)):
#     new_post = models.Post(title=Post.title, content=Post.content, published=Post.published)
#     db.add(new_post)
#     db.commit()
#     #to get the id of the newly created post we need to refresh the new_post object after committing it to the database
#     db.refresh(new_post)
#     return {"newpost": new_post}

#response model is used to convert the sqlalchemy model to pydantic model so that we can return the data in the response and it will be converted to json format automatically by fastapi
@router.post("/posts_with_orm",status_code=status.HTTP_201_CREATED,response_model=schema.Post)  
#the below user_id is used to login through token so that only specific user logs in and not a random user 
#the id returned from the function is now stored in user_id after successful verification 
def create_post_orm(Post: schema.PostCreate, db: Session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):#this is used to get the current user from the token and also to validate the token and also to get the user details from the token
    print(current_user.email) # to get details of the user like password or email thats y we need that get_current_user function in oauth2 file 
    #this is used to print the user id of the current user who is logged in and also to validate the token and also to get the user details from the token
    #by the above line u can get the mail id of user in terminal that is the ultimate purpose of this function to get the user details from the token and also to validate the token and also to get the user details from the token
    #now adding our new column owner_id our postman results in error as it says field value cant be null, so to avoid that we are grabbing the current id of user who has logged in by jsut giving the below command current_user.id
    new_post = models.Post(owner_id=current_user.id,**Post.dict())  # Unpacking the dictionary directly into the model so only **
    db.add(new_post)
    db.commit()
    #to get the id of the newly created post we need to refresh the new_post object after committing it to the database
    db.refresh(new_post)
    return new_post


# @router.delete("/posts/{id}")
# def delete_post(id:int):
#     index=find_post_index(id)
#     if index==None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     my_posts.pop(index)
#     return {"message": f"post with id {id} deleted successfully"}   

# @router.delete("/posts_with_db/{id}")
# def delete_post_with_db(id:int):
#     cursor.execute("DELETE FROM posts WHERE id = %s RETURNING *", (id,))
#     deleted_post = cursor.fetchone()
#     conn.commit() 
#     if not deleted_post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

# #not if u are passing 204 error to the response then u should not return any content in the response body because 204 means no content and if u return any content in the response body then it will throw an error
# #follow this in those cases
# @router.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)   
# def delete_post(id:int):
#     index=find_post_index(id)
#     if index==None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     my_posts.pop(index)
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

#delete with orm
@router.delete("/posts_with_orm/{id}",status_code=status.HTTP_204_NO_CONTENT)   
def delete_post(id:int,db: Session = Depends(get_db),current_user:int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post=post_query.first()
    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    
# to make sure that other's post is not deleted by some other use
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized")
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# @router.put("/posts/{id}")
# def update_post(id:int,Post: schema.PostCreate):
#     index=find_post_index(id)
#     if index==None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     my_posts[index]=Post.dict()
#     my_posts[index]['id']=id

#     return  my_posts[index]  

# @router.put("/posts_with_db/{id}")
# def update_post_with_db(id:int,Post: schema.PostCreate):
#     cursor.execute("UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *", (Post.title, Post.content, Post.published, id))
#     updated_post = cursor.fetchone()
#     conn.commit()
#     if not updated_post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
#     return  updated_post

@router.put("/posts_with_orm/{id}")
def update_post_with_orm(id:int,Post: schema.PostCreate,db: Session = Depends(get_db),response_model=schema.Post,current_user:int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post=post_query.first()
    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    # to make sure that other's post is not deleted by some other use
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to update other's post")
    post_query.update(Post.dict(), synchronize_session=False)
    db.commit()
    return post_query.first() 

