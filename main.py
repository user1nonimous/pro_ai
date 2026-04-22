from fastapi import FastAPI, HTTPException
from typing import List
from models import Author, Book, LibraryManager
from pydantic import BaseModel

app = FastAPI()

library_manager = LibraryManager()

# Data models for request/response bodies
class AuthorCreate(BaseModel):
    id: int
    name: str

class BookCreate(BaseModel):
    title: str
    year: int
    author: AuthorCreate

class BookResponse(BaseModel):
    id: int
    title: str
    year: int
    author: Author

# Routes
@app.post("/authors/", response_model=Author)
def create_author(author: AuthorCreate):
    return Author(id=author.id, name=author.name)

@app.post("/books/", response_model=BookResponse)
def create_book(book: BookCreate):
    author = Author(id=book.author.id, name=book.author.name)
    new_book = library_manager.add_book(book.title, book.year, author)
    return new_book

@app.get("/books/{book_id}", response_model=BookResponse)
def read_book(book_id: int):
    book = library_manager.get_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    library_manager.delete_book(book_id)
    return {"message": "Book deleted"}

@app.get("/books/", response_model=List[BookResponse])
def search_books(query: str = ""):
    books = library_manager.search_books(query)
    return books
