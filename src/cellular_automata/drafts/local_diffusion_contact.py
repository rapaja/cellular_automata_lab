"""
Local diffusion and contact
===========================

Implementation of the "local diffusion and contact" model from
M. Batty, *Cities and Complexity*, MIT Press, 2005.

Unlike the other scripts, this model is driven by **agents** that move
around the grid rather than by cells that change state. It shows how
clusters of development (a "city") can emerge from many independent,
randomly moving individuals who settle down when they meet others.

Model
-----
A number of agents is placed at random positions on a rectangular grid.
Every agent is either

* *moving* (free): it performs a random walk, or
* *fixed* (settled): it has stopped and forms part of the development.

In every time step each moving agent, one after another:

1. jumps by a random number of cells, at most ``MAX_STEP_ROW`` rows and
   ``MAX_STEP_COL`` columns in each direction (*local diffusion*). Agents
   cannot leave the grid: a jump past the edge stops at the edge.
2. counts the other agents, moving and fixed, in the 3 x 3 block of cells
   around its new position, its own cell included.
3. becomes fixed if this number is at least ``THOLD`` (*contact*).

Fixed agents never move again, but they still count as neighbours. Agents
that come close to existing development are therefore likely to settle
there, so the development grows from its edges, much like the growth of a
real settlement.

The agents are updated *one after another* (asynchronously): an agent that
has already moved in this step is counted at its new position.

Things to try
-------------
* Change ``THOLD``: low values give many small, scattered clusters; high
  values give few, compact ones (or none at all).
* Change ``AGENTS_COUNT`` (the density of agents).
* Change ``MAX_STEP_ROW`` and ``MAX_STEP_COL`` (how far agents travel).

The implementation deliberately keeps the code as simple as possible and
avoids classes. Agents are stored as ``(row, column)`` tuples in plain lists.

Run it with ``python local_diffusion_contact.py``. Close the window to stop
early.

@author: Milan R. Rapaic
Created on September 5, 2013
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.image import AxesImage

# Random number generator. Pass an integer, e.g. default_rng(42), to obtain the
# same "random" result every time the script is run.
rng = np.random.default_rng()

# A position on the grid: (row, column).
Agent = tuple[int, int]

# ---------------------------------------------------------------------------
# Simulation parameters
# ---------------------------------------------------------------------------
SHAPE = (100, 100)  # number of rows and columns of the grid
AGENTS_COUNT = 2000  # number of agents
THOLD = 4  # number of nearby agents needed for an agent to settle
MAX_STEP_ROW = 2  # largest jump of an agent, in rows
MAX_STEP_COL = 2  # largest jump of an agent, in columns
ITERS_COUNT = 100  # number of time steps
DELAY = 0.2  # pause between two frames of the animation [s]


def safe_add(pos: int, inc: int, low: int, high: int) -> int:
    """Move a coordinate by ``inc`` without leaving the interval [low, high].

    Args:
        pos: Current coordinate (row or column index).
        inc: Requested change (may be negative).
        low: Smallest allowed coordinate.
        high: Largest allowed coordinate.

    Returns:
        ``pos + inc``, clipped to the interval [low, high].
    """
    pos_new = pos + inc
    if pos_new < low:
        return low
    if pos_new > high:
        return high
    return pos_new


def agent_counts(agents: list[Agent], rows_cnt: int, cols_cnt: int) -> np.ndarray:
    """Convert a list of agents into a grid holding the number of agents per cell.

    Args:
        agents: List of agent positions ``(row, column)``.
        rows_cnt: Number of rows of the grid.
        cols_cnt: Number of columns of the grid.

    Returns:
        A ``rows_cnt x cols_cnt`` integer array; each entry is the number of
        agents standing on that cell.
    """
    counts = np.zeros((rows_cnt, cols_cnt), dtype=int)
    for a in agents:
        counts[a] += 1
    return counts


def count_neighbouring_agents(a: Agent, occupancy: np.ndarray) -> int:
    """Count the agents in the 3 x 3 block of cells centred on position ``a``.

    Args:
        a: Position ``(row, column)`` of the cell in the middle of the block.
        occupancy: Grid with the number of agents on each cell (see
            :func:`agent_counts`).

    Returns:
        The total number of agents in the block. Near the edges only the
        part of the block that lies inside the grid is counted.
    """
    r, c = a
    # Slicing stops automatically at the far edge of the array; max(..., 0)
    # prevents a negative start index, which would mean "count from the end".
    block = occupancy[max(r - 1, 0):r + 2, max(c - 1, 0):c + 2]
    return int(block.sum())


def update(
    moving_agents: list[Agent],
    fixed_agents: list[Agent],
    thold: int,
    rows_cnt: int,
    cols_cnt: int,
) -> tuple[list[Agent], list[Agent]]:
    """Perform one time step: move every free agent and decide whether it settles.

    Args:
        moving_agents: Positions of the moving (free) agents.
        fixed_agents: Positions of the fixed (settled) agents.
        thold: Number of nearby agents needed for an agent to settle.
        rows_cnt: Number of rows of the grid.
        cols_cnt: Number of columns of the grid.

    Returns:
        The new lists of moving and fixed agents. The input lists are not
        modified.
    """
    # Number of agents (of both kinds) on every cell, kept up to date while
    # the agents move one after another.
    occupancy = agent_counts(moving_agents + fixed_agents, rows_cnt, cols_cnt)
    new_agents: list[Agent] = []
    fixed_agents = list(fixed_agents)

    for a in moving_agents:
        occupancy[a] -= 1  # the agent leaves its cell
        # Move the agent
        row = safe_add(pos=a[0],
                       inc=int(rng.integers(-MAX_STEP_ROW, MAX_STEP_ROW + 1)),
                       low=0, high=rows_cnt - 1)
        col = safe_add(pos=a[1],
                       inc=int(rng.integers(-MAX_STEP_COL, MAX_STEP_COL + 1)),
                       low=0, high=cols_cnt - 1)
        a_new = (row, col)
        # Count the OTHER agents around the new position
        cnt = count_neighbouring_agents(a_new, occupancy)
        occupancy[a_new] += 1  # the agent arrives at its new cell
        # Decide whether the agent settles or keeps moving
        if cnt >= thold:
            fixed_agents.append(a_new)
        else:
            new_agents.append(a_new)

    return new_agents, fixed_agents


def plot_development(
    images: tuple[AxesImage, AxesImage], moving_agents: list[Agent], fixed_agents: list[Agent],
    rows_cnt: int, cols_cnt: int,
) -> None:
    """Show the fixed agents (development) and the free agents side by side.

    Args:
        images: The two image objects created by ``imshow`` (development,
            free agents); their data is replaced.
        moving_agents: Positions of the moving agents.
        fixed_agents: Positions of the fixed agents.
        rows_cnt: Number of rows of the grid.
        cols_cnt: Number of columns of the grid.
    """
    # A cell is shown white if at least one agent of the given kind stands on it.
    cells_f = agent_counts(fixed_agents, rows_cnt, cols_cnt) > 0
    cells_m = agent_counts(moving_agents, rows_cnt, cols_cnt) > 0
    images[0].set_data(cells_f)
    images[1].set_data(cells_m)


def main() -> None:
    """Run the simulation and animate it in a matplotlib window."""
    rows_cnt, cols_cnt = SHAPE
    moving_agents: list[Agent] = [
        (int(rng.integers(0, rows_cnt)), int(rng.integers(0, cols_cnt)))
        for _ in range(AGENTS_COUNT)
    ]
    fixed_agents: list[Agent] = []

    plt.ion()  # interactive mode: the window is redrawn without blocking
    fig, (ax_f, ax_m) = plt.subplots(1, 2, figsize=(10, 5))
    empty = np.zeros(SHAPE)
    images = (
        ax_f.imshow(empty, cmap="gray", vmin=0, vmax=1),
        ax_m.imshow(empty, cmap="gray", vmin=0, vmax=1),
    )
    ax_f.set_title("development")
    ax_m.set_title("free agents")
    plot_development(images, moving_agents, fixed_agents, rows_cnt, cols_cnt)
    fig.suptitle("iter = 0")
    plt.pause(DELAY)

    for i in range(ITERS_COUNT):
        moving_agents, fixed_agents = update(
            moving_agents, fixed_agents, THOLD, rows_cnt, cols_cnt
        )

        if not plt.get_fignums():  # the user closed the window
            break
        plot_development(images, moving_agents, fixed_agents, rows_cnt, cols_cnt)
        fig.suptitle(
            f"iter = {i + 1}   (fixed: {len(fixed_agents)}, free: {len(moving_agents)})"
        )
        plt.pause(DELAY)

    plt.ioff()
    plt.show()  # keep the final state on screen until the window is closed


if __name__ == "__main__":
    main()
