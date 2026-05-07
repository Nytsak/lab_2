from sqlalchemy import Column, String, Integer
from db import Base
import uuid

class Book(Base):
    __tablename__ = "books"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String)
    author = Column(String)
    description = Column(String)
    status = Column(String)
    year = Column(Integer)