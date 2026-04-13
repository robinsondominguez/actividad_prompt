from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.computer_schema import ComputerCreate, ComputerResponse
from app.services import computer_service

router = APIRouter(prefix="/computers", tags=["Computers"])

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ComputerResponse)
def create_computer(data: ComputerCreate, db: Session = Depends(get_db)):
    try:
        return computer_service.create_computer(db, data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[ComputerResponse])
def get_computers(db: Session = Depends(get_db)):
    return computer_service.get_all(db)

