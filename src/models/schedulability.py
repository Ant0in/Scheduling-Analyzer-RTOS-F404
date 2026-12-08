

from enum import Enum, auto


class Schedulability(Enum):
    
    """An enumeration of the possible schedulability states."""

    SCHEDULABLE = auto()
    UNSCHEDULABLE = auto()
    UNKNOWN = auto()

