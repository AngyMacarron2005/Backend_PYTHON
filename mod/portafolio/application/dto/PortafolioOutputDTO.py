# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List
from mod.proyecto.application.dto.ProyectOutputDTO import ProyectOutputDTO


@dataclass
class PortafolioOutputDTO:
    id: str
    ownerId: str
    title: str
    description: str
    project: List[ProyectOutputDTO]