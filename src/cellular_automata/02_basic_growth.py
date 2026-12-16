"""
Growth from a single seed
=========================

A minimal cellular automaton (CA) showing how a form can "grow" from a single
occupied cell when the same simple, local rule is applied over and over.

Model
-----
The cell space is a rectangular grid. Every cell is either *empty* (0) or
*developed* (1). At the start, a single cell in the middle of the grid is
developed (the *seed*). In every time step each empty cell inspects its
neighbourhood and becomes developed if

* ``*_eq`` rules: the number of developed neighbours is **exactly** ``n``,
* ``*_le`` rules: the number of developed neighbours is **between 1 and n**,

and, in addition, a random draw succeeds with probability ``prob``. Once
developed, a cell stays developed forever. All cells are updated
*synchronously*: the new state is computed from a copy of the old one, so the
order in which cells are visited does not matter.

Neighbourhoods
--------------
The shape of the neighbourhood largely determines the shape of the grown
pattern. ``o`` is the cell being updated, ``x`` its neighbours::

    Moore        von Neumann   Moore-von Neumann ("mvn")
    . . . . .    . . . . .     . . x . .
    . x x x .    . . x . .     . x x x .
    . x o x .    . x o x .     x x o x x
    . x x x .    . . x . .     . x x x .
    . . . . .    . . . . .     . . x . .

    "H"          diagonal von Neumann ("dvn")   asymmetric
    . . . . .    . . . . .                      . . . . .
    . x . x .    . x . x .                      . x x . .
    . x o x .    . . o . .                      . x o x .
    . x . x .    . x . x .                      . x x . .
    . . . . .    . . . . .                      . . . . .

The asymmetric neighbourhood has six neighbours: the Moore neighbourhood
without its two right-hand corners. It is the only neighbourhood here that
is not symmetric (left and right are treated differently), so it is the only
one that produces a lopsided, direction-dependent form.

With ``N = 1`` and ``PROB = 1`` the von Neumann rule is exactly the growth
rule studied by S. Ulam (1962), known today as the Ulam-Warburton automaton.

The largest neighbourhood ("mvn") reaches two cells away from the centre, so
the outermost two rows and columns of the grid are never updated. They act as
a fixed, empty border.

Things to try
-------------
* Change ``RULE`` to another ``develop_*`` function, e.g. ``develop_vonneuman_eq``.
* Change ``N`` (the number of neighbours that triggers growth).
* Set ``PROB`` to 1 (deterministic growth) or to a small value (slow,
  irregular growth).
* Add more seeds in ``main``.

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided.

Run it with ``python 02_basic_growth.py``. Close the window to stop early.

@author: Milan R. Rapaic
Created on September 5, 2013
"""

from collections.abc import Callable

import matplotlib.pyplot as plt
import numpy as np

# Random number generator. Pass an integer, e.g. default_rng(42), to obtain the
# same "random" growth every time the script is run.
rng = np.random.default_rng()


# ---------------------------------------------------------------------------
# Transition rules
#
# Every function below receives the whole grid ``cells`` and the position
# (i, j) = (row, column) of a single cell. It sums the states of the cell's
# neighbours, compares the sum with ``n`` and returns the NEW state of the
# cell (1 = developed, 0 = empty). Growth succeeds only with probability
# ``prob``.
# ---------------------------------------------------------------------------


def develop_moore_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore neighbourhood (8 cells); grow if exactly ``n`` neighbours are developed.

    Args:
        cells: 2-D array of cell states (0 = empty, 1 = developed).
        i: Row index of the cell.
        j: Column index of the cell.
        n: Required number of developed neighbours.
        prob: Probability that growth actually happens when the condition holds.

    Returns:
        1 if the cell becomes developed, otherwise 0.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i - 1, j + 1]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
        + cells[i + 1, j + 1]
    )
    return 1 if s == n and rng.random() < prob else 0


def develop_moore_le(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore neighbourhood (8 cells); grow if 1 to ``n`` neighbours are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i - 1, j + 1]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
        + cells[i + 1, j + 1]
    )
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_vonneuman_eq(
    cells: np.ndarray, i: int, j: int, n: int, prob: float = 1
) -> int:
    """von Neumann neighbourhood (4 cells: N, S, W, E); grow if exactly ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = cells[i - 1, j] + cells[i + 1, j] + cells[i, j - 1] + cells[i, j + 1]
    return 1 if s == n and rng.random() < prob else 0


def develop_vonneuman_le(
    cells: np.ndarray, i: int, j: int, n: int, prob: float = 1
) -> int:
    """von Neumann neighbourhood (4 cells); grow if 1 to ``n`` neighbours are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = cells[i - 1, j] + cells[i + 1, j] + cells[i, j - 1] + cells[i, j + 1]
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_mvn_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore-von Neumann neighbourhood (12 cells); grow if exactly ``n`` are developed.

    The neighbourhood is the Moore neighbourhood plus the four cells two steps
    away in the N, S, W and E directions.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i - 1, j + 1]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
        + cells[i + 1, j + 1]
        + cells[i + 2, j]
        + cells[i - 2, j]
        + cells[i, j + 2]
        + cells[i, j - 2]
    )
    return 1 if s == n and rng.random() < prob else 0


