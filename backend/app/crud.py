from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from .models import Member, Book, Borrowing

def create_member(db: Session, data):
    m = Member(**data.dict())
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

def create_book(db: Session, data):
    b = Book(**data.dict())
    db.add(b)
    db.commit()
    db.refresh(b)
    return b

def borrow_book(db: Session, member_id: int, book_id: int):
    book = db.query(Book).get(book_id)
    if not book:
        raise HTTPException(404, "Book not found")

    active = db.query(Borrowing).filter(
        Borrowing.book_id == book_id,
        Borrowing.returned_at.is_(None)
    ).count()

    if active >= book.total_copies:
        raise HTTPException(400, "Book already borrowed")

    db.add(Borrowing(member_id=member_id, book_id=book_id))
    db.commit()

def return_book(db: Session, member_id: int, book_id: int):
    borrowing = db.query(Borrowing).filter(
        Borrowing.member_id == member_id,
        Borrowing.book_id == book_id,
        Borrowing.returned_at.is_(None)
    ).first()

    if not borrowing:
        raise HTTPException(404, "No active borrowing found")

    borrowing.returned_at = datetime.utcnow()
    db.commit()

def borrowed_books(db: Session, member_id: int):
    return db.query(Borrowing, Book).join(Book).filter(
        Borrowing.member_id == member_id,
        Borrowing.returned_at.is_(None)
    ).all()
