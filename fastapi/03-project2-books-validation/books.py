from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: str

    def __init__(self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    id: Optional[int] = Field(description="ID is not needed on create", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=10, max_length=100)
    rating: int = Field(gt=-1, lt=6)
    published_date: str = Field(min_length=4)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A New Book",
                "author": "John Smith",
                "description": "A book about learning Python",
                "rating": 5,
                "published_date": "2020"
            }
        }
    }

BOOKS = [
    Book(1, "Atomic Habits", "James Clear", "A practical guide to building good habits and breaking bad ones.", 3, 2018),
    Book(2, "The Psychology of Money", "Morgan Housel", "Explores how people think about money, wealth, and financial decisions.", 5, 2019),
    Book(3, "Deep Work", "Cal Newport", "Explains how focused work can improve productivity and professional success.", 4, 2012),
    Book(4, "The Alchemist", "Paulo Coelho", "A young shepherd travels in search of his personal legend and dreams.", 5, 2013),
    Book(5, "Rich Dad Poor Dad", "Robert T. Kiyosaki", "Discusses financial education, investing, and different approaches to wealth.", 4, 2010),
    Book(6, "Chicken Soup for the Soul", "Jack Canfield", "Inspirational stories.", 4, 2010)
]

#get
@app.get("/books", status_code=status.HTTP_200_OK)
async def read_books():
    return BOOKS

#get book by id
@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):  #path parameter validation
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

#filter by rating
@app.get("/books/rating/", status_code=status.HTTP_200_OK)
async def read_books_by_rating(rating: int=Query(gt=0, lt=6)):  #query parameter validation
    books_to_return = []
    for book in BOOKS:
        if book.rating == rating:
            books_to_return.append(book)
    return books_to_return

#filter by published date
@app.get("/books/published/", status_code=status.HTTP_200_OK)
async def read_books_by_published(published_date: int=Query(gt=1999, lt=2031)):  #query parameter validation
    books_to_return = []
    for book in BOOKS:
        if book.published_date == published_date:
            books_to_return.append(book)
    return books_to_return

#post
@app.post("/create_books", status_code=status.HTTP_201_CREATED)
async def create_book(book_request:BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))
    return new_book

#adding id to the new book automatically
def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1

    #    if len(BOOKS) > 0:
    #        book.id = BOOKS[-1].id +1
    #    else:
    #        book.id = 1

    return book

#put
@app.put("/books/update_book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    book_changed = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            book_changed = True
            break
    if not book_changed:
        raise HTTPException(status_code=404, detail="Book not found")
    return True

#delete by id
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int=Path(gt=0)):
    deleted = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            deleted = True
            break
    if not deleted:
        raise HTTPException(status_code=404, detail="Book not found")
    return deleted