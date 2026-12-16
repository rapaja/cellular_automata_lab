"""
Conway's Game of Life
=====================

The best-known cellular automaton, introduced by John H. Conway in 1970. It
shows how very simple local rules can produce complex, seemingly "living"
behaviour: stable structures, oscillators and moving gliders.

Model
-----
Every cell of a rectangular grid is either *dead* (0) or *alive* (1). In
every time step each cell counts its live neighbours in the Moore
neighbourhood (the 8 surrounding cells) and then:

* a live cell with fewer than 2 live neighbours dies (*under-population*);
* a live cell with 2 or 3 live neighbours stays alive;
* a live cell with more than 3 live neighbours dies (*over-population*);
* a dead cell with exactly 3 live neighbours becomes alive (*reproduction*).

All cells are updated *synchronously*.

Boundary
--------
Cells outside the grid are treated as permanently dead (a "fixed" boundary).
The cells on the edges and in the corners of the grid therefore have fewer
neighbours (5 and 3 respectively). The update function handles the interior,
the edges and the corners separately to make this explicit. A common
alternative is a *periodic* (wrap-around) boundary, in which the grid is
treated as a torus and the left edge touches the right one.

The initial configuration is random: each cell is alive with probability 1/2.

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided.

Run it with ``python 00_game_of_life.py``. Close the window to stop early.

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
SHAPE = (100, 100)  # number of rows and columns of the grid
STEPS = 100  # number of time steps
DELAY = 0.2  # pause between two frames of the animation [s]


def new_value(value: int, nsum: int) -> int:
    """Apply the Game of Life rule to a single cell.

    Args:
        value: Current state of the cell (0 = dead, 1 = alive).
        nsum: Number of live neighbours of the cell.

    Returns:
        The state of the cell in the next time step.
    """
    if nsum < 2 or nsum > 3:
        return 0  # dies of under- or over-population (or stays dead)
    elif nsum == 3:
        return 1  # survives or is born
    else:
        return value  # exactly 2 neighbours: the state does not change


def update(cells: np.ndarray) -> np.ndarray:
    """Compute the next generation of the whole grid.

    Cells outside the grid count as dead.

    Args:
        cells: 2-D array of cell states (0 = dead, 1 = alive).

    Returns:
        A new array with the next generation.
    """
    rows, cols = cells.shape
    new_cells = cells.copy()

    # Cells of the interior: all 8 neighbours exist.
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            nsum = (
                cells[r - 1, c - 1] + cells[r, c - 1] + cells[r + 1, c - 1]
                + cells[r - 1, c]                     + cells[r + 1, c]
                + cells[r - 1, c + 1] + cells[r, c + 1] + cells[r + 1, c + 1]
            )
            new_cells[r, c] = new_value(cells[r, c], nsum)

    # Cells of the leftmost and rightmost columns (without corners): 5 neighbours.
    for r in range(1, rows - 1):
        # Leftmost column
        nsum = (
            cells[r - 1, 0] + cells[r - 1, 1]
                            + cells[r, 1]
            + cells[r + 1, 0] + cells[r + 1, 1]
        )
        new_cells[r, 0] = new_value(cells[r, 0], nsum)
        # Rightmost column
        nsum = (
            cells[r - 1, -2] + cells[r - 1, -1]
            + cells[r, -2]
            + cells[r + 1, -2] + cells[r + 1, -1]
        )
        new_cells[r, -1] = new_value(cells[r, -1], nsum)

    # Cells of the uppermost and lowermost rows (without corners): 5 neighbours.
    for c in range(1, cols - 1):
        # Uppermost row
        nsum = (
            cells[0, c - 1]                 + cells[0, c + 1]
            + cells[1, c - 1] + cells[1, c] + cells[1, c + 1]
        )
        new_cells[0, c] = new_value(cells[0, c], nsum)
        # Lowermost row
        nsum = (
            cells[-1, c - 1]                  + cells[-1, c + 1]
            + cells[-2, c - 1] + cells[-2, c] + cells[-2, c + 1]
        )
        new_cells[-1, c] = new_value(cells[-1, c], nsum)

    # The four corners: 3 neighbours each.
    nsum = cells[0, 1] + cells[1, 0] + cells[1, 1]
    new_cells[0, 0] = new_value(cells[0, 0], nsum)
    nsum = cells[0, -2] + cells[1, -1] + cells[1, -2]
    new_cells[0, -1] = new_value(cells[0, -1], nsum)
    nsum = cells[-1, 1] + cells[-2, 0] + cells[-2, 1]
    new_cells[-1, 0] = new_value(cells[-1, 0], nsum)
    nsum = cells[-1, -2] + cells[-2, -1] + cells[-2, -2]
    new_cells[-1, -1] = new_value(cells[-1, -1], nsum)

    return new_cells


def main() -> None:
    """Run the Game of Life from a random start and animate it."""
    cells = rng.integers(0, 2, SHAPE)  # random 0/1 grid

    plt.ion()  # interactive mode: the window is redrawn without blocking
    _, ax = plt.subplots()
    image = ax.imshow(cells, cmap="gray", vmin=0, vmax=1)
    ax.set_title("generation 0")
    plt.pause(DELAY)

    for t in range(STEPS):
        cells = update(cells)

        if not plt.get_fignums():  # the user closed the window
            break
        image.set_data(cells)
        ax.set_title(f"generation {t + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
