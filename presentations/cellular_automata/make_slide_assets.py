"""
Generate the images and animations used in the slide deck.

All pictures are computed with the transition rules of the course scripts in
``src/cellular_automata`` (loaded with ``runpy``, because their file names
start with a digit). They are drawn pixel-exact with Pillow, without axes or
titles: the slides provide the text. A single, high-contrast palette (ink on
white paper with one terracotta accent) keeps the deck consistent and
readable on weak projectors. Fixed random seeds make every run identical.

Run from the repository root:

    uv run python presentations/cellular_automata/make_slide_assets.py

Output: ``presentations/cellular_automata/assets/*.png`` and ``*.gif``.
"""

import runpy
from collections.abc import Callable, Iterator
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1] / "src" / "cellular_automata"
OUT = HERE / "assets"

# ---------------------------------------------------------------------------
# Palette (keep in sync with theme.scss)
# ---------------------------------------------------------------------------
PAPER = np.array([255, 255, 255])
INK = np.array([28, 28, 30])
ACCENT = np.array([184, 70, 42])  # terracotta
ACCENT_PALE = np.array([226, 160, 138])  # oldest cells; dark enough for weak projectors
GRID_LINE = (175, 175, 175)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def load(name: str) -> dict:
    """Load a course script as a namespace without running its ``main()``."""
    return runpy.run_path(str(SCRIPTS / name))


def binary(grid: np.ndarray, on=INK, off=PAPER) -> np.ndarray:
    """Colour a 0/1 grid: 1 -> ``on``, 0 -> ``off``. Returns an RGB array."""
    mask = (np.asarray(grid) > 0)[..., None]
    return np.where(mask, on, off).astype(np.uint8)


def two_groups(grid: np.ndarray) -> np.ndarray:
    """Colour a 0/1 grid of two population groups: 0 -> ink, 1 -> accent."""
    return binary(grid, on=ACCENT, off=INK)


def aged(grid: np.ndarray) -> np.ndarray:
    """Colour an age grid in [0, 1]: 0 -> paper, young (1) -> accent, old -> pale accent."""
    v = np.clip(np.asarray(grid, dtype=float), 0, 1)[..., None]
    ramp = ACCENT_PALE + (ACCENT - ACCENT_PALE) * v
    return np.where(v > 0, ramp, PAPER).astype(np.uint8)


def potential(grid: np.ndarray) -> np.ndarray:
    """Colour a potential grid in [0, 1]: 1 -> paper, 0 -> accent."""
    v = np.clip(np.asarray(grid, dtype=float), 0, 1)[..., None]
    return (ACCENT + (PAPER - ACCENT) * v).astype(np.uint8)


def upscale(rgb: np.ndarray, factor: int) -> Image.Image:
    """Enlarge an RGB array by an integer factor with crisp, square pixels."""
    big = np.repeat(np.repeat(rgb, factor, axis=0), factor, axis=1)
    return Image.fromarray(big, "RGB")


def save_png(rgb: np.ndarray, name: str, factor: int = 5) -> None:
    """Save an RGB array as an enlarged PNG in the output folder."""
    upscale(rgb, factor).save(OUT / name)
    print("wrote", name)


def save_gif(frames: list[np.ndarray], name: str, factor: int = 5,
             ms: int = 120, hold_last: int = 15) -> None:
    """Save RGB frames as a looping GIF; the last frame is held a little longer."""
    images = [upscale(f, factor).convert("P", palette=Image.Palette.ADAPTIVE, colors=64)
              for f in frames]
    durations = [ms] * len(images)
    durations[-1] = ms * hold_last
    images[0].save(OUT / name, save_all=True, append_images=images[1:],
                   duration=durations, loop=0, optimize=True)
    print("wrote", name)


# ---------------------------------------------------------------------------
# Neighbourhood stencils (02_basic_growth.py)
# ---------------------------------------------------------------------------
STENCILS = {
    "vonneumann": [(-1, 0), (1, 0), (0, -1), (0, 1)],
    "moore": [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)],
    "mvn": [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
    + [(-2, 0), (2, 0), (0, -2), (0, 2)],
    "dvn": [(-1, -1), (-1, 1), (1, -1), (1, 1)],
    "h": [(-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)],
    "asym": [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0)],
}


def stencils() -> None:
    """Draw each neighbourhood as a 5 x 5 stencil: ink centre, accent neighbours."""
    cell, size = 64, 5
    for name, offsets in STENCILS.items():
        img = Image.new("RGB", (cell * size + 1, cell * size + 1), tuple(PAPER))
        draw = ImageDraw.Draw(img)
        for i in range(size):
            for j in range(size):
                di, dj = i - 2, j - 2
                fill = tuple(PAPER)
                if (di, dj) == (0, 0):
                    fill = tuple(INK)
                elif (di, dj) in offsets:
                    fill = tuple(ACCENT)
                draw.rectangle([j * cell, i * cell, (j + 1) * cell, (i + 1) * cell],
                               fill=fill, outline=GRID_LINE, width=2)
        img.save(OUT / f"nb_{name}.png")
        print("wrote", f"nb_{name}.png")


