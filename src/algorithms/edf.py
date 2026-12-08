
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, FeasibilityInterval, Schedulability


class EarliestDeadlineFirst(SchedulingAlgorithmInterface):

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for EDF, the job with the earliest absolute deadline has the highest priority
        return min(jobs, key=lambda job: job.absolute_deadline)

    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        raise NotImplementedError("Feasibility interval for EDF is not implemented yet.")

    def analytical_test(self, taskset: TaskSet) -> Schedulability:
        raise NotImplementedError("Analytical test for EDF is not implemented yet.")

