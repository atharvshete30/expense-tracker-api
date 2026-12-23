# Personal Expense Tracker API

A RESTful API built with **FastAPI** and **SQLite** (via SQLAlchemy) to track, filter, and summarize daily expenses.

## Features
- **CRUD Operations:** Add, view, update, and delete expenses.
- **Category Filtering:** Filter expenses dynamically using query parameters (`?category=Food`).
- **Spending Summary:** Calculate total spending automatically via SQL aggregation.
- **Interactive Docs:** Built-in Swagger UI testing dashboard at `/docs`.

## Tech Stack
- Python 3
- FastAPI & Uvicorn
- SQLAlchemy & SQLite
- Pydantic

## How to Run Locally
1. Clone the repository and open the folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
