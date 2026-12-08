

from src.utils import TaskSetFactory, generate_jobs
from src.models import TaskSet, Task, FeasibilityInterval
from src.algorithms import EarliestDeadlineFirst, DeadlineMonotonic, RateMonotonic
from src.simulator.simulator import Simulator


def main(algorithms):

    taskset = TaskSet([
            Task(offset=0, wcet=3, deadline=4, period=5, id="A"),
            Task(offset=1, wcet=1, deadline=2, period=10, id="B"),
        ])
    
    interval = FeasibilityInterval(start=0, end=5)
    print()

    for algorithm in algorithms:
        simulator = Simulator(taskset, algorithm, interval)
        result = simulator.simulate()

        print(f"Algorithm: {algorithm.__class__.__name__}")
        print(f"Schedulable: {result.schedulable}")
        if not result.schedulable:
            print(f"Missed Job: {result.missed_job.id}")
            print(f"End Time: {result.end_time}")
        else:
            print(f"End Time: {result.end_time}")
            print(f"Completed Jobs: {[job.id for job in result.completed_jobs]}")
        print(f'Executed Jobs: {[e.job.id for e in result.execution_history]}')
        print()



if __name__ == "__main__":

    algorithms = [EarliestDeadlineFirst(), DeadlineMonotonic(), RateMonotonic()]
    main(algorithms)

    

