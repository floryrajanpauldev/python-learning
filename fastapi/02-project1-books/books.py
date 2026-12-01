from fastapi import Body, FastAPI
app = FastAPI()

BOOKS = [
    {
        "title": "Introduction to Physics",
        "author": "John Smith",
        "category": "Science"
    },
    {
        "title": "World History",
        "author": "David Brown",
        "category": "History"
    },
    {
        "title": "Advanced Mathematics",
        "author": "Sarah Wilson",
        "category": "Maths"
    },
    {
        "title": "Chemistry Basics",
        "author": "Michael Johnson",
        "category": "Science"
    },
    {
        "title": "Ancient Civilizations",
        "author": "David Brown",
        "category": "History"
    }
]

#get
@app.get("/books")
async def get_books():
    return BOOKS

#path
@app.get("/books/{book_title}")
async def get_books(book_title:str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book

#query
@app.get("/books/")
async def get_books_by_query(category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

#query and path
@app.get("/books/author/{book_author}")
async def get_author_category_by_query(book_author:str, category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and \
                book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

#post
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return new_book

#put
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
            return updated_book
    return None

#delete
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            return BOOKS.pop(i)
    return None
