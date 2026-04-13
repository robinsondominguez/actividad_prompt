from sqlalchemy.orm import Session
from datetime import datetime
from app.models.assignment import Assignment
from app.models.computer import Computer

def assign_computer(db: Session, data):
    computer = db.query(Computer).get(data.computer_id)

    if not computer:
        raise Exception("Computador no existe")

    if computer.status != "disponible":
        raise Exception("No disponible")

    assignment = Assignment(
        computer_id=data.computer_id,
        camper_id=data.camper_id
    )

    computer.status = "en uso"

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return assignment

def release_computer(db: Session, assignment_id):
    assignment = db.query(Assignment).get(assignment_id)

    if not assignment or assignment.end_time:
        raise Exception("Asignación inválida")

    computer = db.query(Computer).get(assignment.computer_id)

    assignment.end_time = datetime.utcnow()
    computer.status = "disponible"

    db.commit()
    return assignment

def get_history(db: Session, computer_id=None, camper_id=None):
    query = db.query(Assignment)

    if computer_id:
        query = query.filter_by(computer_id=computer_id)

    if camper_id:
        query = query.filter_by(camper_id=camper_id)

    return query.all()