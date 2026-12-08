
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

    def __repr__(self) -> str:
        return f"Task [{self.id}] {self.offset};{self.wcet};{self.deadline};{self.period}"

    @classmethod
    def from_string(cls, task_str: str) -> "Task":
        """The string representation of a task is: `offset;wcet;deadline;period`."""
        # I made this for convenience, will be used by utils at some point
        offset, wcet, deadline, period = map(int, task_str.split(";"))
        return cls(offset, wcet, deadline, period)

    def __hash__(self) -> int:
        return hash(self.id)

