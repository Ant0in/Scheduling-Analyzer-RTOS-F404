

import pytest

from src.models import Schedulability, Job
from src.algorithms import RateMonotonic, DeadlineMonotonic, EarliestDeadlineFirst


@pytest.mark.parametrize('rows,expected', [([],True), ([(0,1,4,4)],True), ([(0,2,4,4),(0,2,4,4)],True), ([(0,3,4,4),(0,2,4,4)],False), ([(0,3,2,5)],False), ([(0,2,3,5),(0,2,3,5)],False), ([(0,1,3,5),(0,1,4,7)],True), ([(0,1,8,5),(0,1,9,7)],True)])
def test_analytical(algorithm,make_tasks,rows,expected):
    assert algorithm.analytical_test(make_tasks(*rows)) == (Schedulability.SCHEDULABLE if expected else Schedulability.UNSCHEDULABLE)

@pytest.mark.parametrize('deadline,expected', [(11,Schedulability.UNSCHEDULABLE),(12,Schedulability.SCHEDULABLE)])
def test_arbitrary_rta(make_tasks,deadline,expected):
    assert RateMonotonic().analytical_test(make_tasks((0,3,6,6),(0,5,deadline,10)))==expected

@pytest.mark.parametrize('cls,winner', [(RateMonotonic,0),(DeadlineMonotonic,1),(EarliestDeadlineFirst,1)])
def test_priority(make_tasks,cls,winner):
    ts=make_tasks((0,1,8,4),(0,1,3,6))
    jobs=[Job(task=t,release_time=0,absolute_deadline=t.deadline,remaining_execution_time=t.wcet) for t in ts.tasks]
    assert cls().assign_priority(jobs).task.id==str(winner)

def test_tie_break(algorithm,make_tasks):
    ts=make_tasks((0,1,4,4),(0,1,4,4))
    jobs=[Job(task=t,release_time=0,absolute_deadline=4,remaining_execution_time=1) for t in reversed(ts.tasks)]
    assert algorithm.assign_priority(jobs).task.id == algorithm.assign_priority(list(jobs)).task.id
    assert algorithm.assign_priority(jobs) in jobs

