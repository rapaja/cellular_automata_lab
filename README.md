# Cellular Automata Lab

A standalone browser-based cellular automata studio. It has a shared simulation
engine, built-in model presets, an editable grid, and a no-code editor for
student-defined states and neighborhood-count rules.

Repository: <https://github.com/rapaja/cellular_automata_lab>

## Requirements

You need:

- A modern web browser (Chrome, Edge, Firefox, or Safari).
- **Python 3** to serve the browser app locally.
- **Node.js 18 or newer** to run the automated engine tests. Node.js is not
  required to open the app in the browser.
- **uv** only if you want to run the repository's additional Python cellular
  automata and presentation scripts. It is not required for the browser app.

The browser app has no third-party JavaScript or Python dependencies. A package
manager is not needed to run it.

The rest of the repository is a Python project. It uses
[uv](https://docs.astral.sh/uv/) to manage Python 3.12 and install NumPy and
Matplotlib from `pyproject.toml` and `uv.lock`.

## Install the required tools

### macOS

1. Open **Terminal** (`Applications > Utilities > Terminal`).
2. Install Python 3 and Node.js.

   If [Homebrew](https://brew.sh/) is already installed:

   ```sh
   brew install python node
   ```

   If Homebrew is not installed, download the macOS installers from
   [Python.org](https://www.python.org/downloads/) and
   [Node.js](https://nodejs.org/). Choose the Node.js **LTS** installer.

3. Confirm that both tools are available:

   ```sh
   python3 --version
   node --version
   ```

   Both commands should print a version number. Python should be 3.x and Node.js
   should be 18 or newer.

If you plan to run the Python scripts, install uv:

```sh
brew install uv
```

### Windows

1. Open the Microsoft Store and install **Python 3**.
2. Download and run the **LTS** installer from
   [Node.js](https://nodejs.org/).
3. On the Python and Node.js installers, keep the options that add their
   commands to `PATH`.
4. Open **PowerShell** or **Command Prompt** and confirm the installation:

   ```powershell
   py -3 --version
   node --version
   ```

   Both commands should print a version number. Node.js should be 18 or newer.

If you plan to run the Python scripts, install uv from
**PowerShell**:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen the terminal after installation, then confirm:

```powershell
uv --version
```

### Linux

On Debian or Ubuntu:

```sh
sudo apt update
sudo apt install python3 nodejs npm
```

Older distributions may provide Node.js 16 or earlier. In that case, install
the current **LTS** release through [Node.js](https://nodejs.org/) or your
distribution's supported Node.js package instructions.

Confirm the installation:

```sh
python3 --version
node --version
```

If you plan to run the Python scripts, install uv:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close and reopen the terminal, then confirm:

```sh
uv --version
```

## Get the project files

Either download the repository as a ZIP file and extract it, or clone it with
Git:

```sh
git clone https://github.com/rapaja/cellular_automata_lab.git
cd cellular_automata_lab
```

If Git is not already installed, download the repository archive instead.

## Set up the Python environment

This setup is only needed for the Python scripts under `src/` and
`presentations/`. It is not needed to run the browser app.

From the repository root, let uv install the required Python version and create
the project's `.venv` environment:

```sh
uv python install
uv sync
```

You do not need to activate `.venv` manually. Run project scripts through uv:

```sh
uv run python main.py
uv run python src/cellular_automata/00_game_of_life.py
uv run python presentations/cellular_automata/make_figures.py
```

The environment is created from `pyproject.toml`, `uv.lock`, and
`.python-version`. When dependencies change, run `uv sync` again. If uv is not
installed, use the platform-specific installation instructions above.

## Start the app

All commands in this section assume that a terminal is open in the repository
root (the folder containing `cellular_automata_lab`).

### macOS or Linux

Start the local server:

```sh
python3 -m http.server 8000 --directory cellular_automata_lab
```

### Windows

Start the local server in PowerShell or Command Prompt:

```powershell
py -3 -m http.server 8000 --directory cellular_automata_lab
```

Then open <http://localhost:8000> in your browser.

Keep the terminal open while using the app. To stop the server, press
`Ctrl+C`.

Serving the folder is required because the app uses JavaScript modules. Opening
`index.html` directly with a `file://` address may be blocked by browser
security settings.

## Run the app tests

The engine tests use Node.js and do not need a browser server.

From the repository root:

```sh
node --test cellular_automata_lab/tests/engine.test.mjs
```

You can also enter the app folder and run:

```sh
cd cellular_automata_lab
node --test tests/engine.test.mjs
```

A successful test run ends with `0` failures. If Node.js reports that
`node:test` cannot be imported, update Node.js to version 18 or newer.

## Troubleshooting

- **The address does not load:** Confirm that the server command is still
  running in the terminal. Do not close that terminal window.
- **Port 8000 is already in use:** Stop the other server, or use another port:

  ```sh
  python3 -m http.server 8080 --directory cellular_automata_lab
  ```

  On Windows, use `py -3 -m http.server 8080 --directory
  cellular_automata_lab`. Then open <http://localhost:8080>.
- **The app is blank or modules do not load:** Refresh the page, confirm that
  the URL contains `/` after port 8000, and verify that the server started
  without an error.
- **Browser console or cache problems:** Reload with a cache bypass
  (`Ctrl+Shift+R` on Windows/Linux or `Command+Shift+R` on macOS).
- **Python is not found:** Reopen the terminal after installation, then retry
  the version command. On macOS/Linux, try `python3`; on Windows, use `py -3`.
- **Node is not found:** Reopen the terminal after installation and confirm
  that the Node.js installer added Node.js to `PATH`.

## Included models

- **Game of Life:** Moore neighborhood, synchronous updates, fixed-dead
  boundary, editable starting pattern.
- **Single-seed growth:** selectable neighborhood, exact or 1-to-n neighbor
  condition, threshold, and growth probability.
- **Schelling / majority:** two groups, row-by-row in-place update, frozen edge.
- **Aging growth:** discrete multi-state approximation with aging and renewal.
- **Custom:** up to eight named/color-coded states and ordered transition rules.

The custom editor supports a chosen current state, a counted neighbor state,
count comparisons (`=`, `<`, `<=`, `>`, `>=`, and range), a next state, and a
transition probability. Each control is labeled, and a live sentence preview
summarizes the selected transition. Unmatched cells retain their current state.
Rule configurations and the current grid can be exported to or imported from
JSON. Imported files are validated; they are data only and no code is evaluated.

Click a cell to cycle it through the available states. The **Paint cells as**
palette shows each state's name and color; choose one to paint with while
dragging. Keyboard users can focus the grid, move the cursor with the arrow
keys, cycle a cell with Enter, or paint with the selected brush using Space.

The board display automatically fits its panel and can be resized by dragging
its lower-right corner (or focusing the handle and using the arrow keys).
Press Home on the focused handle to restore automatic fit. Changing the display
size does not change the simulation's cell count; use the columns and rows
fields to change that.

## Engine

`engine.mjs` is independent of the UI. Its `stepGrid` function handles
synchronous and row-by-row in-place updates, fixed or wraparound boundaries,
optional frozen edges, ordered rules, and injected random number generators.
The browser app and the Node tests use the same engine.
