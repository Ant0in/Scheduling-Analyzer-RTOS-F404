

from src.utils import TaskSetFactory
from src.models import TaskSet, Task


if __name__ == "__main__":
    # example usage of the TaskSetFactory
    taskset: TaskSet = TaskSetFactory.from_file("./tests/asynchronous/implicit/taskset-0")
    print(taskset)