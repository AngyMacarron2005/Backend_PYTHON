from sqlalchemy.orm import Session
from sqlalchemy import delete

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from src.alchemy.alchemy import ProgrammerProfile, ProgrammerAvailability
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD
from mod.programador.domain.entities.AvailabilityDDD import AvailabilityDDD
from shared.app_error import AppError

class ProgrammerCommandDB(ProgrammerRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id):
        row = (
            self.db.query(ProgrammerProfile).filter(ProgrammerProfile.id == id).first()
        )
        return ProgrammerProfileDDD(
            availability=row.available,
            avatar_url=row.avatar_url,
            bio=row.bio,
            contact_links=[],
            id=row.id,
            name=row.name,
            specialty=row.specialty,
            user_id=row.user_id,
            portafolioId=row.portfolio.id
        )

    def getByUserId(self, id):
        row = self.db.query(ProgrammerProfile).filter(ProgrammerProfile.user_id == id).first()
        if row is None:
            raise AppError.not_found("Perfil de programador no encontrado")
        return ProgrammerProfileDDD(
            availability=[
                AvailabilityDDD(
                    day=a.day,
                    end_minutes=a.end_minutes,
                    start_minutes=a.start_minutes
                )
                for a in row.available
            ],
            avatar_url=row.avatar_url,
            bio=row.bio,
            contact_links=[],
            id=row.id,
            name=row.name,
            specialty=row.specialty,
            user_id=row.user_id,
            portafolioId=row.portfolio.id
        )

    def list(self):
        rows = self.db.query(ProgrammerProfile).all()
        return [
            ProgrammerProfileDDD(
                availability=[
                AvailabilityDDD(
                    day=a.day,
                    end_minutes=a.end_minutes,
                    start_minutes=a.start_minutes
                )
                for a in row.available
            ],
                avatar_url=row.avatar_url,
                bio=row.bio,
                contact_links=[],
                id=row.id,
                name=row.name,
                specialty=row.specialty,
                user_id=row.user_id,
                portafolioId=row.portfolio.id
            )
            for row in rows
        ]

    def save(self, input):
        profile = (
            self.db.query(ProgrammerProfile)
            .filter(ProgrammerProfile.id == input._id)
            .one_or_none()
        )

        if profile:
            profile.name = input._name
            profile.avatar_url = input._avatar_url  # ✅
            profile.bio = input._bio
            profile.specialty = input._specialty

            # 1) borrar todas las disponibilidades actuales
            (
                self.db.query(ProgrammerAvailability)
                .filter(ProgrammerAvailability.programmer_id == profile.id)
                .delete(synchronize_session=False)
            )

            # 2) insertar nuevas
            new_rows = [
                ProgrammerAvailability(
                    programmer_id=profile.id,
                    day=a.day,  # si necesitas enum: Weekday[a.day]
                    start_minutes=a.start_minutes,
                    end_minutes=a.end_minutes,
                )
                for a in (input._availability or [])
            ]
            self.db.add_all(new_rows)

        else:
            profile = ProgrammerProfile(
                id=input._id,                 # opcional si tu id viene del dominio
                name=input._name,
                avatar_url=input._avatar_url,
                bio=input._bio,
                specialty=input._specialty,
                user_id=input._user_id,
            )
            self.db.add(profile)

            # si también quieres crear disponibilidades al crear:
            new_rows = [
                ProgrammerAvailability(
                    programmer_id=profile.id,
                    day=a.day,
                    start_minutes=a.start_minutes,
                    end_minutes=a.end_minutes,
                )
                for a in (input._availability or [])
            ]
            self.db.add_all(new_rows)

        self.db.commit()
        self.db.refresh(profile)
        return profile.id

