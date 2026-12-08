
from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Task:

    """
    A task is a unit of work that needs to be scheduled. It has:
    - `offset`: the time at which the task is released
    - `wcet`: the worst-case execution time of the task
    - `deadline`: the time by which the task must be completed
    - `period`: the time between two consecutive releases of the task
    """

    offset: int
    wcet: int
    deadline: int
    period: int
    id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:

        # post init is called after the dataclass is initialized, we can use it to validate the values of the attributes
        # we want to make sure that the offset is non-negative, wcet is positive, deadline is positive, and period is positive

        if self.offset < 0:
            raise ValueError("Offset must be non-negative.")

        if self.wcet <= 0:
            raise ValueError("WCET must be positive.")

        if self.deadline <= 0:
            raise ValueError("Deadline must be positive.")

        if self.period <= 0:
            raise ValueError("Period must be positive.")

    @property
    def utilization(self) -> float:
        """Returns the utilization of the task."""
        return self.wcet / self.period

    def demand_bound_function(self, t: int) -> int:
        """Returns the demand bound function of the task at time t."""
        return max(0, (t - self.deadline) // self.period + 1) * self.wcet

    @classmethod
    def from_string(cls, task_str: str) -> "Task":

        """The string representation of a task is: `offset;wcet;deadline;period` `id` can be provided as the last element."""
        # I made this for convenience, will be used by utils at some point

        if not task_str:
            raise ValueError("Task string cannot be empty.")

        parts: list[str] = task_str.split(";")

        if len(parts) == 4:
            offset, wcet, deadline, period = map(int, parts)
            return cls(offset, wcet, deadline, period)
        elif len(parts) == 5:
            offset, wcet, deadline, period, id = parts
            return cls(int(offset), int(wcet), int(deadline), int(period), id)
        else:
            raise ValueError("Task string must have 4 or 5 elements.")

    @classmethod
    def from_tuple(cls, task_tuple: tuple) -> "Task":
        
        """The tuple representation of a task is: `(offset, wcet, deadline, period)`. ID can be provided as well"""

        if len(task_tuple) == 4:
            offset, wcet, deadline, period = task_tuple
            return cls(offset, wcet, deadline, period)
        elif len(task_tuple) == 5:
            offset, wcet, deadline, period, id = task_tuple
            return cls(offset, wcet, deadline, period, id)
        else:
            raise ValueError("Task tuple must have 4 or 5 elements.")

    def __repr__(self) -> str:
        return f"Task [{self.id}] {self.offset};{self.wcet};{self.deadline};{self.period}"

    def __hash__(self) -> int:
        return hash(self.id)

