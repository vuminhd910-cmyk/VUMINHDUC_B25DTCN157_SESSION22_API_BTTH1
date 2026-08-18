from database import Base 
from sqlalchemy import Integer , String, Float, Column 

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True, index=True)
    username = Column(String(100), nullable=False, unique=True)
    hash_password = Column(String(255), nullable=False) 
    