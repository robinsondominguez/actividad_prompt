from sqlalchemy.orm import Session
from app.models.computer import Computer

def create_computer(db: Session, data):
    existing = db.query(Computer).filter_by(serial=data.serial).first()
    if existing:
        raise Exception("El serial ya existe")

    computer = Computer(**data.dict())
    db.add(computer)
    db.commit()
    db.refresh(computer)
    return computer

def get_all(db: Session):
    return db.query(Computer).all()