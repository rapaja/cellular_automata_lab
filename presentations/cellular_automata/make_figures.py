"""
Generate the figures used in the cellular automata lecture.

Every figure is computed with the transition rules of the course scripts in
``src/cellular_automata`` (they are loaded with ``runpy``, because their file
names start with a digit and cannot be imported normally). Fixed random seeds
make the figures reproducible.

Run from the repository root:

    uv run python presentations/cellular_automata/make_figures.py

The PNG files are written to ``presentations/cellular_automata/figures``.
"""

import runpy
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # render to files only, no windows
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1] / "src" / "cellular_automata"
OUT = HERE / "figures"


def load(name: str) -> dict:
    """Load a course script as a namespace without running its ``main()``.

    Args:
        name: File name relative to ``src/cellular_automata``.

    Returns:
        The script's global namespace (functions, parameters, ``rng``).
    """
    return runpy.run_path(str(SCRIPTS / name))


def clean(ax: plt.Axes, title: str) -> None:
    """Remove ticks from an axes and set a small title."""
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(title, fontsize=10)


def save(fig: plt.Figure, name: str) -> None:
    """Save a figure into the output folder and close it."""
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150)
    plt.close(fig)
    print("wrote", OUT / name)


# ---------------------------------------------------------------------------
# Figure 1: neighbourhoods of 02_basic_growth.py
# ---------------------------------------------------------------------------
def fig_neighbourhoods() -> None:
    """Draw the six neighbourhood stencils (5 x 5 window, centre cell dark)."""
    stencils = {
        "von Neumann (4)": [(-1, 0), (1, 0), (0, -1), (0, 1)],
        "Moore (8)": [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)],
        "Moore-von Neumann (12)": [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
        + [(-2, 0), (2, 0), (0, -2), (0, 2)],
        "diagonal von Neumann (4)": [(-1, -1), (-1, 1), (1, -1), (1, 1)],
        '"H" (6)': [(-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)],
        "asymmetric (6)": [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0)],
    }
    cmap = ListedColormap(["#ffffff", "#4c78a8", "#222222"])
    fig, axs = plt.subplots(1, 6, figsize=(15, 2.9))
    for ax, (name, offsets) in zip(axs, stencils.items()):
        grid = np.zeros((5, 5))
        for di, dj in offsets:
            grid[2 + di, 2 + dj] = 1
        grid[2, 2] = 2
        ax.imshow(grid, cmap=cmap, vmin=0, vmax=2)
        ax.set_xticks(np.arange(-0.5, 5), minor=True)
        ax.set_yticks(np.arange(-0.5, 5), minor=True)
        ax.grid(which="minor", color="#999999", linewidth=0.8)
        ax.tick_params(which="both", length=0)
        clean(ax, name)
    save(fig, "fig1_neighbourhoods.png")


