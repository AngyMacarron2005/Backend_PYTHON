
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from shared.db import get_db
from shared.api_response import ApiResponse

from mod.asesoria.application.use_cases.ListAsesoriaHandler import ListAsesoriaHandler
from mod.asesoria.application.use_cases.SearchAsesoriaHandler import SearchAsesoriaHandler
from mod.asesoria.application.use_cases.UpdateAsesoriaHandler import UpdateAsesoriaHandler
from mod.asesoria.application.use_cases.CreateAsesoriaHandler import CreateAsesoriaHandler
from mod.asesoria.application.dto.AsesoriaCreateDTO import AsesoriaCreateDTO
from mod.asesoria.application.dto.AsesoriaUpdateDTO import AsesoriaUpdateDTO
from mod.asesoria.infra.repo.AsesoriaCommandDB import AsesoriaCommandDB

router = APIRouter()


@router.get("/")
def listAsesorias(db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        uc = ListAsesoriaHandler(repo)
        data = uc.execute()
        return ApiResponse.success("Lista de asesorias", [d.__dict__ for d in data])
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.get("/{id}")
def getAsesoria(id: str, db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        uc = SearchAsesoriaHandler(repo)
        data = uc.execute(id)
        return ApiResponse.success("Asesoria encontrada", data.__dict__)
    except Exception as e:
        print(e)
        return ApiResponse.error(str(e))
    
@router.post("/")
def createAsesoria(asesoria: AsesoriaCreateDTO, db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        uc = CreateAsesoriaHandler(repo)
        data = uc.execute(asesoria)
        return ApiResponse.success("Asesoria creada", data)
    except Exception as e:
        return ApiResponse.error(str(e))
    
@router.put("/{id}")
def updateAsesoria(id: str, asesoria: AsesoriaUpdateDTO, db: Session = Depends(get_db)):
    try:
        repo = AsesoriaCommandDB(db)
        uc = UpdateAsesoriaHandler(repo)
        data = uc.execute(asesoria, id)
        return ApiResponse.success("Asesoria actualizada", data)
    except Exception as e:
        return ApiResponse.error(str(e))