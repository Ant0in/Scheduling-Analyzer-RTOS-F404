

from enum import IntEnum


class ExitCode(IntEnum):

    """A class that represents the exit codes of the schedulability result. It has:
    - `SCHEDULABLE`: The task set is schedulable. **ID is 0.**
    - `PARTITIONING_FAILED`: The partitioning algorithm failed to find a valid partitioning. **ID is 1.**
    - `UNSUPPORTED`: The scheduling algorithm is not supported. **ID is 2.**
    - `ANALYTICALLY_UNSCHEDULABLE`: The task set is analytically unschedulable. **ID is 3.**
    - `SIMULATION_UNSCHEDULABLE`: The task set is simulation unschedulable. **ID is 4.**
    """

    SCHEDULABLE = 0
    PARTITIONING_FAILED = 1
    UNSUPPORTED = 2
    ANALYTICALLY_UNSCHEDULABLE = 3
    SIMULATION_UNSCHEDULABLE = 4

