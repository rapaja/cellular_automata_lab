import {
  ASYMMETRIC,
  DIAGONAL,
  H_NEIGHBORHOOD,
  MOORE,
  MOORE_VON_NEUMANN,
  VON_NEUMANN,
  countStates,
  createGrid,
  randomGenerator,
  stepGrid,
} from "./engine.mjs";

const NEIGHBORHOODS = {
  moore: MOORE,
  "von-neumann": VON_NEUMANN,
  "moore-von-neumann": MOORE_VON_NEUMANN,
  diagonal: DIAGONAL,
  h: H_NEIGHBORHOOD,
  asymmetric: ASYMMETRIC,
};

const COLORS = {
  life: ["#f0efe9", "#245c48"],
  growth: ["#f0efe9", "#1d2722"],
  schelling: ["#d65b37", "#245c48"],
  aging: ["#f0efe9", "#245c48", "#6f9d83", "#b8cdb9", "#e0e8df"],
};

const DESCRIPTIONS = {
  life: "A dead cell is born with exactly 3 live neighbors; a live cell survives with 2 or 3. Update order and boundary behavior are configurable.",
  growth: "Choose a neighborhood, an exact or 1-to-n neighbor-count condition, and a growth probability. Developed cells remain developed.",
  schelling: "Each cell adopts the local majority. Ties remain unchanged. The default uses in-place row-by-row updates to make update order visible.",
  aging: "A discrete multi-state growth model: empty cells grow beside occupied cells, while occupied cells age through successive states and then disappear.",
  custom: "Create named cell states and ordered local transition rules. No code is evaluated; rules use neighborhood counts.",
};

const PRESETS = {
  life: {
    title: "Conway's Game of Life",
    ruleTitle: "Life's local rules",
    summary:
      "Moore neighborhood (8 cells). A live cell survives with 2–3 live neighbors; a dead cell is born with exactly 3.",
    states: [
      { name: "Dead", color: COLORS.life[0] },
      { name: "Alive", color: COLORS.life[1] },
    ],
    neighborhood: MOORE,
    rules: [
      { from: 0, neighbor: 1, operator: "eq", minimum: 3, maximum: 3, to: 1, probability: 1 },
      { from: 1, neighbor: 1, operator: "between", minimum: 2, maximum: 3, to: 1, probability: 1 },
      { from: 1, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 0, probability: 1 },
    ],
    boundary: "fixed",
    updateMode: "synchronous",
    freezeEdges: false,
    probability: 1,
    initial: "glider",
  },
  growth: {
    title: "Single-seed growth",
    ruleTitle: "Growth from a seed",
    summary:
      "An empty cell develops if at least one of its 8 Moore neighbors is developed. Existing developed cells stay put; probability controls how often a qualifying cell grows.",
    states: [
      { name: "Empty", color: COLORS.growth[0] },
      { name: "Developed", color: COLORS.growth[1] },
    ],
    neighborhood: MOORE,
    rules: [
      { from: 0, neighbor: 1, operator: "gte", minimum: 1, maximum: 1, to: 1, probability: 1 },
    ],
    boundary: "fixed",
    updateMode: "synchronous",
    freezeEdges: false,
    probability: 1,
    initial: "center",
  },
  schelling: {
    title: "Schelling / majority",
    ruleTitle: "Local majority",
    summary:
      "A cell changes to the majority state when more than 4 of its 8 Moore neighbors have that state. Ties remain unchanged.",
    states: [
      { name: "Group A", color: COLORS.schelling[0] },
      { name: "Group B", color: COLORS.schelling[1] },
    ],
    neighborhood: MOORE,
    rules: [
      { from: 0, neighbor: 1, operator: "gte", minimum: 5, maximum: 5, to: 1, probability: 1 },
      { from: 1, neighbor: 1, operator: "lte", minimum: 3, maximum: 3, to: 0, probability: 1 },
    ],
    boundary: "fixed",
    updateMode: "inPlace",
    freezeEdges: true,
    probability: 1,
    initial: "random",
  },
  aging: {
    title: "Aging growth (discrete)",
    ruleTitle: "Growth, aging, renewal",
    summary:
      "A discrete approximation of the aging-growth script. Empty cells grow beside any occupied age state; cells advance one age per step and disappear after the final age.",
    states: [
      { name: "Empty", color: COLORS.aging[0] },
      { name: "Young", color: COLORS.aging[1] },
      { name: "Age 2", color: COLORS.aging[2] },
      { name: "Age 3", color: COLORS.aging[3] },
      { name: "Old", color: COLORS.aging[4] },
    ],
    neighborhood: MOORE,
    rules: [
      ...[1, 2, 3, 4].map((neighbor) => ({
        from: 0,
        neighbor,
        operator: "gte",
        minimum: 1,
        maximum: 1,
        to: 1,
        probability: 1,
      })),
      { from: 1, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 2, probability: 1 },
      { from: 2, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 3, probability: 1 },
      { from: 3, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 4, probability: 1 },
      { from: 4, neighbor: null, operator: "any", minimum: 0, maximum: 0, to: 0, probability: 1 },
    ],
    boundary: "fixed",
    updateMode: "synchronous",
    freezeEdges: false,
    probability: 1,
    initial: "center",
  },
  custom: {
    title: "Custom automaton",
    ruleTitle: "Your local rules",
    summary:
      "Define states, choose which neighbors to count, and specify transitions. Rules are applied in order and unmatched cells keep their current state.",
    states: [
      { name: "Empty", color: "#f0efe9" },
      { name: "Active", color: "#245c48" },
    ],
    neighborhood: MOORE,
    rules: [],
    boundary: "fixed",
    updateMode: "synchronous",
    freezeEdges: false,
    probability: 1,
    initial: "empty",
  },
};

