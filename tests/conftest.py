

import pytest

from src.models import Task, TaskSet
from src.algorithms import RateMonotonic, DeadlineMonotonic, EarliestDeadlineFirst


@pytest.fixture
def make_tasks() -> callable:

    # so i *could* have used the project provided test files for this. But it was easier to find examples with expected results.
    # i just think testcase without expected results are pointless. but what do i know? im a horrible dev lol.
    def build(*rows):
        return TaskSet([Task(offset=o, wcet=c, deadline=d, period=t, id=str(i)) for i, (o,c,d,t) in enumerate(rows)])
    
    return build

# just in case i need to test all algorithms with the same testcases, this fixture will provide them.
@pytest.fixture(params=[RateMonotonic, DeadlineMonotonic, EarliestDeadlineFirst])
def algorithm(request):
    return request.param()

