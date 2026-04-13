from sqlalchemy import Column, Integer, String
from app.config.database import Base

class Computer(Base):
    __tablename__ = "computers"

    id = Column(Integer, primary_key=True, index=True)
    serial = Column(String, unique=True, nullable=False)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    status = Column(String, default="disponible")  # disponible | en uso | dañado