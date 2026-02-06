# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class AsesoriaOutputDTO:
    programmerId: str
    date: str
    hour: int
    durationMin: int
    comment: str|None
    status: str
    responseMessage: str|None