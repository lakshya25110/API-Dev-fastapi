from passlib.context import CryptContext

#this code tells which  hashing method to use  
pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def hash(password: str):
    return pwd_context.hash(password)

#this function is used to verify the password provided by the user during login with the hashed password stored in the database
def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)