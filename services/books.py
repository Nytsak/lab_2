from sqlalchemy.orm import Session
from repository.books import get_books, create_book

def list_books(db: Session, skip: int, limit: int):
    return get_books(db, skip, limit)

def add_book(db: Session, book):
    return create_book(db, book.dict())