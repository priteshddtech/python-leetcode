"""Aggregate all LeetCode problem definitions."""

from .arrays_and_hashing import PROBLEMS as ARRAYS
from .two_pointers import PROBLEMS as TWO_POINTERS
from .sliding_window import PROBLEMS as SLIDING_WINDOW
from .stack import PROBLEMS as STACK
from .binary_search import PROBLEMS as BINARY_SEARCH
from .linked_list import PROBLEMS as LINKED_LIST
from .trees import PROBLEMS as TREES
from .tries import PROBLEMS as TRIES
from .heap import PROBLEMS as HEAP
from .backtracking import PROBLEMS as BACKTRACKING
from .graphs import PROBLEMS as GRAPHS
from .dp_1d import PROBLEMS as DP_1D
from .dp_2d import PROBLEMS as DP_2D
from .greedy import PROBLEMS as GREEDY
from .intervals import PROBLEMS as INTERVALS
from .math_geometry import PROBLEMS as MATH
from .bit_manipulation import PROBLEMS as BIT

ALL_PROBLEMS = (
    ARRAYS
    + TWO_POINTERS
    + SLIDING_WINDOW
    + STACK
    + BINARY_SEARCH
    + LINKED_LIST
    + TREES
    + TRIES
    + HEAP
    + BACKTRACKING
    + GRAPHS
    + DP_1D
    + DP_2D
    + GREEDY
    + INTERVALS
    + MATH
    + BIT
)
