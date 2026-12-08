

import argparse
from typing import Dict
import sys

from src.models import PartitioningOrder
from src.algorithms import EarliestDeadlineFirst, RateMonotonic, DeadlineMonotonic, SchedulingAlgorithmInterface
from src.partitioning import FirstFit, BestFit, NextFit, WorstFit
from src.checker import SchedulabilityChecker


class CL_Parser:

    """
    A class that handles command-line argument parsing for the project.\n
    Provides `parse_arguments` method to parse command-line arguments and return them as a Namespace object.
    """

    USE_COLORS: bool = sys.stdout.isatty()  # check if the output is a terminal to decide on color usage

    COLORS: Dict[str, str] = {
        "RESET": "\033[0m" if USE_COLORS else "",
        "BOLD": "\033[1m" if USE_COLORS else "",
        "RED": "\033[91m" if USE_COLORS else "",
        "GREEN": "\033[92m" if USE_COLORS else "",
        "YELLOW": "\033[93m" if USE_COLORS else "",
        "BLUE": "\033[94m" if USE_COLORS else "",
        "MAGENTA": "\033[95m" if USE_COLORS else "",
        "CYAN": "\033[96m" if USE_COLORS else ""
    }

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
            prog='./main.py',
            description='Schedulability analysis tool for RTOS task sets using ' \
                'various scheduling algorithms and partitioning heuristics. Made for the INFO-F404 course @ ULB.',
            add_help=False,
            usage=(
                f"{CL_Parser.COLORS['BOLD']}%(prog)s{CL_Parser.COLORS['RESET']} "
                f"{CL_Parser.COLORS['CYAN']}<task_file>{CL_Parser.COLORS['RESET']} "
                f"{CL_Parser.COLORS['GREEN']}-a{CL_Parser.COLORS['RESET']} edf|rm|dm "
                f"[{CL_Parser.COLORS['GREEN']}-m{CL_Parser.COLORS['RESET']} <#cores>] "
                f"[{CL_Parser.COLORS['GREEN']}-h{CL_Parser.COLORS['RESET']} ff|bf|nf|wf] "
                f"[{CL_Parser.COLORS['GREEN']}-s{CL_Parser.COLORS['RESET']} du|iu] "
                f"[{CL_Parser.COLORS['GREEN']}--visualize{CL_Parser.COLORS['RESET']}] "
                f"[{CL_Parser.COLORS['GREEN']}--duration{CL_Parser.COLORS['RESET']} <time>] "
                f"[{CL_Parser.COLORS['GREEN']}--output{CL_Parser.COLORS['RESET']} <file>]"
            )
        )

        parser.add_argument('--help', action='help', help='Show this help message and exit.')
        parser.add_argument('--version', action='version', version='version 1.1')  # as if it was a real project lmao

        parser.add_argument('task_file', help='Path to the task set file. See README.md for the format.')
        parser.add_argument('-a', choices=CL_Parser.ALGORITHMS.keys(), required=True, help='Scheduling algorithm to use.')
        parser.add_argument('-m', type=CL_Parser._positive_int, default=1, help='Number of processors to use.')
        parser.add_argument('-h', choices=CL_Parser.HEURISTICS.keys(), default='ff', help='Partitioning heuristic to use.')
        parser.add_argument('-s', choices=CL_Parser.ORDERS.keys(), default='du', help='Partitioning order to use.')

        parser.add_argument('--visualize', action='store_true', help='Visualize the schedule if the task set is schedulable.')
        parser.add_argument('--duration', type=CL_Parser._positive_int, default=None, help='Duration for the visualization in time units. If not provided, it will use one hyperperiod.')
        parser.add_argument('--output', type=str, help='Path to save the visualization output. If not provided, the visualization will be displayed on screen.')

        return parser.parse_args()

