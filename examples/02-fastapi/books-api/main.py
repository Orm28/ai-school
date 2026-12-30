from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
books = {}

class Book(BaseModel):
    title: str = Field(min_length=1)

@app.post("/books/{book_id}", status_code=201)
def create(book_id: int, book: Book):
    if book_id in books:
        raise HTTPException(409, "Already exists")
    books[book_id] = book.model_dump()
    return books[book_id]

@app.get("/books/{book_id}")
def read(book_id: int):
    if book_id not in books:
        raise HTTPException(404, "Not found")
    return books[book_id]
