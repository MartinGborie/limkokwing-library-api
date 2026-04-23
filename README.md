# Limkokwing Library API

A basic REST API for the Limkokwing University Library, built with Python and FastAPI.

## Description

This API allows students and librarians to:

- Search for books by title, author, or category
- Borrow and return books
- View all overdue loans with their fines

It was built as the Individual Assignment for **PROG315 - Object-Oriented Programming 2** (Semester 4, 2026).

## How to run

```bash
pip install fastapi "uvicorn[standard]"
uvicorn main:app --reload
```

Then open **http://127.0.0.1:8000/docs** in your browser to try the endpoints.

## Endpoints

| Method | Endpoint   | Purpose                            |
|--------|------------|------------------------------------|
| GET    | /books     | Search books by title / author / category |
| POST   | /borrow    | Borrow a book                       |
| POST   | /return    | Return a book (calculates fine)     |
| GET    | /overdue   | List all overdue loans              |

## Technology

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- `asyncio` for asynchronous request handling

## SDG Alignment

This project aligns with **Sustainable Development Goal 4 – Quality Education** by making library resources easier to access for all students.

## Author

**Martin Manyie Gborie** – BIT 1104F
