from __future__ import annotations



from mod.asesoria.application.dto.AsesoriaUpdateDTO import AsesoriaUpdateDTO
from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository


class UpdateAsesoriaHandler:
    def __init__(self, repo: AsesoriaRepository):
        self.repo = repo

    def execute(self, input: AsesoriaUpdateDTO, asesoriaId: str) -> str:
        prev = self.repo.get_by_id(asesoriaId)
        prev.set_response_message(input.responseMessage)
        prev.set_status(input.status)

        self.repo.save(prev)

        return asesoriaId