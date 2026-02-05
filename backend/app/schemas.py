from pydantic import BaseModel

class MemberCreate(BaseModel):
    name: str
    email: str | None = None
    phone: str | None = None

class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str | None = None
    total_copies: int = 1

class BorrowRequest(BaseModel):
    member_id: int
    book_id: int
