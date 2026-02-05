from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Neighborhood Library Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/members")
def create_member(data: schemas.MemberCreate, db: Session = Depends(get_db)):
    return crud.create_member(db, data)

@app.post("/books")
def create_book(data: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, data)

@app.post("/borrow")
def borrow(data: schemas.BorrowRequest, db: Session = Depends(get_db)):
    crud.borrow_book(db, data.member_id, data.book_id)
    return {"message": "Book borrowed"}

@app.post("/return")
def return_book(data: schemas.BorrowRequest, db: Session = Depends(get_db)):
    crud.return_book(db, data.member_id, data.book_id)
    return {"message": "Book returned"}

@app.get("/members/{member_id}/borrowed-books")
def borrowed_books(member_id: int, db: Session = Depends(get_db)):
    rows = crud.borrowed_books(db, member_id)
    return [
        {
            "book_id": book.id,
            "title": book.title,
            "author": book.author,
            "borrowed_at": borrowing.borrowed_at
        }
        for borrowing, book in rows
    ]