const elements = Object.fromEntries(
  [
    "grid",
    "generation",
    "model-title",
    "model-description",
    "model",
    "resize-grid",
    "columns",
    "rows",
    "growth-controls",
    "growth-neighborhood",
    "growth-condition",
    "growth-threshold",
    "custom-neighborhood",
    "boundary",
    "update-mode",
    "freeze-edges",
    "brush-picker",
    "seed",
    "probability",
    "speed",
    "speed-value",
    "run",
    "step",
    "reset",
    "clear",
    "randomize",
    "apply-size",
    "legend",
    "status",
    "custom-editor",
    "states",
    "rules",
    "add-state",
    "remove-state",
    "add-rule",
    "export",
    "import",
    "rule-title",
    "rule-summary",
  ].map((id) => [id, document.getElementById(id)])
);

const context = elements.grid.getContext("2d");
let modelName = "life";
let model = clonePreset(PRESETS[modelName]);
let width = 48;
let height = 48;
let grid = createGrid(width, height);
let generation = 0;
let timer = null;
let random = randomGenerator(42);
let brushState = 1;
let pointerCell = -1;
let pointerStartCell = -1;
let activeGridPointerId = null;
let pointerDragged = false;
let cursorCell = -1;
let rules = model.rules.map((rule) => ({ ...rule }));

function clonePreset(preset) {
  return {
    ...preset,
    states: preset.states.map((state) => ({ ...state })),
    neighborhood: preset.neighborhood.map(([row, column]) => [row, column]),
    rules: preset.rules.map((rule) => ({ ...rule })),
  };
}

function setStatus(message) {
  elements.status.textContent = message;
}

function currentSeed() {
  const value = Number(elements.seed.value);
  return Number.isInteger(value) && value >= 0 && value <= 0xffffffff ? value : 42;
}

function currentConfig() {
  return {
    neighborhood: model.neighborhood,
    rules,
    boundary: elements.boundary.value,
    updateMode: elements["update-mode"].value,
    freezeEdges: elements["freeze-edges"].checked,
  };
}

function randomizeGrid() {
  random = randomGenerator(currentSeed());
  grid = createGrid(width, height);
  if (model.initial === "random") {
    for (let index = 0; index < grid.length; index += 1) {
      grid[index] = random() < 0.5 ? 0 : 1;
    }
  } else {
    const statesToUse = modelName === "custom" ? model.states.length : 2;
    for (let index = 0; index < grid.length; index += 1) {
      grid[index] = Math.floor(random() * statesToUse);
    }
  }
  generation = 0;
  render();
  setStatus(`Randomized with seed ${currentSeed()}.`);
}

function initializeGrid() {
  random = randomGenerator(currentSeed());
  grid = createGrid(width, height);
  if (model.initial === "glider") {
    const startRow = Math.floor(height / 2) - 1;
    const startColumn = Math.floor(width / 2) - 1;
    for (const [row, column] of [
      [0, 1],
      [1, 2],
      [2, 0],
      [2, 1],
      [2, 2],
    ]) {
      grid[(startRow + row) * width + startColumn + column] = 1;
    }
  } else if (model.initial === "center") {
    grid[Math.floor(height / 2) * width + Math.floor(width / 2)] = 1;
  } else if (model.initial === "random") {
    for (let index = 0; index < grid.length; index += 1) {
      grid[index] = random() < 0.5 ? 0 : 1;
    }
  }
  generation = 0;
  render();
}

function applyPreset(name, { initialize = true } = {}) {
  stop();
  modelName = name;
  model = clonePreset(PRESETS[name]);
  rules = model.rules.map((rule) => ({ ...rule }));
  elements["model-title"].textContent = model.title;
  elements["model-description"].textContent = DESCRIPTIONS[name];
  elements["rule-title"].textContent = model.ruleTitle;
  elements.boundary.value = model.boundary;
  elements["update-mode"].value = model.updateMode;
  elements["freeze-edges"].checked = model.freezeEdges;
  elements.probability.value = String(model.probability);
  elements.probability.disabled = name !== "growth" && name !== "aging";
  elements["custom-editor"].hidden = name !== "custom";
  elements["growth-controls"].hidden = name !== "growth";
  if (name === "growth") {
    elements["growth-neighborhood"].value = "moore";
    elements["growth-condition"].value = "exact";
    elements["growth-threshold"].value = "1";
    updateGrowthRule();
  }
  if (name === "custom") {
    elements["custom-neighborhood"].value = "moore";
    elements["custom-neighborhood"].querySelector('option[value="imported"]').disabled = true;
    model.neighborhood = NEIGHBORHOODS.moore.map(([row, column]) => [row, column]);
  }
  renderStateEditor();
  renderRules();
  updateRuleSummary();
  if (initialize) initializeGrid();
}

