

from dataclasses import dataclass, field
from typing import List

from .processor_result import ProcessorResult
from .exit_code import ExitCode
from .schedulability import Schedulability


@dataclass
class SchedulabilityResult:

    schedulable: bool
    partitioning_successful: bool
    processor_results: List[ProcessorResult] = field(default_factory=list)

    @property
    def exit_code(self) -> ExitCode:

        """Returns the exit code of the schedulability result, according to the PDF of the project."""

        if not self.partitioning_successful:
            return ExitCode.PARTITIONING_FAILED

        if self.schedulable:
            return ExitCode.SCHEDULABLE

        if any(result.analytical_result == Schedulability.UNSCHEDULABLE for result in self.processor_results):
            return ExitCode.ANALYTICALLY_UNSCHEDULABLE

        # reach here means we had to launch a simulation, and it failed
        return ExitCode.SIMULATION_UNSCHEDULABLE
        
