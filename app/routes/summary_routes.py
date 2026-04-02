from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.record_model import Record
from sqlalchemy import func

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    total_income = db.query(func.sum(Record.amount)).filter(Record.type == "income").scalar()
    total_expense = db.query(func.sum(Record.amount)).filter(Record.type == "expense").scalar()

    return {
        "total_income": total_income or 0,
        "total_expense": total_expense or 0,
        "net_balance": (total_income or 0) - (total_expense or 0)
    }