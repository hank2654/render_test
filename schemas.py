from pydantic import BaseModel, Field
from typing import Optional

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    author: str = Field(..., min_length=1, max_length=50)
    published_year: Optional[int] = Field(None, ge=0, le=2100)
    description: Optional[str] = None

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    author: Optional[str] = Field(None, min_length=1, max_length=50)
    published_year: Optional[int] = Field(None, ge=0, le=2100)
    description: Optional[str] = None

class Book(BookBase):
    id: int

    class Config:
        from_attributes = True  # Pydantic v2 support for ORM objects
        orm_mode = True          # Pydantic v1 fallback compatibility
