
from dataclasses import dataclass, field
from uuid import uuid4

from .task import Task


@dataclass(eq=False)
class Job:

    """
    A job is an instance of a task that needs to be scheduled. It has:
    - `task`: the task that this job is an instance of
    - `release_time`: the time at which the job is released
    - `absolute_deadline`: the time by which the job must be completed
    - `remaining_execution_time`: the time left for the job to complete
    """

    task: Task
    release_time: int
    absolute_deadline: int
    remaining_execution_time: int
    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        return f"Job [{self.id}]\n- Task: {self.task}\n- Release time: {self.release_time}\n- Absolute deadline: {self.absolute_deadline}\n- Remaining execution time: {self.remaining_execution_time}"
    
    def __hash__(self) -> int:
        return hash(self.id)

