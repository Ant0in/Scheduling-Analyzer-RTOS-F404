
from dataclasses import dataclass
from typing import Optional, List

from .job import Job
from .execution import Execution


@dataclass
class SimulationResult:

    """
    A class that represents the result of simulating a task set on a single processor. It has:
    - `schedulable`: Whether the task set is schedulable.
    - `completed_jobs`: A list of the jobs that completed successfully.
    - `missed_job`: The job that missed its deadline, if any.
    - `end_time`: The time at which the simulation ended.
    - `execution_history`: A list of the executions that occurred during the simulation.
    """

    schedulable: bool
    completed_jobs: List[Job]
    missed_job: Optional[Job]
    end_time: int
    execution_history: List[Execution] = None

