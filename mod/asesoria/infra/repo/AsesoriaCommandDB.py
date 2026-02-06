from sqlalchemy.orm import Session

from src.alchemy.alchemy import Booking
from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository
from mod.asesoria.domain.entities.AsesoriaDDD import AsesoriaDDD


class AsesoriaCommandDB(AsesoriaRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id):
        row = self.db.query(Booking).filter(Booking.id == id).first()
        if row is None:
            return None
        return AsesoriaDDD(
            comment=row.comment,
            date=row.date,
            duration_min=row.duration_min,
            programmer_id=row.programmer_id,
            requester_id=row.requester_id,
            status=row.status,
            id=row.id,
        )


    def list(self):
        rows = self.db.query(Booking).all()
        return [
            AsesoriaDDD(
                comment=row.comment,
                date=row.date,
                duration_min=row.duration_min,
                programmer_id=row.programmer_id,
                requester_id=row.requester_id,
                status=row.status,
                id=row.id,
            )
            for row in rows
        ]
    def listReceived(self,id:str):
        rows = self.db.query(Booking).filter(Booking.programmer_id == id).all()
        return [
            AsesoriaDDD(
                comment=row.comment,
                date=row.date,
                duration_min=row.duration_min,
                programmer_id=row.programmer_id,
                requester_id=row.requester_id,
                status=row.status,
                id=row.id,
            )
            for row in rows
        ]
    def listSended(self,id:str):
        rows = self.db.query(Booking).filter(Booking.requester_id == id).all()
        return [
            AsesoriaDDD(
                comment=row.comment,
                date=row.date,
                duration_min=row.duration_min,
                programmer_id=row.programmer_id,
                requester_id=row.requester_id,
                status=row.status,
                id=row.id,
            )
            for row in rows
        ]

    def save(self, input):
        meet = (
            self.db.query(Booking)
            .filter(Booking.id == input.get_id())
            .one_or_none()
        )

        if meet:
            meet.response_message=input.get_response_message()
            meet.status = input.get_status()
        else:
            meet = Booking(
                date = input.get_date(),
                duration_min = input.get_duration_min(),
                hour = input.get_hour(),
                weekday = input.get_weekday(),
                comment = input.get_comment(),
                programmer_id = input.get_programmer_id(),
                requester_id = input.get_requester_id(),
                status = input.get_status()
            )
            self.db.add(meet)

        self.db.commit()
        self.db.refresh(meet)
        return meet.id
