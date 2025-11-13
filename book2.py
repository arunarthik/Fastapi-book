from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    #id: int
    id:Optional[int] = Field(description='Id is not needed while Creation',default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=5, max_length=100)
    rating: int = Field(gt=0, lt=6)

    model_config={ 
        "json_schema_extra": {
            "example": {
                "title": "computer science 6",
                "author": "author six",
                "description": "excellent book",
                "rating": 5
                 
                }
            }   
        }
    
BOOKS = [
    Book(1, 'computer science 1', 'author one', 'A very nice book', 4),
    Book(2, 'computer science 2', 'author two', 'good book', 4),
    Book(3, 'computer science 3', 'author three', 'nice book', 3),
    Book(4, 'computer science 4', 'author four', 'super book', 5),
    Book(5, 'computer science 5', 'author five', 'very super', 5)
]

@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/{book_id}")
async def read_book_by_id(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book
    return {"message": "Book not found"}

@app.get("/books/")
async def read_book_by_rating(rating: int):
    books_with_rating = [book for book in BOOKS if book.rating == rating]
    return books_with_rating
@app.put("/books/update_book/")
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i]=book

@app.post("/create_book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))
    return {"message": "Book added successfully", "book": new_book.__dict__}

def find_book_id(book: Book):
    book.id=1 if len(BOOKS)==0 else BOOKS[-1].id+1
    #if len(BOOKS) > 0:
     #   book.id = BOOKS[-1].id + 1
    #else:
     #   book.id = 1
    return book
@app.delete("/delete_book/{book_id}")
async def delete_book(book_id: int):
    for index, book in enumerate(BOOKS):
        if book.id == book_id:
            del BOOKS[index]
            return {"message": "Book deleted successfully"}
    return {"message": "Book not found"}

