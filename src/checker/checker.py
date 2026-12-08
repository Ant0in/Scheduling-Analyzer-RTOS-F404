

from typing import List, Optional

from src.models import TaskSet, Schedulability, PartitioningOrder, ProcessorResult, SchedulabilityResult, SimulationResult
from src.algorithms import SchedulingAlgorithmInterface
from src.partitioning import PartitioningAlgorithmInterface
from src.simulator.simulator import Simulator


class SchedulabilityChecker:

    """
    A class that checks the schedulability of a task set on a given number of processors
    using a specified scheduling algorithm and partitioning algorithm.\n
    Use `check` method to check the schedulability of a task set.
    """

    def __init__(self, algorithm: SchedulingAlgorithmInterface, partitioner: PartitioningAlgorithmInterface) -> None:
        self.algorithm: SchedulingAlgorithmInterface = algorithm
        self.partitioner: PartitioningAlgorithmInterface = partitioner

    def _check_processor(self, taskset: TaskSet) -> ProcessorResult:

        # first try to check if the taskset is schedulable analytically
        schedulability: Schedulability = self.algorithm.analytical_test(taskset)
        schedulable: Optional[bool] = None

        if schedulability == Schedulability.SCHEDULABLE:
            schedulable = True

        elif schedulability == Schedulability.UNSCHEDULABLE:
            schedulable = False

        return ProcessorResult(
            taskset=taskset,
            analytical_result=schedulability,
            schedulable=schedulable
        )

    def _simulate_processor(self, processor: ProcessorResult) -> None:

        # we need to simulate the taskset to check if it is schedulable
        end: int = self.algorithm.feasibility_interval(processor.taskset)
        simulator: Simulator = Simulator(processor.taskset, self.algorithm, end)
        results: SimulationResult = simulator.simulate()

        # update
        processor.simulation_result = results
        processor.schedulable = results.schedulable

    def check(self, taskset: TaskSet, processors: int, order: PartitioningOrder) -> SchedulabilityResult:

        """
        Checks the schedulability of a task set on a given number of processors using the specified scheduling
        algorithm and partitioning algorithm. Returns a `SchedulabilityResult` object containing the results of the check.
        """

        # first we need to partition the taskset yaaay
        processors_tasks: Optional[List[TaskSet]] = self.partitioner.partition(taskset, processors, order)

        # partition couldnt do it :( so we can return unschedulable and unpartitionable
        if processors_tasks is None:
            return SchedulabilityResult(
                schedulable=False,
                partitioning_successful=False
            )

        # now we need to check each processor's taskset for schedulability
        processor_results: List[ProcessorResult] = [
            self._check_processor(pt) for pt in processors_tasks
        ]

        # if a processor is unschedulable analytically, we dont need to simulate
        if any(pr.schedulable is False for pr in processor_results):
            return SchedulabilityResult(
                schedulable=False,
                partitioning_successful=True,
                processor_results=processor_results
            )

        # simulate each processor's taskset to check for schedulability
        for pr in processor_results:

            if pr.schedulable is None:
                self._simulate_processor(pr)

            # if a processor is unschedulable after simulation, we can return unschedulable
            if pr.schedulable is False:
                break

        return SchedulabilityResult(
            schedulable=all(pr.schedulable for pr in processor_results),
            partitioning_successful=True,
            processor_results=processor_results
        )

