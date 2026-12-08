
from .first_fit import FirstFit
from .next_fit import NextFit
from .best_fit import BestFit
from .worst_fit import WorstFit
from .interface import PartitioningAlgorithmInterface

from typing import List


# This file is used to create a partitioning package. It shouldn't be imported as a standalone module, but rather as a package.
# It contains the partitioning algorithms used in this project.

__all__: List[str] = [

    "FirstFit",
    "NextFit",
    "BestFit",  # <------- my favorite one
    "WorstFit",
    "PartitioningAlgorithmInterface",

]

