from __future__ import annotations

from mod.asesoria.application.dto.AsesoriaCreateDTO import AsesoriaCreateDTO
from mod.asesoria.domain.entities.AsesoriaDDD import AsesoriaDDD
from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository


class CreateAsesoriaHandler:
    def __init__(self, repo: AsesoriaRepository):
        self.repo = repo

    def execute(self, input: AsesoriaCreateDTO) -> str:
        progr = AsesoriaDDD(
            comment=input.comment,
            date=input.date,
            duration_min=input.durationMin,
            id="Se borra",
            programmer_id=input.programmerId,
            requester_id=input.userId,
            response_message=None,
            status="PENDIENTE",
        )
        self.repo.save(progr)
        return progr.get_id()