function updateGrowthRule() {
  const neighborhood = NEIGHBORHOODS[elements["growth-neighborhood"].value];
  model.neighborhood = neighborhood.map(([row, column]) => [row, column]);
  const requestedThreshold = Math.max(1, Number(elements["growth-threshold"].value) || 1);
  const threshold = Math.min(requestedThreshold, neighborhood.length);
  elements["growth-threshold"].max = String(neighborhood.length);
  elements["growth-threshold"].value = String(threshold);
  const condition = elements["growth-condition"].value;
  rules = [
    {
      from: 0,
      neighbor: 1,
      operator: condition === "exact" ? "eq" : "between",
      minimum: condition === "exact" ? threshold : 1,
      maximum: threshold,
      to: 1,
      probability: Number(elements.probability.value),
    },
  ];
  model.summary =
    condition === "exact"
      ? `An empty cell develops with exactly ${threshold} developed neighbors in the selected neighborhood.`
      : `An empty cell develops with 1 to ${threshold} developed neighbors in the selected neighborhood.`;
  updateRuleSummary();
  renderRules();
}

function updateGridSize() {
  const requestedWidth = Number(elements.columns.value);
  const requestedHeight = Number(elements.rows.value);
  if (
    !Number.isInteger(requestedWidth) ||
    !Number.isInteger(requestedHeight) ||
    requestedWidth < 12 ||
    requestedWidth > 100 ||
    requestedHeight < 12 ||
    requestedHeight > 100
  ) {
    setStatus("Grid dimensions must be whole numbers from 12 to 100.");
    return;
  }
  width = requestedWidth;
  height = requestedHeight;
  initializeGrid();
  setStatus(`Grid resized to ${width} × ${height}.`);
}

function updateResizeLabel() {
  const displayWidth = Math.round(elements.grid.parentElement.getBoundingClientRect().width);
  elements["resize-grid"].setAttribute(
    "aria-label",
    `Grid display is ${displayWidth} pixels wide. Drag the corner or use arrow keys to resize.`
  );
}

function resizeGridDisplay(requestedWidth) {
  const panel = elements.grid.closest(".board-panel");
  const panelStyle = window.getComputedStyle(panel);
  const horizontalPadding =
    Number.parseFloat(panelStyle.paddingLeft) + Number.parseFloat(panelStyle.paddingRight);
  const maximumWidth = Math.max(1, panel.clientWidth - horizontalPadding);
  const minimumWidth = Math.min(240, maximumWidth);
  const width = Math.round(Math.min(maximumWidth, Math.max(minimumWidth, requestedWidth)));
  elements.grid.parentElement.style.width = `${width}px`;
  updateResizeLabel();
}

let activeResize = null;

function startGridResize(event) {
  if (event.button !== 0) return;
  event.preventDefault();
  event.stopPropagation();
  const wrapper = elements.grid.parentElement;
  activeResize = {
    pointerId: event.pointerId,
    x: event.clientX,
    y: event.clientY,
    width: wrapper.getBoundingClientRect().width,
  };
  elements["resize-grid"].setPointerCapture(event.pointerId);
}

function moveGridResize(event) {
  if (!activeResize || event.pointerId !== activeResize.pointerId) return;
  event.preventDefault();
  const delta = ((event.clientX - activeResize.x) + (event.clientY - activeResize.y)) / 2;
  resizeGridDisplay(activeResize.width + delta);
}

function finishGridResize(event) {
  if (!activeResize || event.pointerId !== activeResize.pointerId) return;
  activeResize = null;
}

function resetGridDisplaySize() {
  elements.grid.parentElement.style.width = "";
  updateResizeLabel();
}

function stop() {
  if (timer !== null) {
    window.clearInterval(timer);
    timer = null;
  }
  elements.run.textContent = "Run";
  elements.run.setAttribute("aria-pressed", "false");
}

function run() {
  if (timer !== null) {
    stop();
    setStatus("Simulation paused.");
    return;
  }
  const speed = Number(elements.speed.value);
  timer = window.setInterval(() => advance(), 1000 / speed);
  elements.run.textContent = "Pause";
  elements.run.setAttribute("aria-pressed", "true");
  setStatus("Simulation running.");
}

function advance() {
  const config = currentConfig();
  const probability = Number(elements.probability.value);
  if (Number.isFinite(probability) && probability >= 0 && probability <= 1) {
    if (modelName === "growth") {
      rules[0].probability = probability;
    } else if (modelName === "aging") {
      rules.slice(0, 4).forEach((rule) => {
        rule.probability = probability;
      });
    }
  }
  grid = stepGrid(grid, width, height, config, random);
  generation += 1;
  render();
}

