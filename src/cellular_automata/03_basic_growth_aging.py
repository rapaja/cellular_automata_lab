"""
Growth from a single seed with cell aging
=========================================

An extension of ``02_basic_growth.py``: developed cells do not live forever, they
*age*. This shows how a single extra mechanism, a limited lifetime, turns a
form that only grows into one that keeps renewing itself: development spreads
outwards from the seed, old cells die and the freed cells are developed
again, so the pattern never settles into a final form.

Model
-----
Every cell holds a number between 0 and 1:

* 0 means the cell is *empty*;
* 1 means the cell has just been *developed* (it is "young");
* values in between are developed cells of different ages.

In every time step:

1. An empty cell may become developed (value 1) according to the chosen
   transition rule, exactly as in ``02_basic_growth.py``.
2. A developed cell ages: its value decreases by ``1 / MAX_AGE``. After
   ``MAX_AGE`` steps it reaches 0 and the cell is empty again. It can later
   be developed anew.
3. The seed in the middle is kept permanently active (value 1), so it keeps
   emitting new growth.

Note that the transition rules **sum the values** of the neighbours. An old
neighbour therefore counts less than a young one. With an ``*_eq`` rule and
``N = 1``, an empty cell is developed when the values of its neighbours add
up to exactly 1, typically when a single young neighbour is present.

The darker a cell in the animation, the older it is.

Things to try
-------------
* Change ``MAX_AGE`` (the lifetime of a cell, in time steps).
* Change ``PROB``: with ``PROB = 1`` the growth is deterministic and forms a
  symmetric, constantly changing ornament; with values below 1 (e.g. 0.75)
  the symmetry is lost and the pattern becomes irregular.
* Try a different ``RULE`` (see ``02_basic_growth.py`` for the neighbourhoods).

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided. The transition rules are repeated here (rather than imported
from ``02_basic_growth.py``) so that this file runs on its own.

Run it with ``python 03_basic_growth_aging.py``. Close the window to stop early.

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
# Transition rules (identical to 02_basic_growth.py)
#
# Every function receives the whole grid ``cells`` and the position
# (i, j) = (row, column) of a single cell. It sums the values of the cell's
# neighbours, compares the sum with ``n`` and returns the NEW state of the
# cell (1 = developed, 0 = empty). Growth succeeds only with probability
# ``prob``.
# ---------------------------------------------------------------------------


def develop_moore_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore neighbourhood (8 cells); grow if the neighbour sum equals ``n``.

    Args:
        cells: 2-D array of cell values (0 = empty, 1 = young developed cell).
        i: Row index of the cell.
        j: Column index of the cell.
        n: Required sum of the neighbour values.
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
    """Moore neighbourhood (8 cells); grow if the neighbour sum is in (0, ``n``].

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
    """von Neumann neighbourhood (4 cells: N, S, W, E); grow if the sum equals ``n``.

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = cells[i - 1, j] + cells[i + 1, j] + cells[i, j - 1] + cells[i, j + 1]
    return 1 if s == n and rng.random() < prob else 0


def develop_vonneuman_le(
    cells: np.ndarray, i: int, j: int, n: int, prob: float = 1
) -> int:
    """von Neumann neighbourhood (4 cells); grow if the sum is in (0, ``n``].

    Arguments and return value are the same as in :func:`develop_moore_eq`.
    """
    s = cells[i - 1, j] + cells[i + 1, j] + cells[i, j - 1] + cells[i, j + 1]
    return 1 if 0 < s <= n and rng.random() < prob else 0


def develop_mvn_eq(cells: np.ndarray, i: int, j: int, n: int, prob: float = 1) -> int:
    """Moore-von Neumann neighbourhood (12 cells); grow if the sum equals ``n``.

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
    """Moore-von Neumann neighbourhood (12 cells); grow if the sum is in (0, ``n``].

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
    """The "H" neighbourhood (left and right columns, 6 cells); grow if the sum equals ``n``.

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
    """The "H" neighbourhood (6 cells); grow if the sum is in (0, ``n``].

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
    """Diagonal von Neumann neighbourhood (4 diagonal cells); grow if the sum equals ``n``.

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
    """Diagonal von Neumann neighbourhood (4 cells); grow if the sum is in (0, ``n``].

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
    """Asymmetric neighbourhood (Moore without the right-hand corners, 6 cells); grow if the sum equals ``n``.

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
    """Asymmetric neighbourhood (Moore without the right-hand corners, 6 cells); grow if the sum is in (0, ``n``].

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
N = 1  # neighbour sum used by the rule
PROB = 1.0  # probability of growth when the rule allows it
MAX_AGE = 5  # lifetime of a developed cell, in time steps
DELAY = 0.2  # pause between two frames of the animation [s]


def main() -> None:
    """Run the simulation and animate it in a matplotlib window."""
    aging_step = 1.0 / MAX_AGE  # how much a cell "ages" in one time step
    centre = (SHAPE[0] // 2, SHAPE[1] // 2)

    cells = np.zeros(SHAPE)
    cells[centre] = 1  # the seed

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
                else:
                    new_cells[r, c] -= aging_step
                # Numerical fix: repeatedly subtracting 0.2 does not give
                # exactly 0 in floating-point arithmetic, so values that are
                # practically zero are set to zero.
                if new_cells[r, c] < 1e-9:
                    new_cells[r, c] = 0
        cells = new_cells
        # The seed always stays active.
        cells[centre] = 1

        if not plt.get_fignums():  # the user closed the window
            break
        image.set_data(cells)
        ax.set_title(f"step {t + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
