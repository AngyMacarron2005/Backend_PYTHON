from dataclasses import dataclass

@dataclass()
class AvailabilityDDD:
    start_minutes: int
    end_minutes: int
    day: str