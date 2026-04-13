from app.config.database import SessionLocal
from app.models.computer import Computer
from app.models.camper import Camper

def init_data():
    db = SessionLocal()

    if db.query(Computer).count() == 0:
        db.add_all([
            Computer(serial="PC001", brand="Dell", model="Optiplex"),
            Computer(serial="PC002", brand="HP", model="Elitebook")
        ])

    if db.query(Camper).count() == 0:
        db.add_all([
            Camper(name="Juan Perez", document="123", group="A1"),
            Camper(name="Maria Lopez", document="456", group="B1")
        ])

    db.commit()
    db.close()