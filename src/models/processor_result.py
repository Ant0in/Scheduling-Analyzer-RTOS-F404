

from dataclasses import dataclass
from typing import Optional

from .taskset import TaskSet
from .schedulability import Schedulability
from .simulation_result import SimulationResult


@dataclass
class ProcessorResult:

    """
    A class that represents the result of checking the schedulability of a task set on a single processor. It has:
    - `taskset`: The task set that was checked.
    - `analytical_result`: The result of the analytical check.
    - `schedulable`: Whether the task set is schedulable.
    - `simulation_result`: The result of the simulation, if it was performed.
    """

    taskset: TaskSet
    analytical_result: Schedulability
    schedulable: Optional[bool] = None
    simulation_result: Optional[SimulationResult] = None

    @property
    def simulated(self) -> bool:
        """Returns True if the task set has been simulated, False otherwise."""
        return self.simulation_result is not None

