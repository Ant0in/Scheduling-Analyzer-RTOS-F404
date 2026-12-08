

import sys
import argparse

from src.utils import TaskSetFactory
from src.cl_parser import CL_Parser
from src.models import TaskSet, SchedulabilityResult
from src.checker import SchedulabilityChecker


def main() -> int:

    args: argparse.Namespace = CL_Parser.parse_arguments()

    taskset: TaskSet = TaskSetFactory.from_file(args.task_file)
    checker: SchedulabilityChecker = SchedulabilityChecker(
        algorithm=CL_Parser.ALGORITHMS[args.a](),
        partitioner=CL_Parser.HEURISTICS[args.h]()
    )

    result: SchedulabilityResult = checker.check(taskset, args.m, CL_Parser.ORDERS[args.s])
    return result.exit_code


if __name__ == "__main__":
    r: int = main()
    print(f"Exit code: {r}")
    sys.exit(r)

