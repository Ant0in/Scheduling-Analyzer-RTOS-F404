

from typing import List, Optional

from src.models import TaskSet, PartitioningOrder
from .interface import PartitioningAlgorithmInterface


class WorstFit(PartitioningAlgorithmInterface):

    """A class that implements the Worst Fit partitioning algorithm."""

    def partition(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> Optional[List[TaskSet]]:

        # copy of best fit but you are actually a delusional adult maybe idk
        # you put stuff where there's the most space left, and pray it works
        # literally a copy paste of the best fit algorithm, but with max instead of min, and a different comment (I know,
        # we're eating good tonight, arent we)

        if processors <= 0:
            raise ValueError("Number of processors must be greater than 0.")

        if not self.necessary_condition(taskset, processors):
            return None

        processors_tasks: List[TaskSet] = [TaskSet([]) for _ in range(processors)]

        for task in self.order_tasks(taskset, order):

            candidates: List[TaskSet] = [processor for processor in processors_tasks if processor.utilization + task.utilization <= 1]

            if not candidates:
                return None  # no more processors available

            # find the processor with the most remaining capacity after adding the task
            worst_fit_processor: TaskSet = max(candidates, key=lambda processor: processor.utilization + task.utilization)
            worst_fit_processor.tasks.append(task)

        return processors_tasks

