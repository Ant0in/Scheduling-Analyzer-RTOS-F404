

from src.utils import TaskSetFactory, generate_jobs
from src.models import TaskSet, Task, FeasibilityInterval, Schedulability, PartitioningOrder
from src.algorithms import EarliestDeadlineFirst, DeadlineMonotonic, RateMonotonic
from src.simulator.simulator import Simulator
from src.partitioning import FirstFit, NextFit, BestFit, WorstFit




if __name__ == "__main__":

    taskset = TaskSet([
        Task(offset=0, wcet=6, deadline=10, period=10),
        Task(offset=0, wcet=6, deadline=10, period=10),
        Task(offset=0, wcet=6, deadline=10, period=10)
    ])

    algorithms = [
        FirstFit(),
        NextFit(),
        BestFit(),
        WorstFit()
    ]

    for algorithm in algorithms:

        for order in PartitioningOrder:

            assert algorithm.partition(taskset, 2, order) is None
            assert algorithm.partition(taskset, 3, order) is not None
    