function render() {
  const cellWidth = elements.grid.width / width;
  const cellHeight = elements.grid.height / height;
  context.fillStyle = "#f0efe9";
  context.fillRect(0, 0, elements.grid.width, elements.grid.height);

  for (let row = 0; row < height; row += 1) {
    for (let column = 0; column < width; column += 1) {
      const state = model.states[grid[row * width + column]];
      if (!state) continue;
      context.fillStyle = state.color;
      context.fillRect(
        column * cellWidth,
        row * cellHeight,
        cellWidth,
        cellHeight
      );
    }
  }

  if (cellWidth >= 8 && cellHeight >= 8) {
    context.strokeStyle = "rgba(29, 39, 34, 0.1)";
    context.lineWidth = 0.5;
    context.beginPath();
    for (let column = 0; column <= width; column += 1) {
      context.moveTo(column * cellWidth, 0);
      context.lineTo(column * cellWidth, elements.grid.height);
    }
    for (let row = 0; row <= height; row += 1) {
      context.moveTo(0, row * cellHeight);
      context.lineTo(elements.grid.width, row * cellHeight);
    }
    context.stroke();
  }

  if (cursorCell >= 0) {
    const row = Math.floor(cursorCell / width);
    const column = cursorCell % width;
    context.strokeStyle = "#d65b37";
    context.lineWidth = 2;
    context.strokeRect(
      column * cellWidth + 1,
      row * cellHeight + 1,
      Math.max(0, cellWidth - 2),
      Math.max(0, cellHeight - 2)
    );
  }

  elements.generation.textContent = String(generation);
  renderLegend();
}

function renderLegend() {
  elements.legend.replaceChildren();
  const counts = countStates(grid, model.states.length);
  model.states.forEach((state, index) => {
    const item = document.createElement("span");
    item.className = "legend-item";
    const swatch = document.createElement("span");
    swatch.className = "legend-swatch";
    swatch.style.backgroundColor = state.color;
    const label = document.createElement("span");
    label.textContent = `${state.name}: ${counts[index]}`;
    item.append(swatch, label);
    elements.legend.append(item);
  });
}

function renderBrushOptions() {
  const selected = Math.min(brushState, model.states.length - 1);
  elements["brush-picker"].replaceChildren();
  model.states.forEach((state, index) => {
    const option = document.createElement("label");
    option.className = "brush-option";
    if (index === selected) option.classList.add("selected");

    const input = document.createElement("input");
    input.type = "radio";
    input.name = "brush-state";
    input.value = String(index);
    input.checked = index === selected;
    input.addEventListener("change", () => {
      if (!input.checked) return;
      brushState = index;
      elements["brush-picker"].querySelectorAll(".brush-option").forEach((item, itemIndex) => {
        item.classList.toggle("selected", itemIndex === brushState);
      });
    });

    const swatch = document.createElement("span");
    swatch.className = "brush-swatch";
    swatch.style.backgroundColor = state.color;
    swatch.setAttribute("aria-hidden", "true");

    const name = document.createElement("span");
    name.className = "brush-name";
    name.textContent = state.name || `State ${index + 1}`;

    option.append(input, swatch, name);
    elements["brush-picker"].append(option);
  });
  brushState = selected;
}

function renderStateEditor() {
  elements.states.replaceChildren();
  model.states.forEach((state, index) => {
    const row = document.createElement("div");
    row.className = "state-row";
    const color = document.createElement("input");
    color.type = "color";
    color.className = "state-color";
    color.value = state.color;
    color.setAttribute("aria-label", `${state.name} color`);
    color.addEventListener("input", () => {
      model.states[index].color = color.value;
      render();
    });
    const name = document.createElement("input");
    name.type = "text";
    name.className = "state-name";
    name.maxLength = 24;
    name.value = state.name;
    name.setAttribute("aria-label", `Name for state ${index + 1}`);
    name.addEventListener("input", () => {
      model.states[index].name = name.value.trim() || `State ${index + 1}`;
      renderBrushOptions();
      renderRules();
      render();
    });
    row.append(color, name);
    elements.states.append(row);
  });
  elements["remove-state"].disabled = model.states.length <= 2;
  renderBrushOptions();
  renderRules();
}

function addSelectOption(select, value, label) {
  const option = document.createElement("option");
  option.value = value;
  option.textContent = label;
  select.append(option);
}

function stateOptions(select, { allowAny = false } = {}) {
  if (allowAny) addSelectOption(select, "any", "Any neighbor");
  model.states.forEach((state, index) => {
    addSelectOption(select, String(index), state.name || `State ${index + 1}`);
  });
}

