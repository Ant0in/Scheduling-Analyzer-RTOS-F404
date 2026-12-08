

import pytest

from src.algorithms import RateMonotonic
from src.simulator.simulator import Simulator


@pytest.mark.parametrize('rows,end,ok,stop', [([],10,True,10), ([(0,2,2,4)],2,True,2), ([(0,3,2,4)],2,False,2), ([(5,1,2,3)],5,True,5), ([(5,1,2,3)],7,True,7), ([(0,2,3,5),(0,2,3,5)],10,False,3)])
def test_boundaries(algorithm,make_tasks,rows,end,ok,stop):
    r=Simulator(make_tasks(*rows),algorithm,end).simulate()
    assert r.schedulable==ok
    assert r.end_time==stop
    assert (r.missed_job is None)==ok

def test_preemption(make_tasks):
    r=Simulator(make_tasks((0,1,3,3),(0,2,5,5)),RateMonotonic(),10).simulate()
    timeline={t:int(e.job.task.id) for e in r.execution_history for t in range(e.start_time,e.end_time)}
    assert [timeline.get(t) for t in range(10)]==[0,1,1,0,None,1,0,1,None,0]

def test_overlapping_jobs(make_tasks):
    r=Simulator(make_tasks((0,3,6,6),(0,5,12,10)),RateMonotonic(),30).simulate()
    assert r.schedulable
    assert sorted(j.release_time for j in r.completed_jobs if j.task.id=="1")==[0,10,20]
    assert len(r.completed_jobs)==8

