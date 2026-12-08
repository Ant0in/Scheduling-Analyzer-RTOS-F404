
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, FeasibilityInterval


class RateMonotonic(SchedulingAlgorithmInterface):

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for RM, the job with the shortest period has the highest priority
        return min(jobs, key=lambda job: job.task.period)

    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        ...

