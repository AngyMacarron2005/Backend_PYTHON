# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class ProgrammerListItemDTO:
    id: str
    name: str
    specialty: Optional[str]
    avatar_url: Optional[str]
    bio: Optional[str]
    user_id: str