from dataclasses import dataclass
from typing import List

@dataclass
class DisponibilidadItem:
    day: str
    startMinutes: str
    endMinutes: str
    
@dataclass
class ProgrammerProfileCreateDTO:
    userId: str
    bio: str
    specialty: str
    disponibilidad: List[DisponibilidadItem]