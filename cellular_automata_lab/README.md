# Cellular Automata Lab

A standalone browser-based studio for exploring cellular automata. Choose a
built-in model or create custom states and transition rules, edit the starting
grid, and watch local rules shape the system.

## Requirements

- A modern web browser (Chrome, Edge, Firefox, or Safari).
- Node.js 18 or newer, including npm, to run tests or the local web server.
- Node.js 22 or newer to install Electron and package the desktop app.

The app's simulation engine and interface run locally in the browser. The
optional Electron desktop version uses npm for packaging.

## Run the app

1. Install [Node.js LTS](https://nodejs.org/) if it is not already installed.
2. From the repository root, start the server in the app directory (the one
   containing `index.html`):

   ```sh
   npx --yes http-server cellular_automata_lab -p 8000
   ```

   On first use, `npx` downloads the small web-server utility from npm.
3. Open <http://localhost:8000> in your browser. Keep the terminal open while
   using the app; press `Ctrl+C` to stop the server.

Serving the directory is necessary because the app uses JavaScript modules.
Opening `index.html` directly from a `file://` address may be blocked by browser
security settings.

## Run the engine tests

From this directory, run:

```sh
npm test
```

The tests use Node's built-in test runner and need no additional dependencies.

## Run the desktop app

Install the Electron dependencies and launch the app:

```sh
npm ci
npm start
```

To package the app for your current operating system, run:

```sh
npm run dist
```

Installers are written to `release/`.

## Publish desktop releases

Create and publish a GitHub Release with a version tag such as `v1.0.0`. The
Electron release workflow tests the app and attaches a macOS DMG, Windows
installer, and Linux AppImage to that release.

## Included models and controls

- **Game of Life:** Moore neighborhood, synchronous updates, fixed-dead
  boundary, editable starting pattern.
- **Single-seed growth:** selectable neighborhood, neighbor-count condition,
  threshold, and growth probability.
- **Schelling / majority:** two groups, row-by-row in-place update, frozen edge.
- **Aging growth:** discrete multi-state approximation with aging and renewal.
- **Custom:** up to eight named/color-coded states and ordered transition rules.

Click cells to cycle through states, or select a brush and drag to paint.
Keyboard users can focus the grid, move with the arrow keys, cycle a cell with
Enter, and paint with Space. Export and import custom rules and grids as JSON.
