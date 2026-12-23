from datetime import date
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func
import models
from database import engine, SessionLocal

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Expense(BaseModel):
    title: str
    amount: float
    category: str
    expense_date: date | None = None

@app.get("/")
def home():
    return {"message": "Welcome to Expense Tracker API"}

# 1. CREATE: Add a new expense (uses today's date if none provided)
@app.post("/expenses")
def add_expense(expense: Expense, db: Session = Depends(get_db)):
    new_expense = models.ExpenseDB(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        expense_date=expense.expense_date or date.today()
    )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return {"message": "Expense added", "expense": new_expense}

# 2. READ + FILTER: View all expenses, or filter by category
@app.get("/expenses")
def get_expenses(category: str | None = None, db: Session = Depends(get_db)):
    query = db.query(models.ExpenseDB)
    if category:
        query = query.filter(models.ExpenseDB.category == category)
    return {"expenses": query.all()}

# 3. UPGRADED SUMMARY: Grand total + spending per category (GROUP BY)
@app.get("/expenses/summary")
def get_summary(db: Session = Depends(get_db)):
    total = db.query(func.sum(models.ExpenseDB.amount)).scalar()

    category_rows = (
        db.query(models.ExpenseDB.category, func.sum(models.ExpenseDB.amount))
        .group_by(models.ExpenseDB.category)
        .all()
    )

    by_category = {category: amount for category, amount in category_rows}

    return {
        "total_expenses": total or 0,
        "by_category": by_category
    }

# 4. UPDATE: Edit an existing expense by ID
@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_data: Expense, db: Session = Depends(get_db)):
    expense = db.query(models.ExpenseDB).filter(models.ExpenseDB.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    expense.title = updated_data.title
    expense.amount = updated_data.amount
    expense.category = updated_data.category
    if updated_data.expense_date:
        expense.expense_date = updated_data.expense_date
    db.commit()
    db.refresh(expense)
    return {"message": "Expense updated", "expense": expense}

# 5. DELETE: Remove an expense by ID
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(models.ExpenseDB).filter(models.ExpenseDB.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    db.delete(expense)
    db.commit()
    return {"message": "Expense deleted successfully"}
