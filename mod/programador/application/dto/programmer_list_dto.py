# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
from typing import List

@dataclass
class DisponibilidadItem():
    day: str
    startMinutes: int
    endMinutes: int
    
@dataclass
class ProgrammerListItemDTO:
    id: str
    name: str
    specialty: Optional[str]
    avatarUrl: Optional[str]
    bio: Optional[str]
    userId: str
    portafolioId: str
    disponibilidad: List[DisponibilidadItem]