class Author:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class Book:
    def __init__(self, id: int, title: str, year: int, author: Author, is_borrowed: bool = False):
        self.id = id
        self.title = title
        self.year = year
        self.author = author
        self.is_borrowed = is_borrowed

class Member:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class LibraryManager:
    def __init__(self):
        self.books = []
        self.next_book_id = 1

    def add_book(self, title: str, year: int, author: Author):
        book = Book(self.next_book_id, title, year, author)
        self.books.append(book)
        self.next_book_id += 1
        return book

    def delete_book(self, book_id: int):
        self.books = [book for book in self.books if book.id != book_id]

    def get_book_by_id(self, book_id: int):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def search_books(self, query: str):
        results = []
        for book in self.books:
            if query.lower() in book.title.lower() or query.lower() in book.author.name.lower():
                results.append(book)
        return results

    def borrow_book(self, book_id: int, member: Member):
        book = self.get_book_by_id(book_id)
        if not book:
            raise ValueError("Book not found")
        if book.is_borrowed:
            raise ValueError("Book is already borrowed")
        book.is_borrowed = True
        return book
