

from dataclasses import dataclass
from typing import Optional

from .taskset import TaskSet
from .schedulability import Schedulability
from .simulation_result import SimulationResult


@dataclass
class ProcessorResult:

    taskset: TaskSet
    analytical_result: Schedulability
    schedulable: Optional[bool] = None
    simulation_result: Optional[SimulationResult] = None

    @property
    def simulated(self) -> bool:
        """Returns True if the task set has been simulated, False otherwise."""
        return self.simulation_result is not None

