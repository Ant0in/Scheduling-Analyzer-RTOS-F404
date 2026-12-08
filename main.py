

import sys
import argparse
from typing import List, Optional

from src.utils import TaskSetFactory
from src.cl_parser import CL_Parser
from src.models import TaskSet, SchedulabilityResult, SimulationResult
from src.checker import SchedulabilityChecker
from src.algorithms import SchedulingAlgorithmInterface
from src.visualizer import ScheduleVisualizer
from src.simulator import Simulator


def visualize(result: SchedulabilityResult, algorithm: SchedulingAlgorithmInterface,
              duration: Optional[int] = None, output: Optional[str] = None) -> None:

    # no partitioning was successful, so we can't visualize anything (obviously)
    if not result.partitioning_successful:
        return

    tasksets: List[TaskSet] = [processor.taskset for processor in result.processor_results]

    if duration is None:
        duration = min(100, max(taskset.max_offset + taskset.hyperperiod for taskset in tasksets))

    results: List[SimulationResult] = [Simulator(taskset=taskset, algorithm=algorithm, end=duration).simulate() for taskset in tasksets]
    ScheduleVisualizer.plot(tasksets, results, output)

def main() -> int:

    args: argparse.Namespace = CL_Parser.parse_arguments()

    taskset: TaskSet = TaskSetFactory.from_file(args.task_file)
    checker: SchedulabilityChecker = SchedulabilityChecker(
        algorithm=CL_Parser.ALGORITHMS[args.a](),
        partitioner=CL_Parser.HEURISTICS[args.h]()
    )

    result: SchedulabilityResult = checker.check(taskset, args.m, CL_Parser.ORDERS[args.s])

    if args.visualize:
        visualize(result, CL_Parser.ALGORITHMS[args.a](), args.duration, args.output)

    return result.exit_code


if __name__ == "__main__":
    sys.exit(main())

