
from dataclasses import dataclass


@dataclass
class FeasibilityInterval:

    start: int
    end: int

    def __post_init__(self) -> None:
        if self.start >= self.end:
            raise ValueError("Invalid feasibility interval: start must be less than end.")
