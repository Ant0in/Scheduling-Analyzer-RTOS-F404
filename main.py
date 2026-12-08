

from src.utils import TaskSetFactory, generate_jobs
from src.models import TaskSet, Task, FeasibilityInterval, Schedulability
from src.algorithms import EarliestDeadlineFirst, DeadlineMonotonic, RateMonotonic
from src.simulator.simulator import Simulator




if __name__ == "__main__":

    taskset1 = TaskSet([
        Task(offset=0, wcet=1, deadline=3, period=3),
        Task(offset=0, wcet=1, deadline=5, period=5)
    ])

    taskset2 = TaskSet([
        Task(offset=1, wcet=1, deadline=3, period=3),
        Task(offset=2, wcet=1, deadline=5, period=5)
    ])

    taskset3 = TaskSet([
        Task(offset=1, wcet=1, deadline=3, period=3),
        Task(offset=2, wcet=1, deadline=7, period=5)
    ])

    rm = RateMonotonic()
    dm = DeadlineMonotonic()
    edf = EarliestDeadlineFirst()

    assert rm.feasibility_interval(taskset1) == 2
    assert dm.feasibility_interval(taskset1) == 2
    assert edf.feasibility_interval(taskset1) == 2

    assert rm.feasibility_interval(taskset2) == 17
    assert dm.feasibility_interval(taskset2) == 17
    assert edf.feasibility_interval(taskset2) == 32

    assert rm.feasibility_interval(taskset3) == 122
    assert dm.feasibility_interval(taskset3) == 122
    assert edf.feasibility_interval(taskset3) == 32
    

