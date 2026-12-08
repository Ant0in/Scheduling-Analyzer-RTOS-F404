

import argparse
from typing import Dict

from src.models import PartitioningOrder
from src.algorithms import EarliestDeadlineFirst, RateMonotonic, DeadlineMonotonic, SchedulingAlgorithmInterface
from src.partitioning import FirstFit, BestFit, NextFit, WorstFit
from src.checker import SchedulabilityChecker


class CL_Parser:

    ALGORITHMS: Dict[str, SchedulingAlgorithmInterface] = {
        'edf': EarliestDeadlineFirst,
        'rm': RateMonotonic,
        'dm': DeadlineMonotonic,
    }

    HEURISTICS: Dict[str, SchedulabilityChecker] = {
        'ff': FirstFit,
        'bf': BestFit,
        'nf': NextFit,
        'wf': WorstFit,
    }

    ORDERS: Dict[str, PartitioningOrder] = {
        'du': PartitioningOrder.DECREASING,
        'iu': PartitioningOrder.INCREASING,
    }

    @staticmethod
    def _positive_int(v: str) -> int:
        number: int = int(v)
        if number <= 0:
            raise argparse.ArgumentTypeError(f"Expected a positive integer, got {v}.")
        return number

    @staticmethod
    def parse_arguments() -> argparse.Namespace:

        parser: argparse.ArgumentParser = argparse.ArgumentParser(
            prog='RTOS-Scheduler-Project',
            description='...',
            add_help=False
        )

        parser.add_argument('--help', action='help')
        parser.add_argument('--version', action='version', version='1.0')

        parser.add_argument('task_file', help='Path to the task set file. See README.md for the format.')
        parser.add_argument('-a', choices=CL_Parser.ALGORITHMS.keys(), required=True, help='Scheduling algorithm to use.')
        parser.add_argument('-m', type=CL_Parser._positive_int, default=1, help='Number of processors to use.')
        parser.add_argument('-h', choices=CL_Parser.HEURISTICS.keys(), default='ff', help='Partitioning heuristic to use.')
        parser.add_argument('-s', choices=CL_Parser.ORDERS.keys(), default='du', help='Partitioning order to use.')

        return parser.parse_args()

