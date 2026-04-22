from fastapi import FastAPI, HTTPException
from typing import List
from models import Author, Book, LibraryManager, Member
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

class BookUpdate(BaseModel):
    title: str = None
    year: int = None
    author: AuthorCreate = None

class BookResponse(BaseModel):
    id: int
    title: str
    year: int
    author: Author
    is_borrowed: bool

class MemberCreate(BaseModel):
    id: int
    name: str

class BorrowBookRequest(BaseModel):
    member_id: int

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

@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate):
    book = library_manager.get_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    if book_update.title is not None:
        book.title = book_update.title
    if book_update.year is not None:
        book.year = book_update.year
    if book_update.author is not None:
        book.author = Author(id=book_update.author.id, name=book_update.author.name)

    return book


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    library_manager.delete_book(book_id)
    return {"message": "Book deleted"}

@app.get("/books/", response_model=List[BookResponse])
def list_books():
    return library_manager.books

@app.post("/books/{book_id}/borrow", response_model=BookResponse)
def borrow_book(book_id: int, borrow_request: BorrowBookRequest):
    member = Member(id=borrow_request.member_id, name="temp") # In real app, fetch member from DB
    try:
        book = library_manager.borrow_book(book_id, member)
        return book
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
