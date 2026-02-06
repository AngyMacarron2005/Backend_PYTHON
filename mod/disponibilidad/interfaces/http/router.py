# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from shared.db import get_db
from shared.api_response import ApiResponse

from mod.programador.application.use_cases.ListProgrammerHandler import ListProgrammersUseCase
from mod.programador.application.use_cases.SearchProgrammerHandler import SearchProgrammerUseCase
from mod.programador.application.use_cases.CreateProgrammerHandler import CreateProgrammerUseCase
from mod.programador.application.dto.programmer_create_dto import ProgrammerProfileCreateDTO
from mod.programador.infra.repo.ProgrammerCommandDB import (
    ProgrammerDB,
)

router = APIRouter()


@router.get("/")
def list_programmers(db: Session = Depends(get_db)):
    try:
        repo = ProgrammerDB(db)
        uc = ListProgrammersUseCase(repo)
        data = uc.execute()
        return ApiResponse.success("Lista de programadores", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}")
def get_programmer_by_id(id: str, db: Session = Depends(get_db)):
    try:
        repo = ProgrammerDB(db)
        uc = SearchProgrammerUseCase(repo)
        data = uc.execute(id)
        return ApiResponse.success("Programador encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.post("/")
def create_programmer(programmer: ProgrammerProfileCreateDTO, db: Session = Depends(get_db)):
    try:
        repo = ProgrammerDB(db)
        uc = CreateProgrammerUseCase(repo)
        data = uc.execute(programmer)
        return ApiResponse.success("Programador creado", data)
    except Exception as e:
        return ApiResponse.error(str(e))
    
# @router.put("/{id}")
# def update_programmer(id: int, programmer: dict = Body(...), db: Session = Depends(get_db)):
#     # id viene de la URL, programmer es el JSON del body
#     return ApiResponse.success("Programador actualizado", {"id": id, **programmer})