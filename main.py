"""
Limkokwing Library API
PROG315 - Object-Oriented Programming 2
Author: Martin Manyie Gborie
"""
import asyncio
from datetime import date, timedelta
from typing import Optional, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Limkokwing Library API")

# ---- In-memory "database" (simple Python lists for this demo) ----
books: List[dict] = [
    {"id": 1, "title": "Python Basics", "author": "Martin Gborie",
     "category": "Programming", "available_copies": 3},
    {"id": 2, "title": "Data Structures", "author": "Mary Jones",
     "category": "Programming", "available_copies": 2},
    {"id": 3, "title": "African History", "author": "Samuel Kamara",
     "category": "History", "available_copies": 1},
    {"id": 4, "title": "Clean Code", "author": "Robert Martin",
     "category": "Programming", "available_copies": 0},
]

loans: List[dict] = []  # Each loan: user_id, book_id, due_date, returned


# ---- Pydantic models: validate the JSON the client sends ----
class BorrowRequest(BaseModel):
    user_id: str
    book_id: int


class ReturnRequest(BaseModel):
    user_id: str
    book_id: int


# ---- Endpoint 1: Search books ----
@app.get("/books")
async def search_books(
    title: Optional[str] = None,
    author: Optional[str] = None,
    category: Optional[str] = None,
) -> List[dict]:
    """Return books matching the given filters. All filters are optional."""
    await asyncio.sleep(0)  # yields control so other requests can run
    results = books
    if title:
        results = [b for b in results if title.lower() in b["title"].lower()]
    if author:
        results = [b for b in results if author.lower() in b["author"].lower()]
    if category:
        results = [b for b in results if category.lower() == b["category"].lower()]
    return results


# ---- Endpoint 2: Borrow a book ----
@app.post("/borrow")
async def borrow_book(request: BorrowRequest) -> dict:
    """Register a borrow. Uses async so many users can borrow at once."""
    await asyncio.sleep(0)
    book = next((b for b in books if b["id"] == request.book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    if book["available_copies"] <= 0:
        raise HTTPException(status_code=400, detail="No copies available")
    book["available_copies"] -= 1
    due = date.today() + timedelta(days=14)
    loans.append({
        "user_id": request.user_id,
        "book_id": request.book_id,
        "due_date": due.isoformat(),
        "returned": False,
    })
    return {"message": "Book borrowed successfully",
            "book": book["title"], "due_date": due.isoformat()}


# ---- Endpoint 3: Return a book ----
@app.post("/return")
async def return_book(request: ReturnRequest) -> dict:
    """Return a book and calculate a fine if late (Le 500 per day)."""
    await asyncio.sleep(0)
    loan = next((l for l in loans
                 if l["user_id"] == request.user_id
                 and l["book_id"] == request.book_id
                 and not l["returned"]), None)
    if loan is None:
        raise HTTPException(status_code=404, detail="No active loan found")
    loan["returned"] = True
    # restore copy count
    for b in books:
        if b["id"] == request.book_id:
            b["available_copies"] += 1
    # fine calculation
    days_late = (date.today() - date.fromisoformat(loan["due_date"])).days
    fine = max(0, days_late) * 500  # Le 500 per day overdue
    return {"message": "Book returned", "fine_amount": fine}


# ---- Endpoint 4: Overdue list ----
@app.get("/overdue")
async def list_overdue() -> List[dict]:
    """Return all loans that are past their due date and not returned."""
    await asyncio.sleep(0)
    today = date.today()
    overdue = []
    for l in loans:
        if not l["returned"]:
            days_late = (today - date.fromisoformat(l["due_date"])).days
            if days_late > 0:
                book = next((b for b in books if b["id"] == l["book_id"]), {})
                overdue.append({
                    "user_id": l["user_id"],
                    "book_title": book.get("title", "Unknown"),
                    "days_late": days_late,
                    "fine": days_late * 500,
                })
    return overdue
