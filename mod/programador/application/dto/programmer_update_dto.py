from pydantic import BaseModel
from typing import List

class DisponibilidadItem(BaseModel):
    day: str
    startMinutes: int
    endMinutes: int

class ProgrammerProfileUpdateDTO(BaseModel):
    userId: str
    bio: str
    specialty: str
    disponibilidad: List[DisponibilidadItem]