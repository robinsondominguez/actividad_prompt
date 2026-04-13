from pydantic import BaseModel

class ComputerCreate(BaseModel):
    serial: str
    brand: str
    model: str

class ComputerResponse(ComputerCreate):
    id: int
    status: str

    class Config:
        from_attributes = True