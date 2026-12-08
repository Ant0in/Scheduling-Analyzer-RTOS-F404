
from typing import List

from .scheduling_algorithm_interface import SchedulingAlgorithmInterface
from src.models import Job, TaskSet, Task, Schedulability


class RateMonotonic(SchedulingAlgorithmInterface):

    """
    A class that implements the Rate Monotonic (RM) scheduling algorithm. It provides:
    - `assign_priority`: Assigns priority to jobs based on their task's period.
    - `feasibility_interval`: Computes the feasibility interval for a given task set.
    - `analytical_test`: Performs an analytical test to determine the schedulability of a task set.
    """

    def assign_priority(self, jobs: List[Job]) -> Job:
        # for RM, the job with the shortest period has the highest priority
        return min(jobs, key=lambda job: (job.task.period, job.task.id, job.release_time))

    def feasibility_interval(self, taskset: TaskSet) -> int:
        # for RM, the feasibility interval is the same as for any FTP algorithm
        # this property comes from the fact that RM is optimal for FTP scheduling
        # we use our general FTP feasibility interval calculation
        ordered_tasks: List[Task] = sorted(taskset.tasks, key=lambda task: (task.period, task.id))
        return self._ftp_feasibility_interval(taskset, ordered_tasks)

    def analytical_test(self, taskset: TaskSet) -> Schedulability:
        # for RM, the analytical test is the same as for any FTP algorithm
        # we use our general FTP analytical test
        ordered_tasks: List[Task] = sorted(taskset.tasks, key=lambda task: (task.period, task.id))
        return self._ftp_analytical_test(taskset, ordered_tasks)

