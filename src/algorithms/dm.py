
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, FeasibilityInterval


class DeadlineMonotonic(SchedulingAlgorithmInterface):

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for DM, the job with the shortest relative deadline has the highest priority
        return min(jobs, key=lambda job: job.task.deadline)

    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        ...

