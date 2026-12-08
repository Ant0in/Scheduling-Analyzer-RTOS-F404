
from typing import List, Union
from pathlib import Path
from collections.abc import Iterator

from src.models import TaskSet, Task, Job


class TaskSetFactory:

    @staticmethod
    def from_file(fp: Union[str, Path]) -> TaskSet:

        """
        Creates a TaskSet from a file. The file should contain one task per line, in the format: `offset;wcet;deadline;period`.\n
        You can use `#` to comment a line, it will be ignored. Empty lines are also ignored.
        """

        tasks: List[Task] = []

        fp: Path = Path(fp)
        assert fp.exists(), f"File {fp} does not exist."
        assert fp.is_file(), f"File {fp} is not a file."

        with open(fp, "r") as f:
            for line in f:
                line: str = line.strip()
                if not line or line.startswith("#"):  # i added a comment feature, might be useful
                    continue
                task: Task = Task.from_string(line)
                tasks.append(task)

        return TaskSet(tasks)


def generate_jobs(taskset: TaskSet, start: int, end: int) -> Iterator[Job]:

    """Generates jobs for a given task set within a specified time interval."""

    # interval is [start, end), so we generate jobs for each task in the taskset that are released in this interval

    for task in taskset.tasks:

        k: int = max(0, (start - task.offset + task.period - 1) // task.period)

        while True:

            release_time: int = task.offset + k * task.period
            if release_time >= end:
                break

            yield Job(
                task=task,
                release_time=release_time,
                absolute_deadline=release_time + task.deadline,
                remaining_execution_time=task.wcet,
                id=f"{task.id}-{k}"
            )

            k += 1

