
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, FeasibilityInterval, Schedulability


class DeadlineMonotonic(SchedulingAlgorithmInterface):

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for DM, the job with the shortest relative deadline has the highest priority
        return min(jobs, key=lambda job: job.task.deadline)

    def feasibility_interval(self, taskset: TaskSet) -> FeasibilityInterval:
        raise NotImplementedError("Feasibility interval for DM is not implemented yet.")

    def analytical_test(self, taskset: TaskSet) -> Schedulability:

        # if necessary is not satisfied, unschedulable
        if not self.necessary_condition(taskset):
            return Schedulability.UNSCHEDULABLE

        # no tasks, schedulable
        if not taskset.tasks:
            return Schedulability.SCHEDULABLE

        # if the task set has implicit deadlines, we can use the liu / layland bound
        if taskset.implicit_deadline:

            n: int = len(taskset.tasks)
            bound: float = n * (2 ** (1 / n) - 1)

            # in particular, this is sufficient but not necessary
            if taskset.utilization <= bound:
                return Schedulability.SCHEDULABLE

        return Schedulability.UNKNOWN