# ---------------------------------------------------------------------------
# Growth from a single seed (02_basic_growth.py)
# ---------------------------------------------------------------------------
def growth_frames(ns: dict, rule: str, n: int, prob: float, steps: int,
                  seed: int = 1) -> Iterator[np.ndarray]:
    """Yield the grid of the single-seed growth model after every step (step 0 first)."""
    ns["rng"] = np.random.default_rng(seed)
    develop: Callable = ns[rule]
    shape = (101, 101)
    cells = np.zeros(shape)
    cells[shape[0] // 2, shape[1] // 2] = 1
    yield cells
    for _ in range(steps):
        new_cells = cells.copy()
        for r in range(2, shape[0] - 2):
            for c in range(2, shape[1] - 2):
                if cells[r, c] == 0:
                    new_cells[r, c] = develop(cells, r, c, n, prob=prob)
        cells = new_cells
        yield cells


def growth() -> None:
    """Final forms for every neighbourhood, plus animations of three cases."""
    ns = load("02_basic_growth.py")
    cases = {
        "vonneumann": ("develop_vonneuman_eq", 1, 1.0),
        "moore": ("develop_moore_eq", 1, 1.0),
        "mvn": ("develop_mvn_eq", 1, 1.0),
        "dvn": ("develop_dvn_eq", 1, 1.0),
        "h": ("develop_h_eq", 1, 1.0),
        "asym": ("develop_asymmetric_eq", 1, 1.0),
        "moore_p025": ("develop_moore_eq", 1, 0.25),
        "moore_le2_p025": ("develop_moore_le", 2, 0.25),
    }
    animate = {"vonneumann", "moore", "moore_p025"}
    for key, (rule, n, p) in cases.items():
        frames = [binary(g) for g in growth_frames(ns, rule, n, p, steps=46)]
        save_png(frames[-1], f"growth_{key}.png")
        if key in animate:
            save_gif(frames, f"growth_{key}.gif", ms=110)


# ---------------------------------------------------------------------------
# Growth with aging (03_basic_growth_aging.py)
# ---------------------------------------------------------------------------
def aging() -> None:
    """Snapshots and an animation of the aging model (p = 1 and p = 0.75)."""
    ns = load("03_basic_growth_aging.py")
    develop = ns["develop_moore_eq"]
    step = 1.0 / ns["MAX_AGE"]
    for label, prob in (("p1", 1.0), ("p075", 0.75)):
        ns["rng"] = np.random.default_rng(2)
        shape = (101, 101)
        centre = (shape[0] // 2, shape[1] // 2)
        cells = np.zeros(shape)
        cells[centre] = 1
        frames = [aged(cells)]
        for t in range(1, 81):
            new_cells = cells.copy()
            for r in range(2, shape[0] - 2):
                for c in range(2, shape[1] - 2):
                    if cells[r, c] == 0:
                        new_cells[r, c] = develop(cells, r, c, 1, prob=prob)
                    else:
                        new_cells[r, c] -= step
                    if new_cells[r, c] < 1e-9:
                        new_cells[r, c] = 0
            cells = new_cells
            cells[centre] = 1
            frames.append(aged(cells))
            if t in (15, 30, 60):
                save_png(frames[-1], f"aging_{label}_{t}.png")
        save_gif(frames, f"aging_{label}.gif", ms=140, hold_last=4)


# ---------------------------------------------------------------------------
# Game of Life (00_game_of_life.py)
# ---------------------------------------------------------------------------
def life() -> None:
    """Snapshots and an animation of the Game of Life from a random start."""
    ns = load("00_game_of_life.py")
    cells = np.random.default_rng(3).integers(0, 2, (100, 100))
    frames = [binary(cells)]
    for _ in range(150):
        cells = ns["update"](cells)
        frames.append(binary(cells))
    for t in (0, 10, 150):
        save_png(frames[t], f"life_{t}.png")
    save_gif(frames, "life.gif", ms=90, hold_last=10)

    # Glider: five cells that travel diagonally (period 4).
    glider = np.zeros((12, 12), dtype=int)
    for r, c in [(1, 2), (2, 3), (3, 1), (3, 2), (3, 3)]:
        glider[r, c] = 1
    frames = [binary(glider)]
    for _ in range(32):
        glider = ns["update"](glider)
        frames.append(binary(glider))
    save_gif(frames, "life_glider.gif", factor=36, ms=220, hold_last=4)


# ---------------------------------------------------------------------------
# Cell-based Schelling model (01_schelling_cell.py)
# ---------------------------------------------------------------------------
def schelling() -> None:
    """In-place vs synchronous updating from the same random start."""
    ns = load("01_schelling_cell.py")
    start = np.random.default_rng(4).integers(0, 2, (130, 130)) * 1.0
    save_png(two_groups(start), "schelling_0.png", factor=4)
    for label, sync in (("inplace", False), ("sync", True)):
        cells = start.copy()
        frames = [two_groups(cells)]
        for _ in range(25):
            cells = ns["update"](cells.copy(), synchronous=sync)
            frames.append(two_groups(cells))
        save_png(frames[-1], f"schelling_{label}_25.png", factor=4)
        save_gif(frames, f"schelling_{label}.gif", factor=4, ms=350, hold_last=6)


# ---------------------------------------------------------------------------
# Elementary cellular automata (Wolfram)
# ---------------------------------------------------------------------------
def eca_history(rule: int, width: int, steps: int, single_seed: bool,
                seed: int = 5) -> np.ndarray:
    """Return the space-time diagram (steps x width) of an elementary CA, periodic boundary."""
    table = np.array([(rule >> k) & 1 for k in range(8)])
    if single_seed:
        row = np.zeros(width, dtype=int)
        row[width // 2] = 1
    else:
        row = np.random.default_rng(seed).integers(0, 2, width)
    history = [row]
    for _ in range(steps - 1):
        row = table[4 * np.roll(row, 1) + 2 * row + np.roll(row, -1)]
        history.append(row)
    return np.array(history)


def rule_icon(rule: int) -> None:
    """Draw the rule table of an elementary CA: 8 neighbour patterns and the resulting cell."""
    cell, gap, pad = 44, 30, 6
    width = 8 * 3 * cell + 7 * gap + 2 * pad
    img = Image.new("RGB", (width, 2 * cell + 16 + 2 * pad), tuple(PAPER))
    draw = ImageDraw.Draw(img)

    def square(x: int, y: int, on: int) -> None:
        draw.rectangle([x, y, x + cell, y + cell], fill=tuple(INK if on else PAPER),
                       outline=GRID_LINE, width=2)

    for k, pattern in enumerate(range(7, -1, -1)):  # 111, 110, ..., 000 (Wolfram's order)
        x0 = pad + k * (3 * cell + gap)
        for b in range(3):
            square(x0 + b * cell, pad, (pattern >> (2 - b)) & 1)
        square(x0 + cell, pad + cell + 16, (rule >> pattern) & 1)
    img.save(OUT / f"rule_{rule}_table.png")
    print("wrote", f"rule_{rule}_table.png")


def wolfram() -> None:
    """Space-time diagrams for the four classes; Rule 30 and Rule 90 build-up animations."""
    rule_icon(30)
    for rule, single in ((160, False), (108, False), (30, False), (90, False),
                         (110, False), (90, True), (30, True)):
        name = f"eca_{rule}{'_seed' if single else ''}.png"
        save_png(binary(eca_history(rule, 201, 100, single)), name, factor=4)
    for rule in (30, 90):
        history = eca_history(rule, 161, 80, single_seed=True)
        frames = []
        for t in range(1, 81, 2):
            partial = history.copy()
            partial[t:] = 0
            frames.append(binary(partial))
        save_gif(frames, f"eca_{rule}_seed.gif", factor=5, ms=90, hold_last=25)


# ---------------------------------------------------------------------------
# Draft models
# ---------------------------------------------------------------------------
def drafts() -> None:
    """Field-based growth (animation) and settled agents of the local diffusion model."""
    ns = load("drafts/field_based_automata.py")
    ns["rng"] = rng = np.random.default_rng(6)
    rho = ns["RHO"]
    shape = (101, 101)
    dev = np.zeros(shape)
    dev[shape[0] // 2, shape[1] // 2] = 1
    pot = np.ones(shape)

    def frame() -> np.ndarray:
        rgb = potential(pot)
        rgb[dev > 0] = INK
        return rgb

    frames = [frame()]
    for _ in range(40):
        new_dev, new_pot = dev.copy(), pot.copy()
        for r in range(2, shape[0] - 2):
            for c in range(2, shape[1] - 2):
                if dev[r, c] == 0 and ns["sum_moore"](dev, r, c) >= 1:
                    new_pot[r, c] = rho * pot[r, c]
                    if new_pot[r, c] > rng.random():
                        new_dev[r, c] = 1
        dev, pot = new_dev, new_pot
        frames.append(frame())
    save_png(frames[-1], "field_40.png")
    save_gif(frames, "field.gif", ms=160, hold_last=10)

    ns = load("drafts/local_diffusion_contact.py")
    ns["rng"] = rng = np.random.default_rng(7)
    rows, cols = ns["SHAPE"]
    moving = [(int(rng.integers(0, rows)), int(rng.integers(0, cols)))
              for _ in range(ns["AGENTS_COUNT"])]
    fixed: list = []
    frames = []
    for t in range(61):
        grid = np.zeros((rows, cols, 3), dtype=np.uint8) + PAPER.astype(np.uint8)
        grid[ns["agent_counts"](moving, rows, cols) > 0] = ACCENT
        grid[ns["agent_counts"](fixed, rows, cols) > 0] = INK
        frames.append(grid)
        moving, fixed = ns["update"](moving, fixed, ns["THOLD"], rows, cols)
    save_png(frames[-1], "diffusion_60.png")
    save_gif(frames, "diffusion.gif", ms=160, hold_last=10)


def main() -> None:
    """Generate all slide assets."""
    OUT.mkdir(exist_ok=True)
    stencils()
    wolfram()
    life()
    schelling()
    growth()
    aging()
    drafts()


if __name__ == "__main__":
    main()
