# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from mod.programador.infra.repo.ProgrammerCommandDB import ProgrammerCommandDB
from mod.usuario.infra.repo.UserCommandDB import UserCommandDB
from mod.portafolio.infra.repo.PortafolioCommandDB import PortafolioCommandDB
from shared.db import get_db
from shared.api_response import ApiResponse

from mod.usuario.application.use_cases.ListUserHandler import ListUserHandler
from mod.usuario.application.use_cases.SearchUserHandler import SearchUserHandler
from mod.usuario.application.use_cases.CreateUserHandler import CreateUserHandler
from mod.programador.application.use_cases.SearchProgrammerByUserIdHandler import SearchProgrammerByUserIdHandler
from mod.usuario.application.use_cases.UpdateUserHandler import UpdateUserHandler
from mod.usuario.application.dto.UserCreateDTO import UserCreateDTO
from mod.usuario.application.dto.UserUpdateDTO import UserUpdateDTO

router = APIRouter()


@router.get("/")
def list(db: Session = Depends(get_db)):
    try:
        repo = UserCommandDB(db)
        uc = ListUserHandler(repo)
        data =  uc.execute()
        return ApiResponse.success("Lista de programadores", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}")
def search(id: str, db: Session = Depends(get_db)):
    try:
        repo = UserCommandDB(db)
        uc = SearchUserHandler(repo)
        data = uc.execute(id)
        return ApiResponse.success("Programador encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
@router.get("/{id}/programmerProfile")
def search(id: str, db: Session = Depends(get_db)):
    try:
        repo = ProgrammerCommandDB(db)
        userRepo = UserCommandDB(db)
        uc = SearchProgrammerByUserIdHandler(repo, userRepo)
        data = uc.execute(id)
        return ApiResponse.success("Programador encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.post("/")
def create(user: UserCreateDTO, db: Session = Depends(get_db)):
    try:
        repo = UserCommandDB(db)
        uc = CreateUserHandler(repo)
        data = uc.execute(user)
        return ApiResponse.success("Usuario creado", data)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.put("/{id}")
def update(id: str, user: UserUpdateDTO, db: Session = Depends(get_db)):
    try:
        repo = UserCommandDB(db)
        repoProgramer = ProgrammerCommandDB(db)
        repoPortafolio = PortafolioCommandDB(db)
        uc = UpdateUserHandler(repo,repoProgramer,repoPortafolio)
        res= uc.execute(user, id)
        return ApiResponse.success("Programador actualizado",res)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    