function createRuleRow(rule, index) {
  const row = document.createElement("div");
  row.className = "rule-row";

  const field = (label, control) => {
    const wrapper = document.createElement("div");
    wrapper.className = "rule-field";
    const caption = document.createElement("span");
    caption.className = "rule-field-label";
    caption.textContent = label;
    wrapper.append(caption, control);
    return { wrapper, caption };
  };

  const clause = (text) => {
    const span = document.createElement("span");
    span.textContent = text;
    return span;
  };

  const from = document.createElement("select");
  from.setAttribute("aria-label", `Rule ${index + 1}: current state`);
  stateOptions(from);
  from.value = String(rule.from);
  from.addEventListener("change", () => {
    rule.from = Number(from.value);
    updatePreview();
  });
  const fromField = field("Current cell state", from).wrapper;

  const neighbor = document.createElement("select");
  neighbor.setAttribute("aria-label", `Rule ${index + 1}: count neighbors in state`);
  stateOptions(neighbor, { allowAny: true });
  neighbor.value = rule.neighbor === null ? "any" : String(rule.neighbor);
  neighbor.addEventListener("change", () => {
    rule.neighbor = neighbor.value === "any" ? null : Number(neighbor.value);
    if (rule.neighbor === null) {
      rule.operator = "any";
      renderRules();
    } else {
      updatePreview();
    }
  });
  const neighborField = field("Neighbor state", neighbor).wrapper;

  const operator = document.createElement("select");
  operator.setAttribute("aria-label", `Rule ${index + 1}: neighbor-count condition`);
  const operators = [
    ["any", "Any count"],
    ["eq", "Exactly"],
    ["gt", "More than"],
    ["gte", "At least"],
    ["lt", "Fewer than"],
    ["lte", "At most"],
    ["between", "Between"],
  ];
  operators.forEach(([value, label]) => addSelectOption(operator, value, label));
  operator.value = rule.operator;
  operator.addEventListener("change", () => {
    rule.operator = operator.value;
    if (rule.operator === "any") rule.neighbor = null;
    else if (rule.neighbor === null) rule.neighbor = 0;
    neighborField.hidden = rule.operator === "any";
    countsField.hidden = rule.operator === "any";
    countCaption.textContent = rule.operator === "between" ? "Neighbor count range" : "Neighbor count";
    renderRules();
  });
  const operatorField = field("Neighbor count condition", operator).wrapper;

  const countInput = (property, label) => {
    const input = document.createElement("input");
    input.type = "number";
    input.min = "0";
    input.max = "24";
    input.step = "1";
    input.value = String(rule[property]);
    input.setAttribute("aria-label", `Rule ${index + 1}: ${label}`);
    input.addEventListener("input", () => {
      rule[property] = Math.max(0, Number(input.value) || 0);
      updatePreview();
    });
    return input;
  };

  let counts;
  if (rule.operator === "between") {
    counts = document.createElement("div");
    counts.className = "range-inputs";
    const minimum = document.createElement("label");
    minimum.className = "range-value";
    minimum.append(clause("Min"), countInput("minimum", "minimum count"));
    const maximum = document.createElement("label");
    maximum.className = "range-value";
    maximum.append(clause("Max"), countInput("maximum", "maximum count"));
    counts.append(minimum, maximum);
  } else {
    counts = countInput("minimum", "neighbor count");
    counts.disabled = rule.operator === "any";
  }
  const countsFieldData = field(
    rule.operator === "between" ? "Neighbor count range" : "Neighbor count",
    counts
  );
  const countsField = countsFieldData.wrapper;
  const countCaption = countsFieldData.caption;
  neighborField.hidden = rule.operator === "any";
  countsField.hidden = rule.operator === "any";

  const to = document.createElement("select");
  to.setAttribute("aria-label", `Rule ${index + 1}: next state`);
  stateOptions(to);
  to.value = String(rule.to);
  to.addEventListener("change", () => {
    rule.to = Number(to.value);
    updatePreview();
  });
  const toField = field("Next cell state", to).wrapper;

  const chance = document.createElement("input");
  chance.type = "number";
  chance.min = "0";
  chance.max = "1";
  chance.step = "0.05";
  chance.value = String(rule.probability);
  chance.setAttribute("aria-label", `Rule ${index + 1}: probability`);
  chance.addEventListener("input", () => {
    const value = chance.value.trim() === "" ? Number.NaN : Number(chance.value);
    if (Number.isFinite(value)) rule.probability = Math.max(0, Math.min(1, value));
    updatePreview();
  });
  chance.addEventListener("change", () => {
    const value = chance.value.trim() === "" ? Number.NaN : Number(chance.value);
    if (!Number.isFinite(value)) {
      chance.value = String(rule.probability);
      setStatus("Transition chance must be a number from 0 to 1.");
      return;
    }
    rule.probability = Math.max(0, Math.min(1, value));
    chance.value = String(rule.probability);
    updatePreview();
  });
  const probabilityField = field("Transition probability (0–1)", chance).wrapper;

  const fields = document.createElement("div");
  fields.className = "rule-fields";
  fields.append(fromField, operatorField, countsField, neighborField, toField, probabilityField);

  const preview = document.createElement("p");
  preview.className = "rule-preview";
  function updatePreview() {
    const stateName = (stateIndex) =>
      model.states[stateIndex]?.name || `State ${stateIndex + 1}`;
    if (rule.operator === "any") {
      preview.textContent = `If a cell is ${stateName(rule.from)}, regardless of its neighbors, it becomes ${stateName(rule.to)} with probability ${rule.probability}.`;
      return;
    }

    const countDescription =
      rule.operator === "between"
        ? `between ${rule.minimum} and ${rule.maximum}`
        : {
            eq: `exactly ${rule.minimum}`,
            gt: `more than ${rule.minimum}`,
            gte: `at least ${rule.minimum}`,
            lt: `fewer than ${rule.minimum}`,
            lte: `at most ${rule.minimum}`,
          }[rule.operator];
    const neighborWord = rule.operator === "eq" && rule.minimum === 1 ? "neighbor" : "neighbors";
    preview.textContent = `If a cell is ${stateName(rule.from)} and has ${countDescription} ${neighborWord} in state ${stateName(rule.neighbor)}, it becomes ${stateName(rule.to)} with probability ${rule.probability}.`;
  }
  updatePreview();

  const remove = document.createElement("button");
  remove.type = "button";
  remove.className = "remove-rule";
  remove.textContent = "Remove rule";
  remove.setAttribute("aria-label", `Remove rule ${index + 1}`);
  remove.addEventListener("click", () => {
    rules.splice(index, 1);
    renderRules();
    updateRuleSummary();
  });

  row.append(fields, preview, remove);
  return row;
}

