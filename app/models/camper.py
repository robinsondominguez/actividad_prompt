from sqlalchemy import Column, Integer, String
from app.config.database import Base

class Camper(Base):
    __tablename__ = "campers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    document = Column(String, unique=True, nullable=False)
    group = Column(String, nullable=False)