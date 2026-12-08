
from abc import ABC, abstractmethod
from typing import List, Set

from src.models import Job, TaskSet, Task, Schedulability


class SchedulingAlgorithmInterface(ABC):
    
    """An abstract base class for scheduling algorithms."""

    @abstractmethod
    def assign_priority(self, jobs: List[Job]) -> Job:
        pass

    @abstractmethod
    def feasibility_interval(self, taskset: TaskSet) -> int:
        pass

    @abstractmethod
    def analytical_test(self, taskset: TaskSet) -> Schedulability:
        pass

    def necessary_condition(self, taskset: TaskSet) -> bool:
        # this is a necessary condition for schedulability, but not sufficient
        # in particular, checks if utilization is less than or equal to 1
        # and if all tasks have a wcet less than or equal to their deadline (or else they can never be scheduled)
        return (taskset.utilization <= 1) and all(task.wcet <= task.deadline for task in taskset.tasks)

    def ftp_feasibility_interval(self, taskset: TaskSet, ordered_tasks: List[Task]) -> int:

        # no task means a feasibility interval of 0
        if not ordered_tasks:
            return 0

        # for synchronous task sets, the feasibility interval is the busy period
        if taskset.synchronous:
            return taskset.busy_period

        # for asynchronous constrained deadline task sets, compute the start of the periodic schedule
        if taskset.constrained_deadline:

            start: int = ordered_tasks[0].offset

            for task in ordered_tasks[1:]:
                k: int = max(0, (start - task.offset + task.period - 1) // task.period)
                start = task.offset + k * task.period

            return start + taskset.hyperperiod

        # for asynchronous arbitrary deadline task sets, i use the configuration bound,
        # which is the maximum offset plus the number of configurations times the hyperperiod
        return self.configuration_feasibility_interval(taskset)

    def response_time_analysis(self, ordered_tasks: List[Task]) -> bool:

        if sum(task.utilization for task in ordered_tasks) > 1:
            return False

        for i, task in enumerate(ordered_tasks):

            higher_priority_tasks: List[Task] = ordered_tasks[:i]

            # for constrained deadlines, only the first job needs to be considered
            if task.deadline <= task.period:
                number_of_jobs: int = 1

            # for arbitrary deadlines, we consider all jobs released during the level i busy period
            else:
                busy_period: int = TaskSet.compute_busy_period(ordered_tasks[:i + 1])
                number_of_jobs: int = (busy_period + task.period - 1) // task.period

            for q in range(number_of_jobs):

                release_time: int = q * task.period
                execution_time: int =  (q + 1) * task.wcet
                completion_time: int = execution_time

                while True:

                    if completion_time - release_time > task.deadline:
                        return False

                    next_completion_time: int = execution_time + sum(
                        ((completion_time + hp.period - 1) // hp.period) * hp.wcet
                        for hp in higher_priority_tasks
                    )

                    if next_completion_time == completion_time:
                        break

                    completion_time = next_completion_time

        return True

    def processor_demand_analysis(self, taskset: TaskSet) -> bool:

        if taskset.utilization > 1:
            return False

        if taskset.constrained_deadline:
            end: int = taskset.hyperperiod
        else:
            end: int = taskset.max_deadline + taskset.hyperperiod

        # generate all relevant deadline instants
        deadlines: Set[int] = set()

        for task in taskset.tasks:
            deadlines.update(range(task.deadline, end + 1, task.period))

        # check if demand can be satisfied
        for deadline in sorted(deadlines):

            if taskset.demand_bound_function(deadline) > deadline:
                return False

        return True

    def ftp_analytical_test(self, taskset: TaskSet, ordered_tasks: List[Task]) -> Schedulability:

        # if necessary is not satisfied, unschedulable
        if not self.necessary_condition(taskset):
            return Schedulability.UNSCHEDULABLE

        # no tasks, schedulable
        if not ordered_tasks:
            return Schedulability.SCHEDULABLE

        # if the task set has implicit deadlines, we can use the liu / layland bound
        if taskset.implicit_deadline:

            n: int = len(ordered_tasks)
            bound: float = n * (2 ** (1 / n) - 1)

            # in particular, this is sufficient but not necessary
            if taskset.utilization <= bound:
                return Schedulability.SCHEDULABLE

        # response time analysis can be applied to all deadline types
        if self.response_time_analysis(ordered_tasks):
            return Schedulability.SCHEDULABLE

        # response time analysis failed, but if the task set is synchronous, it is unschedulable
        if taskset.synchronous:
            return Schedulability.UNSCHEDULABLE

        # if we reach this point, we have an asynchronous task set with arbitrary deadlines, and we dont know (or maybe we do,
        # but I personally don't know lol) - I read that response time was only sufficient and not necessary for async sooo...
        return Schedulability.UNKNOWN

    def configuration_feasibility_interval(self, taskset: TaskSet) -> int:

        configurations: int = 1

        for task in taskset.tasks:

            number_of_jobs: int = (task.deadline + task.period - 1) // task.period
            configurations *= (task.wcet + 1) ** number_of_jobs

        return taskset.max_offset + configurations * taskset.hyperperiod

