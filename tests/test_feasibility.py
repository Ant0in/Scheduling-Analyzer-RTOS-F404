

import pytest

from src.algorithms import RateMonotonic, DeadlineMonotonic, EarliestDeadlineFirst


@pytest.mark.parametrize('rows,end', [([],0), ([(0,1,3,3),(0,1,5,5)],2), ([(0,3,6,6),(0,5,12,10)],30)])
def test_synchronous(algorithm,make_tasks,rows,end):
    assert algorithm.feasibility_interval(make_tasks(*rows))==end

@pytest.mark.parametrize('cls,end', [(RateMonotonic,17),(DeadlineMonotonic,17),(EarliestDeadlineFirst,32)])
def test_async_constrained(make_tasks,cls,end):
    assert cls().feasibility_interval(make_tasks((1,1,3,3),(2,1,5,5)))==end

def test_async_arbitrary(algorithm,make_tasks):
    assert algorithm.feasibility_interval(make_tasks((1,1,3,3),(2,1,7,5)))==32

