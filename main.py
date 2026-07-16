from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import DBBook
from schemas import Book, BookCreate, BookUpdate

# Automatically create the database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Books CRUD API with Database")

@app.get("/")
def read_root():
    return {"message": "Hello, welcome to Books CRUD API with DB!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

# Create
@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate, db: Session = Depends(get_db)):
    db_book = DBBook(**book_in.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

# Read All
@app.get("/books", response_model=list[Book])
def read_all_books(db: Session = Depends(get_db)):
    return db.query(DBBook).all()

# Read One
@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db_book

# Update
@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_in: BookUpdate, db: Session = Depends(get_db)):
    db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
    update_data = book_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)
    
    db.commit()
    db.refresh(db_book)
    return db_book

# Delete
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    db.delete(db_book)
    db.commit()
    return None