function renderRules() {
  if (!elements.rules) return;
  elements.rules.replaceChildren();
  rules.forEach((rule, index) => {
    elements.rules.append(createRuleRow(rule, index));
  });
}

function updateRuleSummary() {
  elements["rule-title"].textContent =
    modelName === "custom" ? "Your local rules" : model.ruleTitle;
  if (modelName === "custom") {
    const ruleCount = rules.length;
    elements["rule-summary"].textContent = ruleCount
      ? `${ruleCount} ordered transition ${ruleCount === 1 ? "rule is" : "rules are"} active. Unmatched cells retain their current state.`
      : "No transition rules yet. Add a rule to make the automaton change.";
  } else {
    const updateDescription =
      elements["update-mode"].value === "synchronous"
        ? "Cells update synchronously."
        : "Cells update in-place from top to bottom and left to right.";
    const boundaryDescription =
      elements.boundary.value === "wrap"
        ? "The grid wraps at its edges."
        : "Cells outside the grid are empty.";
    const frozenDescription = elements["freeze-edges"].checked
      ? "Edge cells remain unchanged."
      : "";
    elements["rule-summary"].textContent = [
      model.summary,
      updateDescription,
      boundaryDescription,
      frozenDescription,
    ]
      .filter(Boolean)
      .join(" ");
  }
}

function gridPosition(event) {
  const rect = elements.grid.getBoundingClientRect();
  const column = Math.floor(((event.clientX - rect.left) / rect.width) * width);
  const row = Math.floor(((event.clientY - rect.top) / rect.height) * height);
  if (row < 0 || row >= height || column < 0 || column >= width) return -1;
  return row * width + column;
}

function paint(index) {
  if (index < 0) return;
  grid[index] = brushState;
  render();
}

function cycleCell(index) {
  if (index < 0) return;
  grid[index] = (grid[index] + 1) % model.states.length;
  render();
}

function pointerDown(event) {
  const index = gridPosition(event);
  if (index < 0) return;
  stop();
  elements.grid.setPointerCapture(event.pointerId);
  activeGridPointerId = event.pointerId;
  pointerStartCell = index;
  pointerDragged = false;
  pointerCell = index;
  cursorCell = pointerCell;
  render();
}

function pointerMove(event) {
  cursorCell = gridPosition(event);
  if (
    activeGridPointerId === event.pointerId &&
    event.buttons &&
    cursorCell >= 0 &&
    cursorCell !== pointerStartCell
  ) {
    if (!pointerDragged) {
      pointerDragged = true;
      paint(pointerStartCell);
    }
    if (cursorCell === pointerCell) return;
    pointerCell = cursorCell;
    paint(pointerCell);
  } else {
    render();
  }
}

function finishGridPointer(event, shouldCycle) {
  if (activeGridPointerId !== event.pointerId) return;
  if (shouldCycle && !pointerDragged) cycleCell(pointerStartCell);
  if (gridPosition(event) < 0) cursorCell = -1;
  pointerCell = -1;
  pointerStartCell = -1;
  activeGridPointerId = null;
  pointerDragged = false;
}

function pointerUp(event) {
  finishGridPointer(event, true);
}

function pointerCancel(event) {
  finishGridPointer(event, false);
}

function addNewState() {
  if (model.states.length >= 8) {
    setStatus("The editor supports up to 8 states.");
    return;
  }
  model.states.push({
    name: `State ${model.states.length + 1}`,
    color: ["#d65b37", "#5b77a5", "#c5a542", "#8c648f", "#4b8c8a", "#8b6651"][
      (model.states.length - 2) % 6
    ],
  });
  renderStateEditor();
  render();
  setStatus("State added.");
}

function removeLastState() {
  if (model.states.length <= 2) return;
  const removedIndex = model.states.length - 1;
  if (rules.some((rule) => rule.from === removedIndex || rule.to === removedIndex || rule.neighbor === removedIndex)) {
    setStatus("Remove or edit rules that use the last state before removing it.");
    return;
  }
  model.states.pop();
  for (let index = 0; index < grid.length; index += 1) {
    if (grid[index] === removedIndex) grid[index] = 0;
  }
  renderStateEditor();
  render();
  setStatus("Last state removed.");
}

function addRule() {
  rules.push({
    from: 0,
    neighbor: 1,
    operator: "eq",
    minimum: 1,
    maximum: 1,
    to: 1,
    probability: 1,
  });
  renderRules();
  updateRuleSummary();
}

function serializeConfig() {
  return {
    format: "cellular-automata-lab",
    version: 1,
    width,
    height,
    model: modelName,
    states: model.states,
    neighborhood: model.neighborhood,
    rules,
    boundary: elements.boundary.value,
    updateMode: elements["update-mode"].value,
    freezeEdges: elements["freeze-edges"].checked,
    seed: currentSeed(),
    grid: Array.from(grid),
  };
}

