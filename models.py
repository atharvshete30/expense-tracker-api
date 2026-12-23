from datetime import date
from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class ExpenseDB(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    amount = Column(Float)
    category = Column(String)
    expense_date = Column(Date, default=date.today)
