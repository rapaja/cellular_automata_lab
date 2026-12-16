export const MOORE = Object.freeze(
  Array.from({ length: 9 }, (_, index) => {
    const row = Math.floor(index / 3) - 1;
    const column = (index % 3) - 1;
    return [row, column];
  }).filter(([row, column]) => row !== 0 || column !== 0)
);

export const VON_NEUMANN = Object.freeze([
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
]);

export const MOORE_VON_NEUMANN = Object.freeze([
  ...MOORE,
  [-2, 0],
  [2, 0],
  [0, -2],
  [0, 2],
]);

export const DIAGONAL = Object.freeze([
  [-1, -1],
  [-1, 1],
  [1, -1],
  [1, 1],
]);

export const H_NEIGHBORHOOD = Object.freeze([
  [-1, -1],
  [0, -1],
  [1, -1],
  [-1, 1],
  [0, 1],
  [1, 1],
]);

export const ASYMMETRIC = Object.freeze([
  [-1, -1],
  [-1, 0],
  [0, -1],
  [0, 1],
  [1, -1],
  [1, 0],
]);

export function createGrid(width, height, state = 0) {
  return new Uint8Array(width * height).fill(state);
}

export function randomGenerator(seed) {
  let value = Number(seed) >>> 0;
  return function nextRandom() {
    value += 0x6d2b79f5;
    let result = value;
    result = Math.imul(result ^ (result >>> 15), result | 1);
    result ^= result + Math.imul(result ^ (result >>> 7), result | 61);
    return ((result ^ (result >>> 14)) >>> 0) / 4294967296;
  };
}

function isWithinBoundary(row, column, width, height, boundary) {
  if (boundary === "wrap") return true;
  return row >= 0 && row < height && column >= 0 && column < width;
}

function getIndex(row, column, width, height, boundary) {
  if (boundary === "wrap") {
    row = (row + height) % height;
    column = (column + width) % width;
  }
  if (!isWithinBoundary(row, column, width, height, boundary)) return -1;
  return row * width + column;
}

function matchesCount(count, rule) {
  switch (rule.operator) {
    case "any":
      return true;
    case "eq":
      return count === rule.minimum;
    case "gt":
      return count > rule.minimum;
    case "gte":
      return count >= rule.minimum;
    case "lt":
      return count < rule.minimum;
    case "lte":
      return count <= rule.minimum;
    case "between":
      return count >= rule.minimum && count <= rule.maximum;
    default:
      throw new RangeError(`Unsupported rule operator: ${rule.operator}`);
  }
}

function matchesRule(grid, width, height, row, column, currentState, rule, config) {
  if (rule.from !== currentState) return false;
  if (rule.operator === "any") return true;

  let count = 0;
  for (const [rowOffset, columnOffset] of config.neighborhood) {
    const index = getIndex(
      row + rowOffset,
      column + columnOffset,
      width,
      height,
      config.boundary
    );
    if (index >= 0 && grid[index] === rule.neighbor) count += 1;
  }
  return matchesCount(count, rule);
}

function isFrozenEdge(row, column, width, height, config) {
  return (
    config.freezeEdges &&
    (row === 0 || column === 0 || row === height - 1 || column === width - 1)
  );
}

function transition(grid, width, height, row, column, config, random) {
  const index = row * width + column;
  const currentState = grid[index];
  if (isFrozenEdge(row, column, width, height, config)) return currentState;

  for (const rule of config.rules) {
    if (!matchesRule(grid, width, height, row, column, currentState, rule, config)) {
      continue;
    }
    if (rule.probability >= 1 || random() < rule.probability) return rule.to;
    return currentState;
  }
  return currentState;
}

export function stepGrid(grid, width, height, config, random = Math.random) {
  if (grid.length !== width * height) {
    throw new RangeError("Grid dimensions do not match its cell data.");
  }

  const result = grid.slice();
  if (config.updateMode === "inPlace") {
    for (let row = 0; row < height; row += 1) {
      for (let column = 0; column < width; column += 1) {
        const index = row * width + column;
        result[index] = transition(result, width, height, row, column, config, random);
      }
    }
    return result;
  }

  if (config.updateMode !== "synchronous") {
    throw new RangeError(`Unsupported update mode: ${config.updateMode}`);
  }

  for (let row = 0; row < height; row += 1) {
    for (let column = 0; column < width; column += 1) {
      const index = row * width + column;
      result[index] = transition(grid, width, height, row, column, config, random);
    }
  }
  return result;
}

export function countStates(grid, stateCount) {
  const counts = Array.from({ length: stateCount }, () => 0);
  for (const state of grid) {
    if (state < stateCount) counts[state] += 1;
  }
  return counts;
}
