from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.camper_schema import CamperCreate, CamperResponse
from app.services import camper_service

print("Camper router cargado correctamente")

router = APIRouter(prefix="/campers", tags=["Campers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CamperResponse)
def create_camper(data: CamperCreate, db: Session = Depends(get_db)):
    try:
        return camper_service.create_camper(db, data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[CamperResponse])
def get_campers(db: Session = Depends(get_db)):
    return camper_service.get_all(db)