

import pytest

from src.models import PartitioningOrder
from src.partitioning import FirstFit, NextFit, BestFit, WorstFit


@pytest.fixture(params=[FirstFit,NextFit,BestFit,WorstFit])
def partitioner(request): return request.param()

@pytest.mark.parametrize('order',list(PartitioningOrder))
def test_partition(partitioner,order,make_tasks):
    ts=make_tasks(*[(0,c,10,10) for c in [6,5,4,3,2,1]])
    original=list(ts.tasks)
    bins=partitioner.partition(ts,3,order)
    assert bins is not None and len(bins)==3
    assert all(b.utilization<=1+1e-12 for b in bins)
    assert sorted(t.id for b in bins for t in b.tasks)==[str(i) for i in range(6)]
    assert ts.tasks==original

@pytest.mark.parametrize('order',list(PartitioningOrder))
@pytest.mark.parametrize('rows,cores', [([(0,6,10,10)]*3,2), ([(0,11,20,10)],3), ([(0,8,10,10)]*3,2)])
def test_failure(partitioner,order,make_tasks,rows,cores):
    assert partitioner.partition(make_tasks(*rows),cores,order) is None

@pytest.mark.parametrize('cores',[0,-1])
def test_invalid_cores(partitioner,make_tasks,cores):
    with pytest.raises(ValueError): partitioner.partition(make_tasks(),cores,PartitioningOrder.DECREASING)

def test_empty(partitioner,make_tasks):
    bins=partitioner.partition(make_tasks(),3,PartitioningOrder.DECREASING)
    assert len(bins)==3 and all(not b.tasks for b in bins)

