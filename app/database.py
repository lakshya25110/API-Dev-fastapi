from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

# SQLALCHEMY_DATABASE_URL=f"postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi"
#we are below code to avoid directly using username,password etc
SQLALCHEMY_DATABASE_URL = f"postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"
#engine is responsible for the connection to the database to sqlalchemy and it is created using the create_engine function from sqlalchemy
engine = create_engine(SQLALCHEMY_DATABASE_URL)
#to talk to the database we need to create a session and for that we use the sessionmaker function from sqlalchemy.orm
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
#dependency to get the database session for each request and close it after the request is done 
def get_db():
    db = SessionLocal()
    try:

        yield db
    finally:
        db.close()