from sqlalchemy import Column, Integer, ForeignKey, DateTime
from datetime import datetime
from app.config.database import Base

class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True, index=True)
    computer_id = Column(Integer, ForeignKey("computers.id"))
    camper_id = Column(Integer, ForeignKey("campers.id"))

    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)