# ---------------------------------------------------------------------------
# Figure 2: growth from a single seed (02_basic_growth.py)
# ---------------------------------------------------------------------------
def grow(ns: dict, rule_name: str, n: int, prob: float, steps: int, seed: int = 1) -> np.ndarray:
    """Run the single-seed growth model of 02_basic_growth.py without animation.

    Args:
        ns: Namespace of 02_basic_growth.py.
        rule_name: Name of a ``develop_*`` function.
        n: Neighbour count passed to the rule.
        prob: Growth probability.
        steps: Number of time steps.
        seed: Random seed.

    Returns:
        The final grid.
    """
    ns["rng"] = np.random.default_rng(seed)
    rule = ns[rule_name]
    shape = (101, 101)
    cells = np.zeros(shape)
    cells[shape[0] // 2, shape[1] // 2] = 1
    for _ in range(steps):
        new_cells = cells.copy()
        for r in range(2, shape[0] - 2):
            for c in range(2, shape[1] - 2):
                if cells[r, c] == 0:
                    new_cells[r, c] = rule(cells, r, c, n, prob=prob)
        cells = new_cells
    return cells


def fig_basic_growth() -> None:
    """Compare the forms grown by different neighbourhoods and probabilities."""
    ns = load("02_basic_growth.py")
    cases = [
        ("develop_vonneuman_eq", 1, 1.0, "von Neumann, s = 1, p = 1\n(Ulam-Warburton)"),
        ("develop_moore_eq", 1, 1.0, "Moore, s = 1, p = 1"),
        ("develop_mvn_eq", 1, 1.0, "Moore-von Neumann, s = 1, p = 1"),
        ("develop_dvn_eq", 1, 1.0, "diagonal von Neumann, s = 1, p = 1"),
        ("develop_h_eq", 1, 1.0, '"H", s = 1, p = 1'),
        ("develop_asymmetric_eq", 1, 1.0, "asymmetric, s = 1, p = 1"),
        ("develop_moore_eq", 1, 0.25, "Moore, s = 1, p = 0.25"),
        ("develop_moore_le", 2, 0.25, "Moore, 0 < s <= 2, p = 0.25"),
    ]
    fig, axs = plt.subplots(2, 4, figsize=(13, 7))
    for ax, (rule, n, p, title) in zip(axs.flat, cases):
        ax.imshow(grow(ns, rule, n, p, steps=45), cmap="gray", vmin=0, vmax=1)
        clean(ax, title)
    save(fig, "fig2_basic_growth.png")


# ---------------------------------------------------------------------------
# Figure 3: growth with aging (03_basic_growth_aging.py)
# ---------------------------------------------------------------------------
def fig_aging() -> None:
    """Snapshots of the aging model for a deterministic and a stochastic rule."""
    ns = load("03_basic_growth_aging.py")
    rule = ns["develop_moore_eq"]
    max_age = ns["MAX_AGE"]
    snapshots = (15, 30, 45, 60)
    fig, axs = plt.subplots(2, 4, figsize=(12, 6.4))
    for row, prob in enumerate((1.0, 0.75)):
        ns["rng"] = np.random.default_rng(2)
        shape = (101, 101)
        centre = (shape[0] // 2, shape[1] // 2)
        cells = np.zeros(shape)
        cells[centre] = 1
        for t in range(1, max(snapshots) + 1):
            new_cells = cells.copy()
            for r in range(2, shape[0] - 2):
                for c in range(2, shape[1] - 2):
                    if cells[r, c] == 0:
                        new_cells[r, c] = rule(cells, r, c, 1, prob=prob)
                    else:
                        new_cells[r, c] -= 1.0 / max_age
                    if new_cells[r, c] < 1e-9:
                        new_cells[r, c] = 0
            cells = new_cells
            cells[centre] = 1
            if t in snapshots:
                ax = axs[row, snapshots.index(t)]
                ax.imshow(cells, cmap="gray", vmin=0, vmax=1)
                clean(ax, f"p = {prob}, step {t}")
    save(fig, "fig3_aging.png")


# ---------------------------------------------------------------------------
# Figure 4: Game of Life (00_game_of_life.py)
# ---------------------------------------------------------------------------
def fig_game_of_life() -> None:
    """Random start of the Game of Life and two later generations."""
    ns = load("00_game_of_life.py")
    cells = np.random.default_rng(3).integers(0, 2, (100, 100))
    snapshots = {0: cells}
    for t in range(1, 101):
        cells = ns["update"](cells)
        if t in (10, 100):
            snapshots[t] = cells
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.7))
    for ax, (t, grid) in zip(axs, snapshots.items()):
        ax.imshow(grid, cmap="gray", vmin=0, vmax=1)
        clean(ax, f"generation {t}")
    save(fig, "fig4_game_of_life.png")


# ---------------------------------------------------------------------------
# Figure 5: cell-based Schelling model (01_schelling_cell.py)
# ---------------------------------------------------------------------------
def fig_schelling() -> None:
    """Majority-rule segregation: in-place vs synchronous updating."""
    ns = load("01_schelling_cell.py")
    start = np.random.default_rng(4).integers(0, 2, (130, 130)) * 1.0
    panels = [("initial state", start)]
    cells = start.copy()
    for t in range(1, 26):
        cells = ns["update"](cells, synchronous=False)
        if t in (4, 25):
            panels.append((f"in place, step {t}", cells.copy()))
    cells = start.copy()
    for _ in range(25):
        cells = ns["update"](cells, synchronous=True)
    panels.append(("synchronous, step 25", cells))
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.6))
    for ax, (title, grid) in zip(axs, panels):
        ax.imshow(grid, cmap="gray", vmin=0, vmax=1)
        clean(ax, title)
    save(fig, "fig5_schelling.png")


