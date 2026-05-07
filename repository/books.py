from sqlalchemy.orm import Session
from models.book import Book

def get_books(db: Session, skip: int, limit: int):
    return db.query(Book).offset(skip).limit(limit).all()

def create_book(db: Session, data: dict):
    book = Book(**data)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book