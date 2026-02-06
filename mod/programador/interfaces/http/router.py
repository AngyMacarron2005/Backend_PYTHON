# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from shared.db import get_db
from shared.api_response import ApiResponse

from mod.programador.application.use_cases.ListProgrammerHandler import (
    ListProgrammerHandler,
)
from mod.programador.application.use_cases.SearchProgrammerHandler import (
    SearchProgrammerHandler,
)
from mod.programador.application.use_cases.CreateProgrammerHandler import (
    CreateProgrammerHandler,
)
from mod.programador.application.use_cases.UpdateProgrammerHandler import (
    UpdateProgrammerHandler,
)
from mod.programador.application.dto.programmer_create_dto import (
    ProgrammerProfileCreateDTO,
)
from mod.programador.application.dto.programmer_update_dto import (
    ProgrammerProfileUpdateDTO,
)

from mod.programador.infra.repo.ProgrammerCommandDB import ProgrammerCommandDB
from mod.usuario.infra.repo.UserCommandDB import UserCommandDB

router = APIRouter()


@router.get("/")
def list_programmers(db: Session = Depends(get_db)):
    try:
        repo = ProgrammerCommandDB(db)
        uc = ListProgrammerHandler(repo)
        data = uc.execute()
        return ApiResponse.success("Lista de programadores", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))


@router.get("/{id}")
def get_programmer_by_id(id: str, db: Session = Depends(get_db)):
    try:
        repo = ProgrammerCommandDB(db)
        uc = SearchProgrammerHandler(repo)
        data = uc.execute(id)
        return ApiResponse.success("Programador encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))


@router.post("/")
def create_programmer(
    programmer: ProgrammerProfileCreateDTO, db: Session = Depends(get_db)
):
    try:
        repo = ProgrammerCommandDB(db)
        uc = CreateProgrammerHandler(repo)
        data = uc.execute(programmer)
        return ApiResponse.success("Programador creado", data)
    except Exception as e:
        return ApiResponse.error(str(e))


@router.put("/")
def update(user: ProgrammerProfileUpdateDTO, db: Session = Depends(get_db)):
    try:
        repo = ProgrammerCommandDB(db)
        userRepo = UserCommandDB(db)
        uc = UpdateProgrammerHandler(repo, userRepo)
        res = uc.execute(user)
        return ApiResponse.success("Programador actualizado", res)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
