from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="Books CRUD API")

# --- Schemas ---

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="The title of the book")
    author: str = Field(..., min_length=1, max_length=50, description="The author of the book")
    published_year: Optional[int] = Field(None, ge=0, le=2100, description="The year the book was published")
    description: Optional[str] = Field(None, description="A brief description of the book")

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    author: Optional[str] = Field(None, min_length=1, max_length=50)
    published_year: Optional[int] = Field(None, ge=0, le=2100)
    description: Optional[str] = None

class Book(BookBase):
    id: int

# --- In-Memory Database ---

db_books: dict[int, Book] = {}
next_id = 1

# --- Endpoints ---

@app.get("/")
def read_root():
    return {"message": "Hello, welcome to Books CRUD API!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

# Create
@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate):
    global next_id
    book = Book(id=next_id, **book_in.model_dump())
    db_books[next_id] = book
    next_id += 1
    return book

# Read All
@app.get("/books", response_model=list[Book])
def read_all_books():
    return list(db_books.values())

# Read One
@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    if book_id not in db_books:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db_books[book_id]

# Update
@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_in: BookUpdate):
    if book_id not in db_books:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
    stored_book = db_books[book_id]
    update_data = book_in.model_dump(exclude_unset=True)
    updated_book = stored_book.model_copy(update=update_data)
    db_books[book_id] = updated_book
    return updated_book

# Delete
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    if book_id not in db_books:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    del db_books[book_id]
    return None
