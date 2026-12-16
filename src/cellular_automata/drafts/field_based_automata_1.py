"""
Field-based automata: experiments with the potential field
==========================================================

A sandbox variant of ``field_based_automata.py``. It focuses on the
*potential* layer alone and shows how different local update rules change a
field. Three update rules (``VARIANT``) are available; they come from the
alternatives the original script contained:

``"scale"`` (the rule that was active in the original script)
    ``pot <- 10 * pot``. Every value is multiplied by the same factor. The
    *relative* differences between cells do not change, so the picture (which
    is always scaled to its own minimum and maximum) looks the same in every
    step, while the values shown in the colour bar grow exponentially. Use it
    to discuss the difference between absolute and relative values of a field.

``"smooth"``
    ``pot <- (sum of the 8 Moore neighbours) + random noise``. Every cell takes
    the total of its neighbourhood, so the two initial "sources" spread out
    and blur into larger and larger spots, and random noise covers the rest of
    the grid. The field grows without bound, which shows why practical models
    use *averages* rather than sums.

``"growth"``
    The development rule from ``field_based_automata.py``: an empty cell next
    to development loses potential (``pot <- RHO * pot``) and is developed with
    probability equal to its potential. Here the initial potential is zero
    everywhere except at two points. The cells around the central seed have
    zero potential, so development never starts. This shows that growth
    needs a supporting field: try ``pot = np.ones(SHAPE)`` in ``main``.

The initial potential is zero, except for two "sources": 1.5 at one quarter
of the grid and 0.5 in the middle.

The implementation deliberately keeps the code as simple as possible:
explicit loops are used instead of vectorised NumPy operations, and classes
are avoided.

Run it with ``python field_based_automata_1.py``. Close the window to stop
early.

@author: Milan R. Rapaic
Created on September 11, 2013
"""

import matplotlib.pyplot as plt
import numpy as np

# Random number generator. Pass an integer, e.g. default_rng(42), to obtain the
# same "random" results every time the script is run.
rng = np.random.default_rng()

# ---------------------------------------------------------------------------
# Simulation parameters
# ---------------------------------------------------------------------------
SHAPE = (101, 101)  # number of rows and columns of the grid
STEPS = 100  # number of time steps
VARIANT = "scale"  # update rule: "scale", "smooth" or "growth"
RHO = 0.5  # potential decrease factor (used only by the "growth" variant)
DELAY = 0.2  # pause between two frames of the animation [s]


def sum_moore(field: np.ndarray, i: int, j: int) -> float:
    """Return the sum of the 8 Moore neighbours of cell (i, j).

    Args:
        field: 2-D array (development or potential layer).
        i: Row index of the cell.
        j: Column index of the cell.

    Returns:
        The sum of the values of the eight surrounding cells.
    """
    s = (
        field[i - 1, j - 1] + field[i - 1, j] + field[i - 1, j + 1]
        + field[i, j - 1] + field[i, j + 1]
        + field[i + 1, j - 1] + field[i + 1, j] + field[i + 1, j + 1]
    )
    return s


def update(dev: np.ndarray, pot: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Apply one time step of the selected ``VARIANT`` to both layers.

    The update is synchronous: new values are computed from the old layers
    and written into copies.

    Args:
        dev: Development layer (0 = empty, 1 = developed).
        pot: Potential layer.

    Returns:
        The new development layer and the new potential layer.
    """
    new_dev = dev.copy()
    new_pot = pot.copy()
    for r in range(2, SHAPE[0] - 2):
        for c in range(2, SHAPE[1] - 2):
            if VARIANT == "scale":
                new_pot[r, c] = 10 * pot[r, c]
            elif VARIANT == "smooth":
                new_pot[r, c] = sum_moore(pot, r, c) + rng.random()
            elif VARIANT == "growth":
                if dev[r, c] == 0 and sum_moore(dev, r, c) >= 1:
                    new_pot[r, c] = RHO * pot[r, c]
                    if new_pot[r, c] > rng.random():
                        new_dev[r, c] = 1
            else:
                raise ValueError(f"Unknown VARIANT: {VARIANT!r}")
    return new_dev, new_pot


def main() -> None:
    """Run the simulation and animate it in a matplotlib window."""
    dev = np.zeros(SHAPE)
    pot = np.zeros(SHAPE)
    pot[SHAPE[0] // 4, SHAPE[1] // 4] = 1.5
    pot[SHAPE[0] // 2, SHAPE[1] // 2] = 0.5
    if VARIANT == "growth":
        dev[SHAPE[0] // 2, SHAPE[1] // 2] = 1  # a seed of development

    plt.ion()  # interactive mode: the window is redrawn without blocking
    fig, (ax_dev, ax_pot) = plt.subplots(1, 2, figsize=(11, 5))
    dev_image = ax_dev.imshow(dev, cmap="gray", vmin=0, vmax=1)
    ax_dev.set_title("development")
    pot_image = ax_pot.imshow(pot, cmap="gray")
    ax_pot.set_title("potential")
    fig.colorbar(pot_image, ax=ax_pot)
    fig.suptitle(f"variant '{VARIANT}', step 0")
    plt.pause(DELAY)

    for t in range(STEPS):
        dev, pot = update(dev, pot)

        if not plt.get_fignums():  # the user closed the window
            break
        dev_image.set_data(dev)
        pot_image.set_data(pot)
        # Rescale the colours to the current range of the potential.
        pot_image.set_clim(pot.min(), pot.max())
        fig.suptitle(f"variant '{VARIANT}', step {t + 1}")
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
