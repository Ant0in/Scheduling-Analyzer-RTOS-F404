
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, FeasibilityInterval, Schedulability


class EarliestDeadlineFirst(SchedulingAlgorithmInterface):

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for EDF, the job with the earliest absolute deadline has the highest priority
        return min(jobs, key=lambda job: (job.absolute_deadline, job.task.id, job.release_time))

    def feasibility_interval(self, taskset: TaskSet) -> int:

        if not taskset.tasks:
            return 0

        # if taskset is synchronous, the feasibility interval is the busy period
        if taskset.synchronous:
            return taskset.busy_period

        return taskset.max_offset + 2 * taskset.hyperperiod

    def analytical_test(self, taskset: TaskSet) -> Schedulability:

        # if necessary is not satisfied, unschedulable
        if not self.necessary_condition(taskset):
            return Schedulability.NOT_SCHEDULABLE

        # for implicit deadlines, the necessary condition is also sufficient
        if taskset.implicit_deadline:
            return Schedulability.SCHEDULABLE

        # if it passes the processor demand analysis, it is schedulable
        if self.processor_demand_analysis(taskset):
            return Schedulability.SCHEDULABLE

        # if the taskset is synchronous and failed the processor demand analysis, it is unschedulable
        if taskset.synchronous:
            return Schedulability.UNSCHEDULABLE

        return Schedulability.UNKNOWN

