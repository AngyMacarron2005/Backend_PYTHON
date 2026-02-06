from secrets import token_hex
from typing import Optional
from datetime import datetime
from enum import Enum


# ===== Enum =====
class Weekday(Enum):
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"
    SUN = "SUN"


# ===== Utils equivalentes =====
def time_to_minutes(date_str: str) -> int:
    dt = datetime.fromisoformat(date_str)
    return dt.hour * 60 + dt.minute


def get_day_in_date(date_str: str) -> Weekday:
    dt = datetime.fromisoformat(date_str)
    weekday_map = {
        0: Weekday.MON,
        1: Weekday.TUE,
        2: Weekday.WED,
        3: Weekday.THU,
        4: Weekday.FRI,
        5: Weekday.SAT,
        6: Weekday.SUN,
    }
    return weekday_map[dt.weekday()]


class AsesoriaDDD:
    def __init__(
        self,
        requester_id: str,
        programmer_id: str,
        date: str,
        duration_min: int,
        status: str,
        comment: Optional[str] = None,
        response_message: Optional[str] = None,
        id: Optional[str] = None,
    ):
        self._id = id or token_hex(12)
        self._requester_id = requester_id
        self._programmer_id = programmer_id

        self._date = date

        hour = time_to_minutes(date)
        self._hour = hour if hour is not None else 12

        weekday = get_day_in_date(date)
        self._weekday = weekday if weekday is not None else Weekday.MON

        self._duration_min = duration_min
        self._comment = comment
        self._status = status
        self._response_message = response_message

    # ===== Getters =====
    def get_id(self) -> str:
        return self._id

    def get_requester_id(self) -> str:
        return self._requester_id

    def get_programmer_id(self) -> str:
        return self._programmer_id

    def get_date(self) -> datetime:
        return self._date

    def get_weekday(self) -> Weekday:
        return self._weekday

    def get_hour(self) -> int:
        return self._hour

    def get_duration_min(self) -> int:
        return self._duration_min

    def get_comment(self) -> Optional[str]:
        return self._comment

    def get_status(self) -> str:
        return self._status

    def get_response_message(self) -> Optional[str]:
        return self._response_message

    # ===== Setters =====
    def set_status(self, status: str) -> None:
        self._status = status

    def set_response_message(self, message: str) -> None:
        self._response_message = message

    def set_hour(self, hour: int) -> None:
        self._hour = hour
