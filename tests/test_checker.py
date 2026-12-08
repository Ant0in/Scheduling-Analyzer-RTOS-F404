

import pytest

from src.models import PartitioningOrder
from src.algorithms import EarliestDeadlineFirst
from src.partitioning import FirstFit
from src.checker import SchedulabilityChecker


@pytest.mark.parametrize('rows,cores,code,simulated', [
    ([(0,2,4,4),(0,1,4,4)],1,0,False),
    ([(0,2,3,5),(2,2,3,5)],1,0,True),
    ([(0,3,5,5)]*3,2,1,False),
    ([(0,2,3,5)]*2,1,3,False),
    ([(0,2,3,5),(1,2,2,5)],1,4,True),
    ([],3,0,False)])
def test_exit_codes(make_tasks,rows,cores,code,simulated):
    r=SchedulabilityChecker(EarliestDeadlineFirst(),FirstFit()).check(make_tasks(*rows),cores,PartitioningOrder.DECREASING)
    assert int(r.exit_code)==code
    assert any(p.simulated for p in r.processor_results)==simulated

