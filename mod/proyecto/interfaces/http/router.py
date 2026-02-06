# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from mod.programador.infra.repo.ProgrammerCommandDB import ProgrammerCommandDB
from shared.db import get_db
from shared.api_response import ApiResponse

from mod.proyecto.application.use_cases.ListProyectHandler import ListProyectHandler
from mod.proyecto.application.use_cases.SearchProyectHandler import SearchProyectHandler
from mod.proyecto.application.use_cases.CreateProyectHandler import CreateProyectHandler
from mod.proyecto.application.dto.ProyectCreateDTO import ProyectCreateDTO
from mod.proyecto.infra.repo.ProyectCommandDB import ProyectCommandDB
from mod.usuario.infra.repo.UserCommandDB import UserCommandDB
from mod.portafolio.infra.repo.PortafolioCommandDB import PortafolioCommandDB

router = APIRouter()


@router.get("/")
def list(db: Session = Depends(get_db)):
    try:
        repo = ProyectCommandDB(db)
        uc = ListProyectHandler(repo)
        data =  uc.execute()
        return ApiResponse.success("Lista de proyectos", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}")
def search(id: str, db: Session = Depends(get_db)):
    try:
        repo = ProyectCommandDB(db)
        uc = SearchProyectHandler(repo)
        data = uc.execute(id)
        return ApiResponse.success("Proyecto encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.post("/")
def create(user: ProyectCreateDTO, db: Session = Depends(get_db)):
    try:
        repo = ProyectCommandDB(db)
        userRepo = UserCommandDB(db)
        portafolioRepo = PortafolioCommandDB(db)
        uc = CreateProyectHandler(repo, userRepo, portafolioRepo)
        data = uc.execute(user)
        return ApiResponse.success("Proyecto creado", data)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
