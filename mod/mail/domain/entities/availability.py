from dataclasses import dataclass
# from ..value_objects.weekday import Weekday

@dataclass(frozen=True)
class Availability:
    # day: Weekday
    start_minutes: int
    end_minutes: int

    def validate(self) -> None:
        if self.start_minutes < 0 or self.end_minutes < 0:
            raise ValueError("Minutes cannot be negative")
        if self.start_minutes >= self.end_minutes:
            raise ValueError("start_minutes must be < end_minutes")