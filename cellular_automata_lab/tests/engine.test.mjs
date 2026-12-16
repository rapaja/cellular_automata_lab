import test from "node:test";
import assert from "node:assert/strict";

import {
  MOORE,
  MOORE_VON_NEUMANN,
  VON_NEUMANN,
  createGrid,
  randomGenerator,
  stepGrid,
} from "../engine.mjs";

test("the built-in neighborhoods have the expected number of cells", () => {
  assert.equal(MOORE.length, 8);
  assert.equal(VON_NEUMANN.length, 4);
  assert.equal(MOORE_VON_NEUMANN.length, 12);
});

function lifeRules() {
  return [
    { from: 0, neighbor: 1, operator: "eq", minimum: 3, maximum: 3, to: 1, probability: 1 },
    { from: 1, neighbor: 1, operator: "between", minimum: 2, maximum: 3, to: 1, probability: 1 },
    { from: 1, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 0, probability: 1 },
  ];
}

test("synchronous Life evolves a horizontal blinker into a vertical blinker", () => {
  const width = 5;
  const grid = createGrid(width, 5);
  grid[2 * width + 1] = 1;
  grid[2 * width + 2] = 1;
  grid[2 * width + 3] = 1;

  const next = stepGrid(
    grid,
    width,
    5,
    {
      neighborhood: MOORE,
      rules: lifeRules(),
      boundary: "fixed",
      updateMode: "synchronous",
      freezeEdges: false,
    },
    () => 0
  );

  assert.deepEqual(Array.from(next), [
    0, 0, 0, 0, 0,
    0, 0, 1, 0, 0,
    0, 0, 1, 0, 0,
    0, 0, 1, 0, 0,
    0, 0, 0, 0, 0,
  ]);
  assert.equal(grid[2 * width + 1], 1, "synchronous stepping leaves the input grid unchanged");
});

test("wraparound boundaries count neighbors across opposite edges", () => {
  const width = 3;
  const grid = createGrid(width, 3);
  grid[0] = 1;
  grid[1] = 1;
  grid[2] = 1;

  const next = stepGrid(
    grid,
    width,
    3,
    {
      neighborhood: MOORE,
      rules: [{ from: 0, neighbor: 1, operator: "gte", minimum: 1, maximum: 1, to: 1, probability: 1 }],
      boundary: "wrap",
      updateMode: "synchronous",
      freezeEdges: false,
    },
    () => 0
  );

  assert.equal(next[width], 1);
});

test("in-place updates observe earlier changes in row order", () => {
  const width = 3;
  const grid = createGrid(width, 1);
  grid[0] = 1;
  const config = {
    neighborhood: [[0, -1]],
    rules: [
      { from: 0, neighbor: 1, operator: "gte", minimum: 1, maximum: 1, to: 1, probability: 1 },
    ],
    boundary: "fixed",
    updateMode: "inPlace",
    freezeEdges: false,
  };

  const next = stepGrid(grid, width, 1, config, () => 0);

  assert.deepEqual(Array.from(next), [1, 1, 1]);
});

test("frozen edges do not transition", () => {
  const grid = createGrid(3, 3);
  const next = stepGrid(
    grid,
    3,
    3,
    {
      neighborhood: MOORE,
      rules: [{ from: 0, neighbor: 0, operator: "any", minimum: 0, maximum: 0, to: 1, probability: 1 }],
      boundary: "fixed",
      updateMode: "synchronous",
      freezeEdges: true,
    },
    () => 0
  );

  assert.equal(next[0], 0);
  assert.equal(next[4], 1);
});

test("a zero-probability transition leaves the cell in its current state", () => {
  const grid = createGrid(3, 3);
  grid[4] = 1;
  const next = stepGrid(
    grid,
    3,
    3,
    {
      neighborhood: MOORE,
      rules: [{ from: 1, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 0, probability: 0 }],
      boundary: "fixed",
      updateMode: "synchronous",
      freezeEdges: false,
    },
    () => 0
  );

  assert.equal(next[4], 1);
});

test("random generator repeats the same sequence for the same seed", () => {
  const first = randomGenerator(123);
  const second = randomGenerator(123);
  assert.deepEqual(
    Array.from({ length: 5 }, first),
    Array.from({ length: 5 }, second)
  );
});
