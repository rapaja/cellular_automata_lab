# Cellular Automata Lab

A standalone browser-based cellular automata studio. It has a shared simulation
engine, built-in model presets, an editable grid, and a no-code editor for
student-defined states and neighborhood-count rules.

## Run locally

From the workspace root, start a static web server:

```sh
python3 -m http.server 8000 --directory cellular_automata_lab
```

Then open <http://localhost:8000>. Serving the folder is recommended because
the app uses JavaScript modules; opening `index.html` directly with `file://`
may be blocked by browser security settings.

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

Run engine tests with:

```sh
node --test cellular_automata_lab/tests/engine.test.mjs
```