def develop_mvn_le(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore-von Neumann neighbourhood (12 cells); grow if 1 to ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i - 1, j + 1]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
        + cells[i + 1, j + 1]
        + cells[i + 2, j]
        + cells[i - 2, j]
        + cells[i, j + 2]
        + cells[i, j - 2]
    )
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_h_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """The "H" neighbourhood (left and right columns, 6 cells); grow if exactly ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i, j - 1]
        + cells[i + 1, j - 1]
        + cells[i - 1, j + 1]
        + cells[i, j + 1]
        + cells[i + 1, j + 1]
    )
    return 1 if s == n and rng.random() < prob else 0


def develop_h_le(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """The "H" neighbourhood (6 cells); grow if 1 to ``n`` neighbours are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i, j - 1]
        + cells[i + 1, j - 1]
        + cells[i - 1, j + 1]
        + cells[i, j + 1]
        + cells[i + 1, j + 1]
    )
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_dvn_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Diagonal von Neumann neighbourhood (4 diagonal cells); grow if exactly ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i + 1, j - 1]
        + cells[i - 1, j + 1]
        + cells[i + 1, j + 1]
    )
    return 1 if s == n and rng.random() < prob else 0


def develop_dvn_le(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Diagonal von Neumann neighbourhood (4 cells); grow if 1 to ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i + 1, j - 1]
        + cells[i - 1, j + 1]
        + cells[i + 1, j + 1]
    )
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_asymmetric_eq(
    cells: np.ndarray, i: int, j: int, n: int, prob: float = 1
) -> int:
    """Asymmetric neighbourhood (Moore without the right-hand corners, 6 cells); grow if exactly ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
    )
    return 1 if s == n and rng.random() < prob else 0


def develop_asymmetric_le(
    cells: np.ndarray, i: int, j: int, n: int, prob: float = 1
) -> int:
    """Asymmetric neighbourhood (Moore without the right-hand corners, 6 cells); grow if 1 to ``n`` are developed.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = (
        cells[i - 1, j - 1]
        + cells[i - 1, j]
        + cells[i, j - 1]
        + cells[i, j + 1]
        + cells[i + 1, j - 1]
        + cells[i + 1, j]
    )
    return 1 if 0 < s <= n and rng.random() < prob else 0


# ---------------------------------------------------------------------------
# Simulation parameters
# ---------------------------------------------------------------------------
SHAPE = (101, 101)  # number of rows and columns of the grid
STEPS = 100  # number of time steps
RULE: Callable[..., int] = develop_moore_eq  # transition rule (any develop_* function)
N = 1  # neighbour count used by the rule
PROB = 1.0  # probability of growth when the rule allows it
DELAY = 0.2  # pause between two frames of the animation [s]


def main() -> None:
    """Run the simulation and animate it in a matplotlib window."""
    cells = np.zeros(SHAPE)
    cells[SHAPE[0] // 2, SHAPE[1] // 2] = 1  # the seed, in the middle of the grid
    # More seeds can be added, e.g.:
    # cells[SHAPE[0] // 4, SHAPE[1] // 4] = 1
    # cells[3 * SHAPE[0] // 4, 3 * SHAPE[1] // 4] = 1

    plt.ion()  # interactive mode: the window is redrawn without blocking
    _, ax = plt.subplots()
    image = ax.imshow(cells, cmap="gray", vmin=0, vmax=1)
    ax.set_title("step 0")
    plt.pause(DELAY)

    for t in range(STEPS):
        new_cells = cells.copy()
        # Skip the two outermost rows/columns: the largest neighbourhood
        # reaches two cells away from the centre.
        for r in range(2, SHAPE[0] - 2):
            for c in range(2, SHAPE[1] - 2):
                if cells[r, c] == 0:
                    new_cells[r, c] = RULE(cells, r, c, N, prob=PROB)
        cells = new_cells

        if not plt.get_fignums():  # the user closed the window
            break
        image.set_data(cells)
        ax.set_title(f"step {t + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
