"""
Field-based cellular growth
===========================

A cellular automaton with **two layers** of information per cell:

* ``dev`` (development): 0 = empty, 1 = developed;
* ``pot`` (potential): a number between 0 and 1 that describes how
  attractive or suitable a cell is for development.

The development layer is the "city"; the potential layer is a *field* that
changes as a result of development and in turn controls where development
happens next. Coupling a discrete state with a continuous field is the basic
idea behind many urban-growth CA models.

Model
-----
At the start, all cells have potential 1 and a single cell in the middle is
developed. In every time step, each empty cell that has at least one
developed neighbour (Moore neighbourhood, 8 cells):

1. loses part of its potential: ``pot <- RHO * pot``. The cell is "used up"
   while it waits at the edge of development.
2. becomes developed with probability equal to its (new) potential.

With ``RHO = 0.5``, a cell on the edge of development is therefore developed
with probability 0.5 the first time, 0.25 the second time, 0.125 the third
time, and so on (in general ``RHO``, ``RHO**2``, ``RHO**3``, ...).
Cells that "miss their chance" become less and less likely to be developed,
which leaves holes and an irregular boundary. The right-hand image shows the
potential field: the dark cells around the development are those that have
been passed over.

All cells are updated *synchronously*: the new state is computed from copies
of the old layers.

Things to try
-------------
* Change ``RHO`` (between 0 and 1): small values give sparse, dendritic
  growth; values close to 1 give compact growth.
* Start from a non-uniform potential, e.g. ``pot = rng.random(SHAPE)``.

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided.

Run it with ``python field_based_automata.py``. Close the window to stop early.

@author: Milan R. Rapaic
Created on September 11, 2013
"""

import matplotlib.pyplot as plt
import numpy as np

# Random number generator. Pass an integer, e.g. default_rng(42), to obtain the
# same "random" growth every time the script is run.
rng = np.random.default_rng()

# ---------------------------------------------------------------------------
# Simulation parameters
# ---------------------------------------------------------------------------
SHAPE = (101, 101)  # number of rows and columns of the grid
STEPS = 100  # number of time steps
RHO = 0.4  # factor by which the potential of a waiting edge cell decreases
DELAY = 0.2  # pause between two frames of the animation [s]


def sum_moore(dev: np.ndarray, i: int, j: int) -> float:
    """Return the sum of the 8 Moore neighbours of cell (i, j).

    Args:
        dev: 2-D array (e.g. the development layer).
        i: Row index of the cell.
        j: Column index of the cell.

    Returns:
        The sum of the values of the eight surrounding cells. For a 0/1
        development layer this is the number of developed neighbours.
    """
    s = (
        dev[i - 1, j - 1]
        + dev[i - 1, j]
        + dev[i - 1, j + 1]
        + dev[i, j - 1]
        + dev[i, j + 1]
        + dev[i + 1, j - 1]
        + dev[i + 1, j]
        + dev[i + 1, j + 1]
    )
    return s


def main() -> None:
    """Run the simulation and animate both layers in a matplotlib window."""
    dev = np.zeros(SHAPE)
    dev[SHAPE[0] // 2, SHAPE[1] // 2] = 1  # the seed
    pot = np.ones(SHAPE)

    plt.ion()  # interactive mode: the window is redrawn without blocking
    fig, (ax_dev, ax_pot) = plt.subplots(1, 2, figsize=(10, 5))
    dev_image = ax_dev.imshow(dev, cmap="gray", vmin=0, vmax=1)
    ax_dev.set_title("development")
    pot_image = ax_pot.imshow(pot, cmap="gray", vmin=0, vmax=1)
    ax_pot.set_title("potential")
    fig.suptitle("step 0")
    plt.pause(DELAY)

    for t in range(STEPS):
        new_dev = dev.copy()
        new_pot = pot.copy()

        # The outermost rows/columns are skipped so that every visited cell
        # has a complete neighbourhood.
        for r in range(2, SHAPE[0] - 2):
            for c in range(2, SHAPE[1] - 2):
                if dev[r, c] == 0 and sum_moore(dev, r, c) >= 1:
                    new_pot[r, c] = RHO * pot[r, c]
                    if new_pot[r, c] > rng.random():
                        new_dev[r, c] = 1

        dev = new_dev
        pot = new_pot

        if not plt.get_fignums():  # the user closed the window
            break
        dev_image.set_data(dev)
        pot_image.set_data(pot)
        fig.suptitle(f"step {t + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
