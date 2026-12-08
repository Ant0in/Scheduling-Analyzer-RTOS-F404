

from typing import List, Optional

from src.models import TaskSet, PartitioningOrder
from .interface import PartitioningAlgorithmInterface


class NextFit(PartitioningAlgorithmInterface):

    """A class that implements the Next Fit partitioning algorithm."""

    def partition(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> Optional[List[TaskSet]]:

        # just my opinion, but it really surprised me how stupid this algorithm is and how
        # easy it can be implemented. the core idea behind it is similar in my head to how my little sister
        # would try to put her toys in a box lol

        if processors <= 0:
            raise ValueError("Number of processors must be greater than 0.")

        if not self.necessary_condition(taskset, processors):
            return None

        processors_tasks: List[TaskSet] = [TaskSet([]) for _ in range(processors)]
        current_processor: int = 0

        for task in self.order_tasks(taskset, order):

            if processors_tasks[current_processor].utilization + task.utilization > 1:
                current_processor += 1  # go next processor

            if current_processor >= processors:
                return None  # no more processors available

            processors_tasks[current_processor].tasks.append(task)

        return processors_tasks

