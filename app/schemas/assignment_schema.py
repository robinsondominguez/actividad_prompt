from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AssignmentCreate(BaseModel):
    computer_id: int
    camper_id: int

class AssignmentResponse(BaseModel):
    id: int
    computer_id: int
    camper_id: int
    start_time: datetime
    end_time: Optional[datetime]

    class Config:
        from_attributes = True