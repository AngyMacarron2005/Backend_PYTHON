from __future__ import annotations
from typing import List

from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository
from mod.asesoria.application.dto.AsesoriaOutputDTO import AsesoriaOutputDTO


class ListAsesoriaHandler:
    def __init__(self, repo: AsesoriaRepository):
        self.repo = repo

    def execute(self) -> List[AsesoriaOutputDTO]:
        rows = self.repo.list()
        return [
            AsesoriaOutputDTO(
                comment=p.get_comment(),
                date=p.get_date(),
                durationMin=p.get_duration_min(),
                hour=p.get_hour(),
                programmerId=p.get_programmer_id(),
                responseMessage=p.get_response_message(),
                status=p.get_status(),
            )
            for p in rows
        ]
