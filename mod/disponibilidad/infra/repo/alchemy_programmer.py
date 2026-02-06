from sqlalchemy.orm import Session

from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO
from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from src.alchemy.alchemy import ProgrammerProfile
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD


class ProgrammerDB(ProgrammerRepository):
    def __init__(self, db: Session):
        self.db = db

    def list(self) -> list[ProgrammerProfile]:
        rows = (
            self.db.query(ProgrammerProfile)
            .filter(ProgrammerProfile.deleted == False)  # noqa: E712
            .order_by(ProgrammerProfile.created_at.desc())
            .all()
        )
        return rows

    def create(self, profile):
        data = ProgrammerProfile(
            user_id=profile.user_id,
            name=profile.name,
            specialty=profile.specialty,
            bio=profile.bio,
            avatar_url=None,
        )
        self.db.add(data)
        self.db.commit()
        return data.id

    def get_by_id(self, id):
        row = (
            self.db.query(ProgrammerProfile)
            .filter(ProgrammerProfile.id == id)
            .filter(ProgrammerProfile.deleted == False)  # noqa: E712
            .first()
        )
        return ProgrammerProfileDDD(
            row.id,
            row.user_id,
            row.name,
            row.specialty,
            row.bio,
            row.avatar_url,
            None,
            row.available,
        )