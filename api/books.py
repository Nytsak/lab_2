from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db import SessionLocal
from schemas.book import BookCreate, BookResponse
from services.books import list_books, add_book

router = APIRouter(prefix="/books", tags=["Books"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[BookResponse])
def get_books(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return list_books(db, skip, limit)

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return add_book(db, book)