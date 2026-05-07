
from fastapi import FastAPI
from db import engine, Base
from api.books import router as books_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(books_router)