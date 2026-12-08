
from dataclasses import dataclass

from src.models import Job


@dataclass
class Execution:
    job: Job
    start_time: int
    end_time: int