# ---------------------------------------------------------------------------
# Figure 6: Wolfram's elementary cellular automata (no course script)
# ---------------------------------------------------------------------------
def eca(rule: int, width: int, steps: int, single_seed: bool, seed: int = 5) -> np.ndarray:
    """Run an elementary (1-D, two-state, 3-cell) CA with a periodic boundary.

    Args:
        rule: Wolfram rule number (0-255).
        width: Number of cells.
        steps: Number of time steps (rows of the result).
        single_seed: Start from one live cell instead of a random row.
        seed: Random seed for the random start.

    Returns:
        A ``steps x width`` array; row t is the state at time t.
    """
    table = np.array([(rule >> k) & 1 for k in range(8)])
    if single_seed:
        row = np.zeros(width, dtype=int)
        row[width // 2] = 1
    else:
        row = np.random.default_rng(seed).integers(0, 2, width)
    history = [row]
    for _ in range(steps - 1):
        index = 4 * np.roll(row, 1) + 2 * row + np.roll(row, -1)
        row = table[index]
        history.append(row)
    return np.array(history)


def fig_wolfram() -> None:
    """One example rule for each of Wolfram's four classes, plus Rule 90 from one seed."""
    cases = [
        (160, False, "Rule 160 - class 1"),
        (108, False, "Rule 108 - class 2"),
        (30, False, "Rule 30 - class 3"),
        (90, False, "Rule 90 - class 3"),
        (110, False, "Rule 110 - class 4"),
        (90, True, "Rule 90 from a single cell"),
    ]
    fig, axs = plt.subplots(2, 3, figsize=(12, 6.4))
    for ax, (rule, single, title) in zip(axs.flat, cases):
        ax.imshow(eca(rule, 201, 100, single), cmap="gray_r", interpolation="nearest")
        clean(ax, title)
    save(fig, "fig6_wolfram_classes.png")


# ---------------------------------------------------------------------------
# Figure 7: draft models (drafts/field_based_automata.py, local_diffusion_contact.py)
# ---------------------------------------------------------------------------
def fig_drafts() -> None:
    """Final state of the field-based model and of the local diffusion model."""
    field = load("drafts/field_based_automata.py")
    field["rng"] = rng = np.random.default_rng(6)
    rho = field["RHO"]
    shape = (101, 101)
    dev = np.zeros(shape)
    dev[shape[0] // 2, shape[1] // 2] = 1
    pot = np.ones(shape)
    for _ in range(40):
        new_dev, new_pot = dev.copy(), pot.copy()
        for r in range(2, shape[0] - 2):
            for c in range(2, shape[1] - 2):
                if dev[r, c] == 0 and field["sum_moore"](dev, r, c) >= 1:
                    new_pot[r, c] = rho * pot[r, c]
                    if new_pot[r, c] > rng.random():
                        new_dev[r, c] = 1
        dev, pot = new_dev, new_pot

    diff = load("drafts/local_diffusion_contact.py")
    diff["rng"] = rng = np.random.default_rng(7)
    rows, cols = diff["SHAPE"]
    moving = [(int(rng.integers(0, rows)), int(rng.integers(0, cols))) for _ in range(diff["AGENTS_COUNT"])]
    fixed: list = []
    for _ in range(100):
        moving, fixed = diff["update"](moving, fixed, diff["THOLD"], rows, cols)

    fig, axs = plt.subplots(1, 3, figsize=(11, 3.9))
    axs[0].imshow(dev, cmap="gray", vmin=0, vmax=1)
    clean(axs[0], f"field-based: development (RHO = {rho}, step 40)")
    axs[1].imshow(pot, cmap="gray", vmin=0, vmax=1)
    clean(axs[1], "field-based: potential")
    axs[2].imshow(diff["agent_counts"](fixed, rows, cols) > 0, cmap="gray")
    clean(axs[2], f"local diffusion: settled agents ({len(fixed)}), step 100")
    save(fig, "fig7_drafts.png")


def main() -> None:
    """Generate all figures."""
    OUT.mkdir(exist_ok=True)
    fig_neighbourhoods()
    fig_basic_growth()
    fig_aging()
    fig_game_of_life()
    fig_schelling()
    fig_wolfram()
    fig_drafts()


if __name__ == "__main__":
    main()
