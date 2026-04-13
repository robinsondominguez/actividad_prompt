from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.assignment_schema import *
from app.services import assignment_service

router = APIRouter(prefix="/assignments", tags=["Assignments"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def assign(data: AssignmentCreate, db: Session = Depends(get_db)):
    return assignment_service.assign_computer(db, data)

@router.post("/release/{assignment_id}")
def release(assignment_id: int, db: Session = Depends(get_db)):
    return assignment_service.release_computer(db, assignment_id)

@router.get("/history")
def history(computer_id: int = None, camper_id: int = None, db: Session = Depends(get_db)):
    return assignment_service.get_history(db, computer_id, camper_id)