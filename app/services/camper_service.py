from sqlalchemy.orm import Session
from app.models.camper import Camper

def create_camper(db: Session, data):
    existing = db.query(Camper).filter_by(document=data.document).first()
    if existing:
        raise Exception("Documento duplicado")

    camper = Camper(**data.dict())
    db.add(camper)
    db.commit()
    db.refresh(camper)
    return camper

def get_all(db: Session):
    return db.query(Camper).all()