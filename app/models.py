from .database import Base
from sqlalchemy import TIMESTAMP, Column, Integer, String, Boolean, Column ,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import null

#one drawback with sqlalchemy is that it doesn't update the table when it is modifies in code , so we need alembic software to do it 
class Post(Base):
    __tablename__="posts"
    id=Column(Integer,primary_key=True,nullable=False)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    #server_default is used to set the default value of the column in the database and it is used when we create a new post and we don't provide a value for the published column
    published=Column(Boolean,server_default='True',nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default='now()') 
    owner_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    owner=relationship("User")
    #the above line helps to create a rel with the other class and when this called in ur schema it links and gives a output like this
#     {
#     "title": "TITLE1\n",
#     "content": "CONTENT 1\n",
#     "published": true,
#     "id": 1,
#     "created_at": "2026-10-22T14:33:48.369255+05:30",
#     "owner_id": 1,
#     "owner": {
#         "email": "siva45@gmail.com",
#         "id": 1,
#         "created_at": "2026-10-13T14:29:36.163172+05:30"
#     }
# }
    
    
class User(Base):

    __tablename__="users"
    id=Column(Integer,primary_key=True,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default='now()')
    phone_number=Column(String,nullable=True)

class Vote(Base):
    __tablename__="votes"
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    post_id=Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)
    
        

