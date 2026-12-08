
from typing import List, Union
from pathlib import Path

from src.models import TaskSet, Task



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

