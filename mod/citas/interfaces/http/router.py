# app/mod/programador/api/routes.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from shared.db import get_db
from shared.api_response import ApiResponse

from mod.citas.application.use_cases.ListReceivedCitasHandler import ListReceivedCitasHandler
from mod.citas.application.use_cases.ListSendedCitasHandler import ListSendedCitasHandler
from mod.asesoria.infra.repo.AsesoriaCommandDB import AsesoriaCommandDB 
from mod.portafolio.infra.repo.PortafolioCommandDB import PortafolioCommandDB 
from mod.usuario.infra.repo.UserCommandDB import UserCommandDB 

router = APIRouter()


@router.get("/{id}/received")
def listReceivedAsesories(id: str, db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        portRepo = PortafolioCommandDB(db)
        userRepo = UserCommandDB(db)
        uc = ListReceivedCitasHandler(repo,userRepo,portRepo)
        data = uc.execute(id)
        return ApiResponse.success("Listado encontrado", data)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}/sended")
def listReceivedAsesories(id: str, db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        userRepo = UserCommandDB(db)
        uc = ListSendedCitasHandler(repo,userRepo)
        data = uc.execute(id)
        return ApiResponse.success("Lista encontrado", data)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
