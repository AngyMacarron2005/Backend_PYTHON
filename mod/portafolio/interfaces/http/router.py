# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from shared.db import get_db
from shared.api_response import ApiResponse

from mod.portafolio.application.use_cases.ListPortafolioHandler import ListPortafolioHandler
from mod.portafolio.application.use_cases.SearchPortafolioHandler import SearchPortafolioHandler
from mod.portafolio.application.use_cases.CreatePortafolioHandler import CreatePortafolioHandler
from mod.portafolio.application.use_cases.UpdatePortafolioHandler import UpdatePortafolioHandler
from mod.portafolio.application.dto.PortafolioCreateDTO import PortafolioCreateDTO
from mod.portafolio.application.dto.PortafolioUpdateDTO import PortafolioUpdateDTO
from mod.portafolio.infra.repo.PortafolioCommandDB import PortafolioCommandDB
from mod.proyecto.infra.repo.ProyectCommandDB import ProyectCommandDB

router = APIRouter()


@router.get("/")
def list(db: Session = Depends(get_db)):
    try:
        repo = PortafolioCommandDB(db)
        uc = ListPortafolioHandler(repo)
        data =  uc.execute()
        return ApiResponse.success("Lista de portafolios", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}")
def search(id: str, db: Session = Depends(get_db)):
    try:
        repo = PortafolioCommandDB(db)
        proyectRepo = ProyectCommandDB(db)
        uc = SearchPortafolioHandler(repo,proyectRepo)
        data = uc.execute(id)
        return ApiResponse.success("Portafolio encontrado", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.post("/")
def create(portafolio: PortafolioCreateDTO, db: Session = Depends(get_db)):
    try:
        repo = PortafolioCommandDB(db)
        uc = CreatePortafolioHandler(repo)
        data = uc.execute(portafolio)
        return ApiResponse.success("Portafolio creado", data.__dict__)
    except Exception as e:
        return ApiResponse.error(str(e))
    
@router.put("/{id}")
def update(id: str, portafolio: PortafolioUpdateDTO, db: Session = Depends(get_db)):
    try:
        repo = PortafolioCommandDB(db)
        uc = UpdatePortafolioHandler(repo)
        res = uc.execute(portafolio, id)
        return ApiResponse.success("Portafolio actualizado", res)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    