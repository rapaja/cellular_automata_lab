"""
Cell-based Schelling model of segregation
=========================================

A cell-based version of T. Schelling's model of SEGREGATION, used as an
example of SELF-ORGANISATION. See M. Batty, *Cities and Complexity*, MIT
Press, 2005.

Schelling (1971) showed that strong spatial segregation can emerge even
when individuals have only mild preferences about their neighbours: global
order arises from local decisions that nobody coordinates.

Model
-----
Every cell of the grid is occupied by a household of one of two kinds,
0 (black) or 1 (white). At the start the two kinds are mixed at random.
In every step each cell looks at its 8 neighbours (Moore neighbourhood) and
adopts the majority kind:

* more than 4 neighbours of kind 1 -> the cell becomes 1;
* fewer than 4 neighbours of kind 1 (i.e. more than 4 of kind 0) -> the
  cell becomes 0;
* exactly 4 of each -> the cell does not change.

This can be read as "a household surrounded mostly by the other kind moves
out and is replaced by a household of the majority kind". Within a few
steps the random mixture organises itself into large homogeneous areas
separated by fairly smooth boundaries.

The cells on the outer edge of the grid are never updated. They keep their
random initial values and act as a fixed boundary.

Update order
------------
With ``SYNCHRONOUS = False`` (the default) cells are updated *in place*, one
after another, row by row: a cell already sees the new values of the cells
above it and to its left. With ``SYNCHRONOUS = True`` all cells are updated
*simultaneously*, from a copy of the previous state. Comparing the two is a
good illustration of how the update scheme influences the outcome of a CA.
For example, the synchronous version can keep flickering at some
boundaries.

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided.

Run it with ``python 01_schelling_cell.py``. Close the window to stop early.

@author: Milan R. Rapaic
Created on September 5, 2013
"""

import matplotlib.pyplot as plt
import numpy as np

# Random number generator. Pass an integer, e.g. default_rng(42), to obtain the
# same initial configuration every time the script is run.
rng = np.random.default_rng()

# ---------------------------------------------------------------------------
# Simulation parameters
# ---------------------------------------------------------------------------
SHAPE = (130, 130)  # number of rows and columns of the grid
ITERS_COUNT = 100  # number of time steps
SYNCHRONOUS = False  # False: update cells in place; True: update all at once
INITIAL_PAUSE = 5  # time to look at the random initial state [s]
DELAY = 0.2  # pause between two frames of the animation [s]


def update(cells: np.ndarray, synchronous: bool = SYNCHRONOUS) -> np.ndarray:
    """Perform one step of the majority rule on the whole grid.

    Args:
        cells: 2-D array of cell states (0.0 or 1.0).
        synchronous: If True, all new values are computed from the old
            state (a copy is made). If False, ``cells`` is modified in place
            and each cell already sees the new values of the cells updated
            before it.

    Returns:
        The grid after the update (the same array as ``cells`` when
        ``synchronous`` is False).
    """
    rows_no, cols_no = cells.shape
    newcells = cells.copy() if synchronous else cells
    for row in range(1, rows_no - 1):
        for col in range(1, cols_no - 1):
            nsum = (
                cells[row - 1, col - 1] + cells[row - 1, col] + cells[row - 1, col + 1]
                + cells[row, col - 1] + cells[row, col + 1]
                + cells[row + 1, col - 1] + cells[row + 1, col] + cells[row + 1, col + 1]
            )
            if nsum > 4:
                newcells[row, col] = 1.0
            elif nsum < 4:
                newcells[row, col] = 0.0
    return newcells


def main() -> None:
    """Run the simulation from a random start and animate it."""
    # Initial configuration: each cell is 0 or 1 with equal probability.
    cells = rng.integers(0, 2, SHAPE) * 1.0

    plt.ion()  # interactive mode: the window is redrawn without blocking
    _, ax = plt.subplots()
    image = ax.imshow(cells, cmap="gray", vmin=0, vmax=1)
    ax.set_title("iter = 0")
    plt.pause(INITIAL_PAUSE)

    for i in range(ITERS_COUNT):
        cells = update(cells)

        if not plt.get_fignums():  # the user closed the window
            break
        image.set_data(cells)
        ax.set_title(f"iter = {i + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
