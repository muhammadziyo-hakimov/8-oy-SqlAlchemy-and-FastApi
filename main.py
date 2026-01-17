from fastapi import FastAPI, Path, Query, Body
from pydantic import BaseModel, Field
from typing import Annotated

from database import Base, engine
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/students/{student_id}")
def get_student(
    student_id: Annotated[int, Path(gt=0, description="Student ID must be positive")],
    course: Annotated[str, Query(min_length=3)],
    year: Annotated[int, Query(ge=2000, le=2100)]
):
    return {                                                                                                                                                                                        
        "student_id": student_id,
        "course": course,
        "year": year
    }




class Order(BaseModel):
    product_name: Annotated[str, Field(min_length=2)]
    quantity: Annotated[int, Field(gt=0)]
    price: Annotated[float, Field(gt=0)]


@app.post("/orders/{order_id}")
def create_order(
    order_id: Annotated[int, Path(gt=0)],
    order: Order
):
    return {
        "order_id": order_id,
        "total_sum": order.quantity * order.price
    }



class Book(BaseModel):
    title: Annotated[str, Field(min_length=2)]
    author: Annotated[str, Field(min_length=3)]
    price: Annotated[float, Field(gt=0)]





@app.post("/books/")
def create_book(
    book: Annotated[Book, Body()],
    discount: Annotated[int, Query(ge=0, le=100)] = 0
):
    final_price = book.price * (1 - discount / 100)

    return {
        "title": book.title,
        "author": book.author,
        "original_price": book.price,
        "discount": discount,
        "final_price": final_price
    }





class LibraryBook(BaseModel):
    title: Annotated[str, Field(min_length=2)]
    pages: Annotated[int, Field(gt=0)]
    author: Annotated[str, Field(min_length=3)]


@app.post("/library/{book_id}")
def add_library_book(
    book_id: Annotated[int, Path(gt=0)],
    lang: Annotated[str, Query(min_length=2)],
    year: Annotated[int, Query(ge=1900, le=2100)],
    book: Annotated[LibraryBook, Body()]
):
    return {
        "book_id": book_id,
        "lang": lang,
        "year": year,
        "book": book
    }
