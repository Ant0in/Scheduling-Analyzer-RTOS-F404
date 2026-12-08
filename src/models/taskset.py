
from dataclasses import dataclass, field
from typing import List
from uuid import uuid4
from math import lcm

from .task import Task


@dataclass
class TaskSet:

    """
    A task set is a collection of tasks that need to be scheduled. It has:
    - A list of tasks
    - A set of properties that describe the characteristics of the task set
    """

    tasks: List[Task]
    id: str = field(default_factory=lambda: str(uuid4()))

    def demand_bound_function(self, t: int) -> int:
        """Returns the demand bound function of the task set at time t."""
        return sum(task.demand_bound_function(t) for task in self.tasks)

    @property
    def utilization(self) -> float:
        """Returns the total utilization of the task set."""
        return sum(task.utilization for task in self.tasks)

    @property
    def hyperperiod(self) -> int:
        """Returns the hyperperiod of the task set."""
        # we use lcm, same as in the course syllabus
        return lcm(*(task.period for task in self.tasks))

    @property
    def max_offset(self) -> int:
        """Returns the maximum offset of the task set."""
        return max((task.offset for task in self.tasks), default=0)

    @property
    def max_deadline(self) -> int:
        """Returns the maximum deadline of the task set."""
        return max((task.deadline for task in self.tasks), default=0)

    @property
    def busy_period(self) -> int:

        """Returns the busy period of the task set."""

        if not self.synchronous:
            raise ValueError("Busy period is only defined for synchronous task sets.")

        return self.compute_busy_period(self.tasks)

    @property
    def synchronous(self) -> bool:
        """Returns True if the task set is synchronous."""
        # in particular, this means that all tasks have an offset of 0
        return all(task.offset == 0 for task in self.tasks)

    @property
    def asynchronous(self) -> bool:
        """Returns True if the task set is asynchronous."""
        # that's not very useful but I could see myself using it at some point
        return not self.synchronous

    @property
    def implicit_deadline(self) -> bool:
        """Returns True if the task set has implicit deadlines."""
        # in particular, this means that all tasks have a deadline equal to their period
        return all(task.deadline == task.period for task in self.tasks)

    @property
    def constrained_deadline(self) -> bool:
        """Returns True if the task set has constrained deadlines."""
        # in particular, this means that all tasks have a deadline less than or equal to their period
        return all(task.deadline <= task.period for task in self.tasks)

    @property
    def arbitrary_deadline(self) -> bool:
        """Returns True if the task set has arbitrary deadlines."""
        # in particular, this means it's not constrained
        return not self.constrained_deadline

    @staticmethod
    def compute_busy_period(tasks: List[Task]) -> int:

        """Computes the busy period of a set of tasks."""

        if not tasks:
            return 0

        if sum(task.utilization for task in tasks) > 1:
            raise ValueError("Busy period is only defined for task sets with utilization < 1.")

        length: int = sum(task.wcet for task in tasks)
        hyperperiod: int = lcm(*(task.period for task in tasks))

        while True:

            next_length: int = sum(((length + task.period - 1) // task.period) * task.wcet for task in tasks)

            if next_length > hyperperiod:
                raise RuntimeError("Busy period exceeds hyperperiod, which should not happen for task sets with utilization < 1.")

            if next_length == length:
                return length

            length = next_length

    def __repr__(self) -> str:

        # hacky __repr__ for my convenience, might rework later
        # edit: reworked it, still ugly but more informative

        return f'@ TaskSet [{self.id}] with {len(self.tasks)} tasks\n@ {"Asynchronous" if self.asynchronous else "Synchronous"}\n' \
        f'@ {"Implicit" if self.implicit_deadline else "Constrained" if self.constrained_deadline else "Arbitrary"} deadlines\n' \
        f'==========================\n' \
        f'{"".join([f"- {task}\n" for task in self.tasks])}'

    def __hash__(self) -> int:
        return hash(self.id)

