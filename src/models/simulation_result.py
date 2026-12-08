
from dataclasses import dataclass
from typing import Optional, List

from .job import Job
from .execution import Execution


@dataclass
class SimulationResult:
    schedulable: bool
    completed_jobs: List[Job]
    missed_job: Optional[Job]
    end_time: int
    execution_history: List[Execution] = None

