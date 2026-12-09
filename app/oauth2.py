from datetime import datetime, timedelta
from jose import JWTError, jwt
from app import schema,database,models
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .config import settings

#token url is same as the login route defined in the auth.py file which is /auth and this is used to get the token from the request header and also to validate the token and also to get the user details from the token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth")  #this is used to get the token from the request header and also to validate the token and also to get the user details from the token
#rather than having all the values in here like this , it is best to migrate our code like this using env varriables  
SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

#this function is used to verify the token and also to get the user details from the token and also to validate the token and also to get the user details from the token
def verify_access_token(token: str, credentials_exception):
    try:
        #these steps first decode the token using the secret key and the algorithm used to encode the token and then it gets the user id from the payload of the token and then it checks if the user id is None or not and if it is None then it raises an exception and if it is not None then it creates a TokenData object with the user id and returns it
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id: str = payload.get("user_id")
        if id is None:
            raise credentials_exception
        token_data = schema.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    return token_data # here basically we are returning the id , in future the token data may have multiple values as mentioned in the pic 

#this function automatically gets the token from the request header , it is necessary to use the Depends function to get the token from the request header and also to validate the token and also to get the user details from the token
#we can also remove the function and directly use the verify_access_token function in the Depends function but it is better to use the get_current_user function to get the user details from the token and also to validate the token and also to get the user details from the token
def get_current_user(token: str = Depends(oauth2_scheme),db: Session = Depends(database.get_db)):  
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    #lets remove the below line 
    #return verify_access_token(token, credentials_exception)

    token= verify_access_token(token, credentials_exception)
    user = db.query(models.User).filter(models.User.id == token.id).first()
    return user