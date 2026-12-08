

from typing import List, Optional

from src.models import TaskSet, PartitioningOrder
from .interface import PartitioningAlgorithmInterface


class BestFit(PartitioningAlgorithmInterface):

    """A class that implements the Best Fit partitioning algorithm."""

    def partition(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> Optional[List[TaskSet]]:

        # this one is also a bit stupid, but it looks something like most adults would do (if they had to put toys in a box,
        # granted they have some (I do!)), so I guess it makes sense. you just put stuff where there's the least amount of space left
        # to get the "best fit" feels so/

        if processors <= 0:
            raise ValueError("Number of processors must be greater than 0.")

        if not self.necessary_condition(taskset, processors):
            return None

        processors_tasks: List[TaskSet] = [TaskSet([]) for _ in range(processors)]

        for task in self.order_tasks(taskset, order):

            candidates: List[TaskSet] = [processor for processor in processors_tasks if processor.utilization + task.utilization <= 1]

            if not candidates:
                return None  # no more processors available

            # find the processor with the least remaining capacity after adding the task
            best_fit_processor: TaskSet = min(candidates, key=lambda processor: processor.utilization + task.utilization)
            best_fit_processor.tasks.append(task)

        return processors_tasks

