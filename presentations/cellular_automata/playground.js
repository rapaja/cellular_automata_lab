// Interactive cellular automaton for the lecture slides.
//
// Implements the single-seed growth rules of 02_basic_growth.py (six
// neighbourhoods, "exactly n" / "1 to n" conditions, growth probability p)
// and Conway's Game of Life. Cells outside the grid count as empty.
// Click on the grid to add or remove cells.
(function () {
  "use strict";

  const SIZE = 81;          // cells per side
  const INK = "#1c1c1e";
  const PAPER = "#ffffff";
  const ACCENT = "#b8462a";

  // Neighbourhood offsets (row, column), identical to the course script.
  const MOORE = [];
  for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) if (a || b) MOORE.push([a, b]);
  const NEIGHBOURHOODS = {
    vonneumann: [[-1, 0], [1, 0], [0, -1], [0, 1]],
    moore: MOORE,
    mvn: MOORE.concat([[-2, 0], [2, 0], [0, -2], [0, 2]]),
    dvn: [[-1, -1], [-1, 1], [1, -1], [1, 1]],
    h: [[-1, -1], [0, -1], [1, -1], [-1, 1], [0, 1], [1, 1]],
    asym: [[-1, -1], [-1, 0], [0, -1], [0, 1], [1, -1], [1, 0]],
  };

  const $ = (id) => document.getElementById(id);
  const canvas = $("ca-canvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const cellPx = canvas.width / SIZE;

  let grid = new Uint8Array(SIZE * SIZE);
  let fresh = new Uint8Array(SIZE * SIZE); // cells born in the last step (drawn in accent)
  let timer = null;
  let step = 0;

  const at = (g, r, c) => (r < 0 || c < 0 || r >= SIZE || c >= SIZE ? 0 : g[r * SIZE + c]);

  function seed() {
    grid.fill(0);
    fresh.fill(0);
    const mode = $("ca-nb").value;
    if (mode === "life") {
      for (let k = 0; k < grid.length; k++) grid[k] = Math.random() < 0.35 ? 1 : 0;
    } else {
      grid[Math.floor(SIZE / 2) * SIZE + Math.floor(SIZE / 2)] = 1;
    }
    step = 0;
    draw();
  }

  function next() {
    const mode = $("ca-nb").value;
    const out = grid.slice();
    fresh.fill(0);
    if (mode === "life") {
      for (let r = 0; r < SIZE; r++) {
        for (let c = 0; c < SIZE; c++) {
          let s = 0;
          for (const [a, b] of MOORE) s += at(grid, r + a, c + b);
          const alive = grid[r * SIZE + c];
          const now = s === 3 || (alive && s === 2) ? 1 : 0;
          out[r * SIZE + c] = now;
          if (now && !alive) fresh[r * SIZE + c] = 1;
        }
      }
    } else {
      const offsets = NEIGHBOURHOODS[mode];
      const exact = $("ca-cond").value === "eq";
      const n = parseInt($("ca-n").value, 10);
      const p = parseFloat($("ca-p").value);
      for (let r = 0; r < SIZE; r++) {
        for (let c = 0; c < SIZE; c++) {
          if (grid[r * SIZE + c]) continue; // developed cells stay developed
          let s = 0;
          for (const [a, b] of offsets) s += at(grid, r + a, c + b);
          const ok = exact ? s === n : s > 0 && s <= n;
          if (ok && Math.random() < p) {
            out[r * SIZE + c] = 1;
            fresh[r * SIZE + c] = 1;
          }
        }
      }
    }
    grid = out;
    step += 1;
    draw();
  }

  function draw() {
    ctx.fillStyle = PAPER;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    for (let r = 0; r < SIZE; r++) {
      for (let c = 0; c < SIZE; c++) {
        const k = r * SIZE + c;
        if (!grid[k]) continue;
        ctx.fillStyle = fresh[k] ? ACCENT : INK;
        ctx.fillRect(c * cellPx, r * cellPx, cellPx, cellPx);
      }
    }
    $("ca-step").textContent = "step " + step;
  }

  function play() {
    if (timer) return stop();
    timer = setInterval(next, 110);
    $("ca-play").textContent = "Pause";
  }

  function stop() {
    clearInterval(timer);
    timer = null;
    $("ca-play").textContent = "Play";
  }

  function syncControls() {
    const life = $("ca-nb").value === "life";
    for (const id of ["ca-cond", "ca-n", "ca-p"]) $(id).disabled = life;
    $("ca-p-value").textContent = parseFloat($("ca-p").value).toFixed(2);
  }

  canvas.addEventListener("click", (e) => {
    const box = canvas.getBoundingClientRect();
    const c = Math.floor(((e.clientX - box.left) / box.width) * SIZE);
    const r = Math.floor(((e.clientY - box.top) / box.height) * SIZE);
    const k = r * SIZE + c;
    grid[k] = grid[k] ? 0 : 1;
    fresh[k] = 0;
    draw();
  });
  $("ca-play").addEventListener("click", play);
  $("ca-next").addEventListener("click", () => { stop(); next(); });
  $("ca-reset").addEventListener("click", () => { stop(); seed(); });
  $("ca-clear").addEventListener("click", () => {
    stop(); grid.fill(0); fresh.fill(0); step = 0; draw();
  });
  $("ca-nb").addEventListener("change", () => { stop(); syncControls(); seed(); });
  $("ca-p").addEventListener("input", syncControls);

  // Stop the animation when the presenter leaves the slide.
  if (window.Reveal) window.Reveal.on("slidechanged", stop);

  syncControls();
  seed();
})();
