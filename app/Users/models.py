from sqlalchemy import Column, Integer, String

from app.database import Base


class UsersModel(Base):
    __tablename__ =  "users"



    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    height = Column(Integer,nullable=False)
    weight = Column(Integer, nullable=False)
