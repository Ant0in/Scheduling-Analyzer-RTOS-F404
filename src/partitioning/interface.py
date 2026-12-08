

from abc import ABC, abstractmethod
from typing import List, Optional

from src.models import Task, TaskSet, PartitioningOrder


class PartitioningAlgorithmInterface(ABC):

    """An abstract base class for partitioning algorithms."""

    @abstractmethod
    def partition(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> Optional[List[TaskSet]]:
        """Partitions the task set into a list of task sets, one for each processor."""
        pass

    def order_tasks(self, taskset: TaskSet, order: PartitioningOrder) -> List[Task]:
        """Orders the tasks in the task set according to the specified order."""
        return sorted(taskset.tasks, key=lambda task: task.utilization, reverse=(order == PartitioningOrder.DECREASING))

    def necessary_condition(self, taskset: TaskSet, processors: int) -> bool:
        """Checks if the task set can be partitioned onto the given number of processors."""
        return (taskset.utilization <= processors and all(task.utilization <= 1 for task in taskset.tasks))

