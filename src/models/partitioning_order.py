

from enum import Enum, auto


class PartitioningOrder(Enum):

    """
    An enumeration that represents the order in which tasks can be partitioned. It has two values:
    - `INCREASING`: The tasks are partitioned in increasing order of their periods.
    - `DECREASING`: The tasks are partitioned in decreasing order of their periods.
    """

    INCREASING = auto()
    DECREASING = auto()

