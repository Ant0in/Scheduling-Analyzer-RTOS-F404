

from dataclasses import dataclass, field
from typing import List

from .processor_result import ProcessorResult


@dataclass
class SchedulabilityResult:

    schedulable: bool
    partitioning_successful: bool
    processor_results: List[ProcessorResult] = field(default_factory=list)

