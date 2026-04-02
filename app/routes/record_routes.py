from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.record_model import Record

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/records")
def create_record(amount: float, type: str, category: str, date: str, notes: str, db: Session = Depends(get_db)):
    record = Record(amount=amount, type=type, category=category, date=date, notes=notes)
    db.add(record)
    db.commit()
    return {"message": "Record added"}

@router.get("/records")
def get_records(db: Session = Depends(get_db)):
    return db.query(Record).all()