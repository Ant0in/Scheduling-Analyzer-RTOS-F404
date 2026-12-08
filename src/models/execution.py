
from dataclasses import dataclass

from src.models import Job


@dataclass
class Execution:

    """A class that represents the execution of a job on a processor. It has:
    - `job`: The job that is being executed.
    - `start_time`: The time at which the job starts executing.
    - `end_time`: The time at which the job finishes executing.
    """

    job: Job
    start_time: int
    end_time: int

