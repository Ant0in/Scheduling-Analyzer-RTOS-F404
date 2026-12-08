
from dataclasses import dataclass, field
from typing import List
from uuid import uuid4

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
    def constraint_deadline(self) -> bool:
        """Returns True if the task set has constrained deadlines."""
        # in particular, this means that all tasks have a deadline less than or equal to their period
        return all(task.deadline <= task.period for task in self.tasks)

    @property
    def arbitrary_deadline(self) -> bool:
        """Returns True if the task set has arbitrary deadlines."""
        # in particular, this means that all tasks have a deadline greater than their period
        return all(task.deadline > task.period for task in self.tasks)

    def __repr__(self) -> str:

        # hacky __repr__ for my convenience, might rework later
        # edit: reworked it, still ugly but more informative

        return f'@ TaskSet [{self.id}] with {len(self.tasks)} tasks\n@ {"Asynchronous" if self.asynchronous else "Synchronous"}\n' \
        f'@ {"Implicit" if self.implicit_deadline else "Constrained" if self.constraint_deadline else "Arbitrary"} deadlines\n' \
        f'==========================\n' \
        f'{"".join([f"- {task}\n" for task in self.tasks])}'

    def __hash__(self) -> int:
        return hash(self.id)

