
from abc import ABC, abstractmethod
from typing import List

from src.models import Job, TaskSet, FeasibilityInterval, Schedulability


class SchedulingAlgorithmInterface(ABC):
    
    """An abstract base class for scheduling algorithms."""

    @abstractmethod
    def assign_priority(self, jobs: List[Job]) -> Job:
        pass

    @abstractmethod
    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        pass

    @abstractmethod
    def analytical_test(self, taskset: TaskSet) -> Schedulability:
        pass

    def necessary_condition(self, taskset: TaskSet) -> bool:
        # this is a necessary condition for schedulability, but not sufficient
        # in particular, checks if utilization is less than or equal to 1
        # and if all tasks have a wcet less than or equal to their deadline (or else they can never be scheduled)
        return (taskset.utilization <= 1) and all(task.wcet <= task.deadline for task in taskset.tasks)

