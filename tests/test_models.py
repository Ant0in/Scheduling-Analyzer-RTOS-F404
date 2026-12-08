

import pytest

from src.models import Task


@pytest.mark.parametrize('row', [(-1,1,2,2),(0,0,2,2),(0,1,0,2),(0,1,2,0),(0,-1,2,2),(0,1,-1,2),(0,1,2,-1)])
def test_invalid_task(row):
    o,c,d,t = row
    with pytest.raises(ValueError):
        Task(offset=o,wcet=c,deadline=d,period=t)

@pytest.mark.parametrize('row', [(0,3,2,5),(0,6,8,5),(0,1,9,5)])
def test_valid_but_possibly_unschedulable(make_tasks,row):
    assert len(make_tasks(row).tasks)==1

@pytest.mark.parametrize('rows,sync,implicit,constrained', [
    ([(0,1,4,4)],True,True,True), ([(2,1,4,4)],False,True,True),
    ([(0,1,3,4)],True,False,True), ([(2,1,3,4)],False,False,True),
    ([(0,1,5,4)],True,False,False), ([(2,1,5,4)],False,False,False)])
def test_classification(make_tasks,rows,sync,implicit,constrained):
    ts=make_tasks(*rows)
    assert ts.synchronous == sync
    assert ts.implicit_deadline == implicit
    assert ts.constrained_deadline == constrained
    assert ts.arbitrary_deadline == (not constrained)

def test_properties(make_tasks):
    ts=make_tasks((2,1,4,4),(5,2,7,6))
    assert ts.hyperperiod==12
    assert ts.max_offset==5
    assert ts.max_deadline==7
    assert ts.utilization==pytest.approx(7/12)

@pytest.mark.parametrize('rows,expected', [([],0), ([(0,1,3,3),(0,1,5,5)],2), ([(0,3,6,6),(0,5,10,10)],30)])
def test_busy_period(make_tasks,rows,expected):
    assert make_tasks(*rows).busy_period==expected

@pytest.mark.parametrize('time,expected', [(0,0),(2,0),(3,2),(7,2),(8,4),(13,6)])
def test_demand_bound(make_tasks,time,expected):
    assert make_tasks((0,2,3,5)).demand_bound_function(time)==expected