function downloadConfig() {
  const blob = new Blob([JSON.stringify(serializeConfig(), null, 2)], {
    type: "application/json",
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "cellular-automaton.json";
  link.click();
  URL.revokeObjectURL(url);
  setStatus("Configuration exported.");
}

function validateImportedConfig(data) {
  if (!data || data.format !== "cellular-automata-lab" || data.version !== 1) {
    throw new TypeError("This file is not a supported Cellular Automata Lab configuration.");
  }
  if (
    !Number.isInteger(data.width) ||
    !Number.isInteger(data.height) ||
    data.width < 12 ||
    data.width > 100 ||
    data.height < 12 ||
    data.height > 100
  ) {
    throw new RangeError("Imported grid dimensions must be whole numbers from 12 to 100.");
  }
  if (!Array.isArray(data.states) || data.states.length < 2 || data.states.length > 8) {
    throw new RangeError("Imported models must define between 2 and 8 states.");
  }
  const states = data.states.map((state, index) => {
    if (
      typeof state.name !== "string" ||
      typeof state.color !== "string" ||
      !/^#[0-9a-f]{6}$/i.test(state.color)
    ) {
      throw new TypeError(`State ${index + 1} has an invalid name or color.`);
    }
    return { name: state.name.slice(0, 24), color: state.color };
  });
  if (!Array.isArray(data.neighborhood) || data.neighborhood.length > 24) {
    throw new RangeError("Imported neighborhood must contain no more than 24 offsets.");
  }
  const neighborhood = data.neighborhood.map((offset) => {
    if (
      !Array.isArray(offset) ||
      offset.length !== 2 ||
      !Number.isInteger(offset[0]) ||
      !Number.isInteger(offset[1]) ||
      Math.abs(offset[0]) > 4 ||
      Math.abs(offset[1]) > 4 ||
      (offset[0] === 0 && offset[1] === 0)
    ) {
      throw new TypeError("Imported neighborhood contains an invalid offset.");
    }
    return [offset[0], offset[1]];
  });
  if (!Array.isArray(data.rules) || data.rules.length > 100) {
    throw new RangeError("Imported models may contain no more than 100 rules.");
  }
  const operators = new Set(["any", "eq", "gt", "gte", "lt", "lte", "between"]);
  const rules = data.rules.map((rule, index) => {
    if (
      !Number.isInteger(rule.from) ||
      rule.from < 0 ||
      rule.from >= states.length ||
      !Number.isInteger(rule.to) ||
      rule.to < 0 ||
      rule.to >= states.length ||
      (rule.neighbor !== null &&
        (!Number.isInteger(rule.neighbor) || rule.neighbor < 0 || rule.neighbor >= states.length)) ||
      !operators.has(rule.operator) ||
      !Number.isFinite(rule.minimum) ||
      !Number.isFinite(rule.maximum) ||
      rule.minimum < 0 ||
      rule.maximum < rule.minimum ||
      !Number.isFinite(rule.probability) ||
      rule.probability < 0 ||
      rule.probability > 1
    ) {
      throw new TypeError(`Transition rule ${index + 1} is invalid.`);
    }
    return { ...rule };
  });
  if (
    !Array.isArray(data.grid) ||
    data.grid.length !== data.width * data.height ||
    data.grid.some((state) => !Number.isInteger(state) || state < 0 || state >= states.length)
  ) {
    throw new TypeError("Imported grid data does not match the model's dimensions and states.");
  }
  if (!["fixed", "wrap"].includes(data.boundary)) {
    throw new TypeError("Imported boundary mode is invalid.");
  }
  if (!["synchronous", "inPlace"].includes(data.updateMode)) {
    throw new TypeError("Imported update mode is invalid.");
  }
  if (typeof data.freezeEdges !== "boolean") {
    throw new TypeError("Imported frozen-edge setting is invalid.");
  }
  if (!Number.isInteger(data.seed) || data.seed < 0 || data.seed > 0xffffffff) {
    throw new RangeError("Imported random seed must be an integer from 0 to 4294967295.");
  }
  return { ...data, states, neighborhood, rules };
}

async function importConfig(file) {
  if (!file) return;
  try {
    const data = validateImportedConfig(JSON.parse(await file.text()));
    stop();
    width = data.width;
    height = data.height;
    grid = Uint8Array.from(data.grid);
    generation = 0;
    modelName = "custom";
    model = {
      ...clonePreset(PRESETS.custom),
      title: "Imported custom automaton",
      states: data.states,
      neighborhood: data.neighborhood,
      initial: "empty",
    };
    rules = data.rules;
    elements.model.value = "custom";
    elements.columns.value = String(width);
    elements.rows.value = String(height);
    elements.seed.value = String(data.seed);
    elements.boundary.value = data.boundary;
    elements["update-mode"].value = data.updateMode;
    elements["freeze-edges"].checked = data.freezeEdges;
    elements["model-title"].textContent = model.title;
    elements["model-description"].textContent = DESCRIPTIONS.custom;
    elements["rule-title"].textContent = "Imported custom rules";
    elements["custom-editor"].hidden = false;
    elements["growth-controls"].hidden = true;
    const matchingNeighborhood = Object.entries(NEIGHBORHOODS).find(
      ([, offsets]) => JSON.stringify(offsets) === JSON.stringify(data.neighborhood)
    );
    elements["custom-neighborhood"].querySelector('option[value="imported"]').disabled =
      matchingNeighborhood !== undefined;
    elements["custom-neighborhood"].value = matchingNeighborhood?.[0] ?? "imported";
    renderStateEditor();
    renderRules();
    updateRuleSummary();
    render();
    setStatus("Configuration imported.");
  } catch (error) {
    setStatus(`Could not import configuration: ${error.message}`);
  } finally {
    elements.import.value = "";
  }
}

elements.model.addEventListener("change", () => applyPreset(elements.model.value));
elements.run.addEventListener("click", run);
elements.step.addEventListener("click", () => {
  stop();
  advance();
  setStatus(`Advanced to generation ${generation}.`);
});
elements.reset.addEventListener("click", () => {
  stop();
  initializeGrid();
  setStatus("Model reset to its starting pattern.");
});
elements.clear.addEventListener("click", () => {
  stop();
  grid = createGrid(width, height);
  generation = 0;
  render();
  setStatus("Grid cleared.");
});
elements.randomize.addEventListener("click", () => {
  stop();
  randomizeGrid();
});
elements["apply-size"].addEventListener("click", () => {
  stop();
  updateGridSize();
});
elements["resize-grid"].addEventListener("pointerdown", startGridResize);
elements["resize-grid"].addEventListener("pointermove", moveGridResize);
elements["resize-grid"].addEventListener("pointerup", finishGridResize);
elements["resize-grid"].addEventListener("pointercancel", finishGridResize);
elements["resize-grid"].addEventListener("keydown", (event) => {
  const currentWidth = elements.grid.parentElement.getBoundingClientRect().width;
  if (event.key === "ArrowLeft" || event.key === "ArrowDown") {
    event.preventDefault();
    resizeGridDisplay(currentWidth - 24);
  } else if (event.key === "ArrowRight" || event.key === "ArrowUp") {
    event.preventDefault();
    resizeGridDisplay(currentWidth + 24);
  } else if (event.key === "Home") {
    event.preventDefault();
    resetGridDisplaySize();
  }
});
window.addEventListener("resize", updateResizeLabel);
elements.speed.addEventListener("input", () => {
  elements["speed-value"].textContent = `${elements.speed.value} steps/s`;
  if (timer !== null) {
    stop();
    run();
  }
});
elements.probability.addEventListener("change", () => {
  const value = Number(elements.probability.value);
  if (!Number.isFinite(value) || value < 0 || value > 1) {
    setStatus("Growth chance must be between 0 and 1.");
    elements.probability.value = "1";
  } else if (modelName === "growth") {
    rules[0].probability = value;
  }
});
elements.grid.addEventListener("pointerdown", pointerDown);
elements.grid.addEventListener("pointermove", pointerMove);
elements.grid.addEventListener("pointerup", pointerUp);
elements.grid.addEventListener("pointercancel", pointerCancel);
elements.grid.addEventListener("pointerleave", () => {
  if (pointerCell < 0) {
    cursorCell = -1;
    render();
  }
});
elements.grid.addEventListener("keydown", (event) => {
  let row = cursorCell < 0 ? 0 : Math.floor(cursorCell / width);
  let column = cursorCell < 0 ? 0 : cursorCell % width;
  if (event.key === "ArrowUp") row = Math.max(0, row - 1);
  else if (event.key === "ArrowDown") row = Math.min(height - 1, row + 1);
  else if (event.key === "ArrowLeft") column = Math.max(0, column - 1);
  else if (event.key === "ArrowRight") column = Math.min(width - 1, column + 1);
  else if (event.key === "Enter") {
    event.preventDefault();
    stop();
    cycleCell(cursorCell < 0 ? 0 : cursorCell);
    return;
  } else if (event.key === " ") {
    event.preventDefault();
    stop();
    paint(cursorCell < 0 ? 0 : cursorCell);
    return;
  } else return;
  event.preventDefault();
  cursorCell = row * width + column;
  render();
});
elements["add-state"].addEventListener("click", addNewState);
elements["remove-state"].addEventListener("click", removeLastState);
elements["add-rule"].addEventListener("click", addRule);
elements["growth-neighborhood"].addEventListener("change", updateGrowthRule);
elements["growth-condition"].addEventListener("change", updateGrowthRule);
elements["growth-threshold"].addEventListener("input", updateGrowthRule);
elements.export.addEventListener("click", downloadConfig);
elements.import.addEventListener("change", () => importConfig(elements.import.files[0]));

elements.boundary.addEventListener("change", () => {
  model.boundary = elements.boundary.value;
  updateRuleSummary();
});
elements["update-mode"].addEventListener("change", () => {
  model.updateMode = elements["update-mode"].value;
  updateRuleSummary();
});
elements["freeze-edges"].addEventListener("change", () => {
  model.freezeEdges = elements["freeze-edges"].checked;
  updateRuleSummary();
});
elements["custom-neighborhood"].addEventListener("change", () => {
  const neighborhood = NEIGHBORHOODS[elements["custom-neighborhood"].value];
  if (neighborhood) {
    model.neighborhood = neighborhood.map(([row, column]) => [row, column]);
  }
});
elements.states.addEventListener("change", () => {
  updateRuleSummary();
});

elements.model.value = modelName;
elements.columns.value = String(width);
elements.rows.value = String(height);
elements["speed-value"].textContent = `${elements.speed.value} steps/s`;
applyPreset(modelName);
updateResizeLabel();
