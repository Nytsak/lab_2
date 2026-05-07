from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    description: str
    status: str
    year: int

class BookResponse(BookCreate):
    id: str

    class Config:
        from_attributes = True