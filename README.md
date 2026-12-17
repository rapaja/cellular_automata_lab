# Cellular Automata Lab

This repository brings together an interactive browser lab, cellular automata
course scripts, and teaching materials about cellular automata in architecture
and urbanism.

## Repository contents

- [`cellular_automata_lab/`](cellular_automata_lab/) — standalone browser app
  for exploring built-in cellular automata and custom rules. See its
  [README](cellular_automata_lab/README.md) for app-only setup and test
  instructions.
- [`src/cellular_automata/`](src/cellular_automata/) — course scripts for
  Game of Life, growth models, and related cellular automata.
- [`presentations/`](presentations/) — lecture and slide-deck materials. See
  the [presentations README](presentations/README.md) for viewing, building,
  and regenerating presentation assets.
- [`main.py`](main.py) — minimal project entry point.

The browser app is independent of the course scripts and presentation tooling.
Use the README in each area for the requirements relevant to that work.

## Project environment

The course scripts and presentation image generators use the Python
environment configured in [`pyproject.toml`](pyproject.toml) and
[`uv.lock`](uv.lock). From the repository root, install `uv`, then run:

```sh
uv python install
uv sync
```

For presentation-specific instructions, including rendering the slide deck,
see [`presentations/README.md`](presentations/README.md).
