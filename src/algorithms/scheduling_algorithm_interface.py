
from abc import ABC, abstractmethod
from typing import List

from src.models import Job, TaskSet, FeasibilityInterval


class SchedulingAlgorithmInterface(ABC):
    
    """An abstract base class for scheduling algorithms."""

    @abstractmethod
    def assign_priority(self, jobs: List[Job]) -> Job:
        raise NotImplementedError("This method should be implemented by subclasses.")

    @abstractmethod
    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        raise NotImplementedError("This method should be implemented by subclasses.")

