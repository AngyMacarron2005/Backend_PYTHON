# app/mod/programador/application/dto/programmer_list_dto.py
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class UserOutputDTO:
    id: str
    firebaseUid: str
    username: str
    foto_perfil: str
    email: str
    rol: str