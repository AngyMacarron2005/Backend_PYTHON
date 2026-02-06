# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class ProyectOutputDTO:
    id: str
    title: str
    description: str
    section: str
    participation: str
    repositoryUrl: str|None
    liveDemoUrl: str|None
    portafolioId: str