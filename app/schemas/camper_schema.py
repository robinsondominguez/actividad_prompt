from pydantic import BaseModel

class CamperCreate(BaseModel):
    name: str
    document: str
    group: str

class CamperResponse(CamperCreate):
    id: int

    class Config:
        from_attributes = True