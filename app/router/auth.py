from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from .. import database,schema,models,utils,oauth2

router = APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("")
@router.post("/")
# #instead of using the schema.UserLogin class we can use the OAuth2PasswordRequestForm class which is provided by fastapi to handle the login functionality and it will automatically validate the email and password fields and also provide the data in the form of a dictionary so that we can access it easily
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db),response_model=schema.Token):
    #this user_credentials is a dictionary which contains the email and password provided by the user during login and we can access it using the keys "username" and "password" and we can use it to verify the user credentials and also to create the access token for the user
    #the username could be a mail also thats not a prob
    #to access this in postman body select form-data and provide the key as "username" and "password" and provide the values as the email and password of the user respectively
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid credentials"
        )

    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid credentials"
        )
    #this create_access_token function is created in oauth2.py file
    access_token = oauth2.create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}
    
# below is previous I typed which had some errors just refer commented area not exact code 
# from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
# from sqlalchemy.orm import Session
# from fastapi.security.oauth2 import OAuth2PasswordRequestForm
# from .. import database,schema,models,utils,oauth2

# router = APIRouter(prefix="/auth",tags=["Authentication"])  #this is used to group the routes in the documentation and also to avoid repeating the prefix in every route

# @router.post("/")
# #instead of using the schema.UserLogin class we can use the OAuth2PasswordRequestForm class which is provided by fastapi to handle the login functionality and it will automatically validate the email and password fields and also provide the data in the form of a dictionary so that we can access it easily
# def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
#     #this user_credentials is a dictionary which contains the email and password provided by the user during login and we can access it using the keys "username" and "password" and we can use it to verify the user credentials and also to create the access token for the user
#     #the username could be a mail also thats not a prob
#     #to access this in postman body select form-data and provide the key as "username" and "password" and provide the values as the email and password of the user respectively
#     user=db.query(models.User).filter(models.User.email == user_credentials.username).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid credentials")
#     #this command helps to verify the password by comparing the hashed password stored in the database with the password provided by the user during login
#     utils.verify(user_credentials.password, user.password)
#     if not utils.verify(user_credentials.password, user.password):
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid credentials")

#     access_token = oauth2.create_access_token(data={"user_id": user.id})
#     return {"access_token": access_token, "token_type": "bearer"}