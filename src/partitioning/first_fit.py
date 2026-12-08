

from typing import List, Optional

from src.models import TaskSet, PartitioningOrder
from .interface import PartitioningAlgorithmInterface


class FirstFit(PartitioningAlgorithmInterface):

    """A class that implements the First Fit partitioning algorithm."""

    def partition(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> Optional[List[TaskSet]]:

        # this one is like the best fit but more stupid, you just put stuff in the first box that has enough space for it
        # I guess it's the lazy people algorithm or something

        if processors <= 0:
            raise ValueError("Number of processors must be greater than 0.")

        if not self.necessary_condition(taskset, processors):
            return None

        processors_tasks: List[TaskSet] = [TaskSet([]) for _ in range(processors)]

        for task in self.order_tasks(taskset, order):

            for processor in processors_tasks:
                # check if the task can be assigned to this processor (no more than 100% utilization)
                if processor.utilization + task.utilization <= 1:
                    processor.tasks.append(task)
                    break
            
            else:
                # this executes if the inner loop did not break
                # I figured i would mention it since it's a python trick and most are not familiar with it
                return None

        return processors_tasks

