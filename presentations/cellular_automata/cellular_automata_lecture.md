# Cellular Automata in Architecture & Urban Morphogenesis
**Master-Level Lecture — Presentation Draft (revised)**
*Course module: Generative Systems, Complexity & Computational Design (`AH.OUTAP-2`)*

---

## Lecture Overview

| Module | Title                                         | Slides | Duration | Core focus                                                                 |
| :----- | :-------------------------------------------- | :----: | :------: | :------------------------------------------------------------------------- |
| **1**  | **History: from self-reproduction to cities** |  1–5   |  15 min  | Ulam, von Neumann, Conway, Wolfram, Tobler, Batty, Frazer                  |
| **2**  | **Formal concepts**                           |  6–10  |  20 min  | Lattice, states, neighbourhood, rule, boundary, update scheme              |
| **3**  | **Applications in architecture & urbanism**   | 11–14  |  15 min  | Facades, massing, urban growth models, segregation                         |
| **4**  | **Computational lab: the course scripts**     | 15–20  |  30 min  | Live runs of `00`–`03` from `src/cellular_automata` (+ optional drafts)     |
| **5**  | **Critical reflection & studio exercises**    | 21–23  |  10 min  | Limits of pure CA, hybrid models, exercises                                |

> **How to use this draft.** Each slide lists its content and speaker notes. Script links point to
> [`src/cellular_automata`](../../src/cellular_automata). All figures are generated from the course
> scripts by [`make_figures.py`](make_figures.py) (`uv run python presentations/cellular_automata/make_figures.py`),
> so they always match the code the students will run.

---

# Module 1: History

## Slide 1: Title — From Top-Down Composition to Bottom-Up Emergence
* **Subtitle:** Cellular automata: theory, generative mechanisms and applications in architecture and urban design.
* **Key question:** *Can coherent spatial form emerge from simple, purely local rules, without a master plan?*
* **Visual:** Split screen: a top-down master plan (e.g. Le Corbusier's *Plan Voisin*, 1925) vs. an
  organically grown settlement (e.g. a medina), next to a growth pattern from Figure 2.
* **Speaker notes:**
  * Conventional design works *top-down*: the global form is conceived first and then subdivided.
  * Many settlements grew *bottom-up*: many local decisions add up to a recognisable global order (**emergence**).
  * Caution: the medina is a metaphor here. Real informal settlements follow social, legal and
    topographic constraints, not a single local rule.

---

## Slide 2: Origins (1940s–1960s)
```mermaid
flowchart LR
    A["1940s: S. Ulam & J. von Neumann<br/>lattice models, self-reproduction"] --> B["1962: Ulam<br/>growth of figures from a seed"]
    B --> C["1966: von Neumann (ed. Burks)<br/>Theory of Self-Reproducing Automata"]
    C --> D["1969: K. Zuse<br/>Rechnender Raum"]
    D --> E["1970: J. H. Conway<br/>Game of Life"]
```

* **Stanisław Ulam (Los Alamos, 1940s):** studied the growth of patterns on a discrete lattice and
  suggested the lattice as a setting for von Neumann's work.
* **John von Neumann (late 1940s–early 1950s):** designed a 2-D cellular automaton with **29 states**
  that contains a *universal constructor*, a configuration able to build a copy of itself.
  The work was completed and published after his death by A. W. Burks (1966).
* **Ulam (1962):** "growth of figures": starting from one cell, a cell is added when it touches
  **exactly one** existing cell. This is precisely the rule `develop_vonneuman_eq` (n = 1, p = 1) of
  our script `02_basic_growth.py`, today called the *Ulam–Warburton automaton*.
* **Konrad Zuse (1969):** *Rechnender Raum* (*Calculating Space*): speculated that physics itself
  could be a cellular automaton.
* **Speaker notes:**
  * Von Neumann showed that self-reproduction is possible in a purely discrete, logical system of
    locally interacting cells. It does not need biology, only information and local rules.
  * The direct line from Ulam's 1962 rule to our own code is a good hook for the lab part.

---

## Slide 3: Conway's *Game of Life* (1970)
![Game of Life: random start, generation 10 and generation 100](figures/fig4_game_of_life.png)

* Popularised by Martin Gardner, *Scientific American*, October 1970.
* **Zero-player game:** the initial configuration fully determines the future.
* **Rules (Moore neighbourhood, s = number of live neighbours):**
  1. **Survival:** a live cell with s ∈ {2, 3} stays alive.
  2. **Death:** a live cell with s < 2 (*isolation*) or s > 3 (*overcrowding*) dies.
  3. **Birth:** a dead cell with s = 3 becomes alive.
* **Emergent structures:** still lifes (block, beehive), oscillators (blinker, pulsar), spaceships
  (glider), glider guns (Gosper, 1970).
* **Computational universality:** Life can simulate any computer (Berlekamp, Conway & Guy, 1982).
* **Script:** [`00_game_of_life.py`](../../src/cellular_automata/00_game_of_life.py) — functions
  `new_value` and `update`; cells outside the grid count as dead.
* **Speaker notes:**
  * Conway's vocabulary (isolation, overcrowding, birth) reads like urban sociology. Use it, but
    point out that this is an analogy, not a model of cities.
  * Run the script: a random 100 × 100 grid quickly collapses into isolated still lifes, oscillators
    and a few gliders (Figure 4). Most of the initial "population" dies.

---

## Slide 4: Wolfram's Elementary CA and the Four Classes (1983–2002)
![Elementary cellular automata: examples of Wolfram's four classes](figures/fig6_wolfram_classes.png)

* **Elementary CA (1-D):** two states, neighbourhood of 3 cells ⇒ 2³ = 8 local configurations ⇒
  2⁸ = **256 rules**, numbered 0–255 (Wolfram, 1983).
* **Four behavioural classes** (Wolfram, 1984), observed from *random* initial conditions:
  * **Class 1 — homogeneous:** everything dies out or becomes uniform (e.g. Rule 0, Rule 160).
  * **Class 2 — periodic:** separated stable or oscillating structures (e.g. Rule 4, Rule 108).
  * **Class 3 — chaotic:** aperiodic, random-looking patterns (e.g. **Rule 30**, **Rule 90**).
  * **Class 4 — complex:** localised structures that move and interact (e.g. **Rule 110**,
    proven computationally universal by M. Cook, 2004).
* **Note on Rule 90:** from random initial conditions it is class 3. From a *single* live cell it
  draws the Sierpiński triangle (last panel). Behaviour depends on the initial condition too.
* **Built example:** the cladding of **Cambridge North railway station** (UK, 2017) uses a
  Rule 30 pattern. The pigmentation of the *Conus textile* shell *resembles* class-3 patterns
  such as Rule 30.
* **Speaker notes:**
  * The classification is qualitative and was later criticised as informal, but it is a useful
    vocabulary for students.
  * Design discussion: class 2 gives rhythm and repetition, class 3 gives texture/noise, class 4 is
    where structure and surprise coexist. (This mapping is an interpretation, not a result.)

---

## Slide 5: CA in Geography, Urbanism and Architecture
* **Geography and urban modelling**
  * **T. Schelling (1971):** segregation emerges from mild individual preferences. The original
    model moves agents on a checkerboard and is a precursor of both CA and agent-based models.
  * **W. Tobler (1979), *Cellular Geography*:** proposed CA as a framework for geographic change.
  * **H. Couclelis (1985):** CA as a framework for micro–macro dynamics in geography.
  * **R. White & G. Engelen (1993):** constrained CA for urban land use, producing fractal urban form.
  * **K. Clarke et al. (1997):** the SLEUTH urban growth model, applied to the San Francisco Bay Area.
  * **M. Batty & P. Longley (1994),** *Fractal Cities*; **M. Batty (2005),** *Cities and Complexity*
    — the main source for several course scripts.
* **Architecture**
  * **J. Frazer (1995),** *An Evolutionary Architecture* (AA): evolutionary and cellular models of
    form, including physical "self-organising" models built with AA students.
  * **P. Coates et al. (1996):** CA to explore bottom-up architectonic rules (3-D voxel CA).
  * **R. Krawczyk (2002):** architectural interpretation of CA, stacking 2-D generations into 3-D form.
  * **C. Herr & T. Kvan (2007):** adapting CA to support the design process.
* **Related, but not CA:** Christopher Alexander, *Notes on the Synthesis of Form* (1964) and
  *A Pattern Language* (1977) — rule-based, relational thinking about design, but no automata.

---

# Module 2: Formal Concepts

## Slide 6: The Components of a Cellular Automaton
A CA is commonly described by four components, plus a boundary rule and an initial state.
(Definitions in the literature vary: some list a 4-tuple, others include the boundary in the lattice.)

| Component                 | Meaning                                         | Architectural / urban reading                       | In the course scripts                                                  |
| :------------------------ | :---------------------------------------------- | :-------------------------------------------------- | :--------------------------------------------------------------------- |
| **L** — lattice           | regular arrangement of cells                    | parcel grid, voxel grid, structural bays            | `SHAPE = (101, 101)`, a NumPy array                                     |
| **S** — states            | values a cell can take                          | built / empty, land use, age, potential             | `{0, 1}` (`00`, `01`, `02`), `[0, 1]` age (`03`)                        |
| **N** — neighbourhood     | cells that influence a cell                     | adjacency, frontage, visibility                     | `develop_moore_eq`, `develop_vonneuman_eq`, … (`02`)                    |
| **f** — transition rule   | new state from the current state and neighbours | growth rule, zoning rule, preference                | `new_value` (`00`), `update` (`01`), `develop_*` (`02`, `03`)           |
| **B** — boundary          | what lies beyond the edge of the grid           | site boundary, river, or "endless" plane            | dead cells (`00`), frozen edge (`01`), 2-cell empty margin (`02`, `03`) |

*s<sub>i,j</sub>(t+1) = f( s<sub>i,j</sub>(t), { s<sub>u,v</sub>(t) : (u,v) ∈ N(i,j) } )*

---

## Slide 7: Lattices and State Spaces
* **Lattice dimension**
  * **1-D + time → 2-D image:** each row is one generation (Figure 6). Used for friezes, screens,
    facade patterns.
  * **2-D:** plans, land-use maps. **2-D + time → 3-D:** stacking generations as floors (Krawczyk).
  * **3-D voxels:** volumetric aggregation (Coates).
  * Lattices need not be square: hexagonal, triangular and irregular (Voronoi, graph-based) CA exist.
* **State spaces**
  * **Binary** {0, 1}: empty / built — [`02_basic_growth.py`](../../src/cellular_automata/02_basic_growth.py).
  * **Graded** [0, 1]: age of a building, decreasing by 1 / `MAX_AGE` per step —
    [`03_basic_growth_aging.py`](../../src/cellular_automata/03_basic_growth_aging.py).
  * **Several layers per cell:** a binary development layer coupled to a continuous potential layer
    in [0, 1] — [`drafts/field_based_automata.py`](../../src/cellular_automata/drafts/field_based_automata.py).

---

## Slide 8: Neighbourhoods
![The six neighbourhoods of 02_basic_growth.py (dark: the cell, blue: its neighbours)](figures/fig1_neighbourhoods.png)

* **Symmetric under 90° rotation** (no preferred direction):
  1. **von Neumann (4):** N, S, W, E — shared walls / street frontage.
  2. **Moore (8):** the full 3 × 3 ring — general proximity.
  3. **Moore–von Neumann (12):** Moore plus the four cells at distance 2 along the axes. Because it
     reaches two cells away, the scripts leave a 2-cell margin at the grid edge.
  4. **Diagonal von Neumann (4):** corners only. Growth from one seed can only reach cells with the
     same parity of *i + j*, which gives a checkerboard texture.
* **Not rotation-symmetric** (direction matters):
  5. **"H" (6):** left and right columns — symmetric left/right and up/down, but horizontal and
     vertical directions are treated differently.
  6. **Asymmetric (6):** Moore without the two right-hand corners. The only neighbourhood here that
     treats left and right differently; it produces a lopsided form (Figure 2).
* **Speaker notes:** directional neighbourhoods are a simple way to encode orientation (sun, slope,
  prevailing wind) into a rule. That is an interpretation students can explore, not a built-in feature.

---

## Slide 9: Transition Rules — Exact vs. Threshold, Deterministic vs. Stochastic
![Growth from a single seed after 45 steps](figures/fig2_basic_growth.png)

* **Growth rule of `02_basic_growth.py`** (developed cells stay developed; s = number of developed
  neighbours; ξ = uniform random number in [0, 1)):

  $$s_{i,j}(t+1) = \begin{cases} 1 & \text{if } s_{i,j}(t) = 1 \\ 1 & \text{if } s_{i,j}(t) = 0,\ \text{condition on } s \text{ holds and } \xi < p \\ 0 & \text{otherwise} \end{cases}$$

  * `*_eq`: condition is *s = n* (exactly n neighbours).
  * `*_le`: condition is *0 < s ≤ n* (between one and n neighbours).
* **Why "exactly one" makes ornaments:** a cell that touches two or more developed cells can never
  be developed afterwards (in this model cells never disappear, so its count can only grow).
  Gaps are preserved and the pattern stays porous and self-similar (top row of Figure 2).
* **Deterministic (p = 1) vs. stochastic (p < 1):**
  * p = 1: the form inherits the symmetry of the neighbourhood (square for Moore, diamond for
    von Neumann, lopsided for the asymmetric neighbourhood).
  * p < 1: randomness breaks the symmetry and the form becomes irregular and compact (bottom right).

---

## Slide 10: Update Schemes and Boundary Conditions
![Cell-based Schelling model: in-place vs. synchronous updating from the same initial state](figures/fig5_schelling.png)

* **Synchronous updating (the classical definition):** all cells compute their new state from a
  snapshot of time *t* (`new_cells = cells.copy()`). Used in `00`, `02`, `03`.
* **Asynchronous / in-place updating:** cells are updated one after another and immediately see
  their neighbours' new values. This is a legitimate modelling choice, but the result depends on
  the visiting order. `01_schelling_cell.py` updates in place by default (`SYNCHRONOUS = False`).
  Compare in Figure 5: the row-by-row sweep produces diagonally stretched clusters and freezes
  within a few steps, while the synchronous version gives rounder clusters.
* **Boundary conditions:**
  1. **Dead / empty outside:** `00_game_of_life.py` treats cells outside the grid as dead (edge cells
     have 5 neighbours, corners 3).
  2. **Frozen edge:** `01_schelling_cell.py` never updates the outer ring of cells.
  3. **Empty margin:** `02`/`03` update only `range(2, SHAPE[0] - 2)`, because the largest
     neighbourhood reaches two cells away.
  4. **Periodic (torus):** the left edge touches the right edge, e.g. with `(i + 1) % rows` or
     `np.roll`. Models an "endless" homogeneous plane. Not used in the current scripts — a good exercise.

---

# Module 3: Applications

## Slide 11: Scales of Application
```mermaid
flowchart TD
    CA["Cellular automata in the built environment"]
    CA --> B["Component & facade<br/>(1-D / 2-D)"]
    CA --> A["Building & massing<br/>(2-D + t / 3-D)"]
    CA --> U["Urban & regional<br/>(2-D, often + agents)"]
    B --> B1["Patterns for screens and cladding<br/>(elementary CA, e.g. Rule 30)"]
    A --> A1["Voxel aggregation<br/>(Coates, Frazer)"]
    A --> A2["Generations stacked as floors<br/>(Krawczyk)"]
    U --> U1["Urban growth & land use<br/>(White & Engelen, SLEUTH, Batty)"]
    U --> U2["Segregation<br/>(Schelling)"]
    U --> U3["Fractal growth<br/>(DLA, Batty & Longley)"]
```

---

## Slide 12: Building Scale — Massing, Voxels and Porosity
* **Time as height (2-D + t → 3-D):** each generation *t* of a 2-D CA can be read as floor *z = t*.
  Rules that keep cells developed give terraced, growing masses; rules with death (Game of Life,
  aging) give cantilevers and voids that must then be checked structurally.
* **3-D voxel CA:** aggregation of units in three dimensions; the rule controls density and porosity.
* **Formal precedents** (designed conventionally, *not* generated by CA, but useful references for
  modular, cellular aesthetics): Moshe Safdie, *Habitat 67* (Montreal); Sou Fujimoto,
  *Serpentine Pavilion* (London, 2013); MVRDV, *Valley* (Amsterdam, 2022).
* **Porosity through exact rules:** the `*_eq` rules of `02_basic_growth.py` never fill a cell that
  touches two developed cells (Slide 9). This keeps open "courtyards" in the pattern — a starting
  point for discussing light and ventilation, not a guarantee of them.

---

## Slide 13: Facades and Envelopes
* **1-D CA as pattern generators:** each generation becomes one row of perforations, bricks or
  panels. Built example: **Cambridge North station** (2017), Rule 30 cladding.
* **Making rules respond to the environment (idea for studio work):** let the growth probability *p*
  or the threshold *n* vary across the facade with a map of solar exposure or required daylight.
  Higher exposure → denser shading; higher daylight demand → more openings.
* **Discrete construction:** CA lattices map naturally to discrete units (bricks, CLT modules,
  precast panels, robotic assembly). The mapping still has to respect structure and tolerances.

---

## Slide 14: Urban Scale — Growth, Fractals and Segregation
* **Batty's view of cities:** cities as complex systems that grow from the bottom up, far from
  equilibrium, through local decisions, feedback and diffusion.
* **Three families of urban CA:**
  1. **Constrained / land-use CA:** transition potentials depend on neighbourhood, suitability,
     accessibility and zoning (White & Engelen, 1993; SLEUTH, Clarke et al., 1997).
  2. **Fractal growth:** diffusion-limited aggregation (DLA; Witten & Sander, 1981), where random
     walkers stick to a growing cluster and form branching, tree-like forms with fractal dimension
     ≈ 1.7. Batty & Longley (1994) compared this with urban form.
  3. **Segregation:** Schelling's model and its cell-based variants
     ([`01_schelling_cell.py`](../../src/cellular_automata/01_schelling_cell.py)).
* **Speaker notes:** real urban CA models are calibrated on land-use maps; the course scripts are
  deliberately minimal and serve to show mechanisms, not to predict.

---

# Module 4: Computational Lab

## Slide 15: The Course Scripts
All scripts run on their own: `uv run python src/cellular_automata/<script>.py`. Parameters are
named constants at the top of each file; closing the window stops a run.

| Script | Model | Mechanism | Lesson |
| :--- | :--- | :--- | :--- |
| [`00_game_of_life.py`](../../src/cellular_automata/00_game_of_life.py) | Conway's Game of Life | birth s = 3, survival s ∈ {2, 3} | complex dynamics from three rules |
| [`01_schelling_cell.py`](../../src/cellular_automata/01_schelling_cell.py) | cell-based Schelling model | majority of 8 neighbours, tie → unchanged | self-organisation, update order |
| [`02_basic_growth.py`](../../src/cellular_automata/02_basic_growth.py) | growth from one seed | 6 neighbourhoods, `_eq` / `_le`, probability *p* | neighbourhood → form; symmetry breaking |
| [`03_basic_growth_aging.py`](../../src/cellular_automata/03_basic_growth_aging.py) | growth with aging | cells lose 1 / `MAX_AGE` per step and die | renewal; no final form |
| [`drafts/field_based_automata.py`](../../src/cellular_automata/drafts/field_based_automata.py) | development + potential field | edge cells lose potential (× `RHO`) while waiting | coupling of state and field |
| [`drafts/local_diffusion_contact.py`](../../src/cellular_automata/drafts/local_diffusion_contact.py) | agents: random walk + settling | agent settles when ≥ `THOLD` agents are nearby | agent-based aggregation |

---

## Slide 16: Example 1 — Game of Life (`00_game_of_life.py`)
* Run from a random start (Figure 4). Ask students to identify still lifes, oscillators and gliders.
* Code to show: `new_value` implements the three rules in five lines; `update` treats the interior,
  edges and corners separately (5 and 3 neighbours at edges and corners).
* **Questions:** What happens to a glider when it reaches the edge? How would a periodic boundary
  change that?

---

## Slide 17: Example 2 — Cell-Based Segregation (`01_schelling_cell.py`)
* **Rule** (s = number of neighbours of kind 1 among 8): s ≥ 5 → 1; s ≤ 3 → 0; s = 4 → unchanged.
* From a random 50/50 mixture, large homogeneous areas form within a few steps (Figure 5).
* **Important distinction:** this cell-based version is a **majority rule**: every cell adopts the
  local majority. Schelling's original point was stronger: segregation emerges even when agents
  only want a *minority* of similar neighbours (e.g. ≥ 1/3) and *move* when unsatisfied. The
  cell-based model shows self-organisation, but with strong rather than mild preferences.
* **Experiment:** set `SYNCHRONOUS = True` and compare (Slide 10).

---

## Slide 18: Example 3 — Growth from a Single Seed (`02_basic_growth.py`)
![Growth from a single seed after 45 steps](figures/fig2_basic_growth.png)

* **Choose:** `RULE` (any `develop_*` function), `N`, `PROB`. The script's default is
  `develop_moore_eq`, `N = 1`, `PROB = 1` (deterministic); try `PROB = 0.25` or `0.01` for slow,
  irregular growth.
* **Observations (Figure 2):**
  * **von Neumann, s = 1, p = 1:** diamond-shaped, self-similar ornament (Ulam 1962).
  * **Moore, s = 1, p = 1:** square ornament with nested, self-similar sub-squares.
  * **Moore–von Neumann:** octagonal form with diagonal "streets".
  * **Diagonal von Neumann:** square with a checkerboard texture (parity effect, Slide 8).
  * **"H":** square ornament similar to Moore, with a different internal texture.
  * **Asymmetric:** lopsided form — the missing right-hand corners make growth direction-dependent.
  * **Moore, p = 0.25:** symmetry is lost; a compact, irregular, porous patch.
  * **Moore `_le`, n = 2, p = 0.25:** denser, rounder patch — the threshold rule allows infill.
* **Speaker notes:** the deterministic patterns are self-similar, but avoid quoting a fractal
  dimension unless it is measured (e.g. by box counting). The value ≈ 1.7 belongs to DLA, not to
  these rules.

---

## Slide 19: Example 4 — Growth with Aging (`03_basic_growth_aging.py`)
![Growth with aging: deterministic (top) and stochastic (bottom) growth](figures/fig3_aging.png)

* **Mechanism:** a new cell gets value 1; each step a developed cell loses 1 / `MAX_AGE`
  (default `MAX_AGE = 5`) and becomes empty again after `MAX_AGE` steps; the seed is kept active.
  ```python
  if cells[r, c] == 0:
      new_cells[r, c] = RULE(cells, r, c, N, prob=PROB)   # possible new development
  else:
      new_cells[r, c] -= aging_step                       # the cell ages
  if new_cells[r, c] < 1e-9:
      new_cells[r, c] = 0                                 # numerical clean-up
  ```
  White = new, grey = aging, black = empty.
* **How the rule interacts with aging:** the rule sums the *values* of the neighbours. With
  `develop_moore_eq` and n = 1, a cell is developed when its neighbours add up to exactly 1 —
  typically one brand-new neighbour and nothing else. Aging neighbours add to the sum and therefore
  *block* development until they have died.
* **Result:** development keeps spreading outwards while the inside is cleared and rebuilt, so
  there is no final form. With p = 1 the pattern stays symmetric; with p = 0.75 it becomes irregular.
* **Urban reading:** construction, obsolescence and renewal cycles — a metaphor, since real
  building lifetimes vary and demolition is not automatic.

---

## Slide 20 (optional): Draft Models — Fields and Agents
![Left/middle: field-based growth (RHO = 0.4). Right: settled agents of the local diffusion model](figures/fig7_drafts.png)

* **[`drafts/field_based_automata.py`](../../src/cellular_automata/drafts/field_based_automata.py):**
  each empty cell next to development loses potential (`pot ← RHO · pot`) and is developed with
  probability equal to its potential. Cells that are passed over become ever less likely to be
  developed. The result is a compact patch with holes; the potential map (middle) records which
  cells "missed their chance".
* **[`drafts/local_diffusion_contact.py`](../../src/cellular_automata/drafts/local_diffusion_contact.py)**
  (after Batty, 2005): 2,000 agents perform random jumps; an agent settles when at least `THOLD = 4`
  other agents are in its 3 × 3 surroundings. With these parameters almost all agents settle into
  **many small, scattered clusters** (right). This is density-driven aggregation, not DLA: it does
  not produce branching corridors.
* **Speaker notes:** these scripts are drafts; use them as an outlook on multi-layer and agent-based
  models.

---

# Module 5: Critical Reflection & Studio Brief

## Slide 21: Limits of Pure CA in Architecture
> **Why can't we simply extrude a CA grid into a building?**
> Students must distinguish a **generative diagram** from **architecture**.

1. **Grid geometry:** square lattices impose orthogonal geometry and grid artefacts (e.g. square or
   diamond growth). Other lattices exist, but site, structure and circulation are not orthogonal grids.
2. **Locality:** a cell only sees its neighbours (radius 1 or 2). Global requirements — structure,
   egress distances, transport networks, daylight — cannot be checked locally.
3. **Undifferentiated states:** a binary state does not distinguish a bedroom, a core and a plaza.
4. **Calibration and meaning:** without data, rules and parameters are arbitrary; similar-looking
   patterns can come from very different rules.

---

## Slide 22: Hybrid Approaches
* **Multi-layer / field-coupled CA:** discrete states coupled with continuous fields (potential,
  accessibility, solar exposure) — cf. `drafts/field_based_automata.py`, constrained urban CA.
* **Evolutionary CA:** a genetic algorithm searches for rule parameters (neighbourhood weights,
  thresholds) that satisfy global criteria such as density, daylight or floor area (Frazer, 1995).
* **CA + agents:** the CA represents the slowly changing built fabric; agents represent people,
  movement and decisions (Batty, 2005; cf. `drafts/local_diffusion_contact.py`).

---

## Slide 23: Studio Exercises
1. **Exercise A — Site constraints (`02_basic_growth.py`):** add a second array `site` that marks
   cells which may never be developed (river, monument, protected green). Change the main loop so
   that these cells stay empty, and compare how each neighbourhood flows around the obstacles.
   *Extension:* replace the constant `PROB` with a map of probabilities (e.g. higher near a street).
2. **Exercise B — Heritage (`03_basic_growth_aging.py`):** cells that have ≥ 3 developed neighbours
   when they reach a certain age become permanent (they stop aging). How does the "historic core"
   change the dynamics of renewal?
3. **Exercise C — Mixing (`01_schelling_cell.py`):** introduce a third state `2` (public space /
   mixed use) that never changes and counts as "half similar" to both groups. What fraction and
   distribution of such cells prevents large homogeneous areas?
4. **Exercise D — Update order (`00`, `01`):** implement a periodic boundary in `00_game_of_life.py`,
   and compare synchronous and in-place updating in `01_schelling_cell.py`. Which results depend on
   these "technical" choices?

---

## References
1. Batty, M. (2005). *Cities and Complexity: Understanding Cities with Cellular Automata, Agent-Based Models, and Fractals*. MIT Press.
2. Batty, M., & Longley, P. (1994). *Fractal Cities: A Geometry of Form and Function*. Academic Press.
3. Berlekamp, E. R., Conway, J. H., & Guy, R. K. (1982). *Winning Ways for Your Mathematical Plays*, Vol. 2. Academic Press.
4. Clarke, K. C., Hoppen, S., & Gaydos, L. (1997). A self-modifying cellular automaton model of historical urbanization in the San Francisco Bay area. *Environment and Planning B*, 24(2), 247–261.
5. Coates, P., Healy, N., Lamb, C., & Voon, W. L. (1996). The use of cellular automata to explore bottom-up architectonic rules. *Eurographics UK Chapter, 14th Annual Conference*.
6. Cook, M. (2004). Universality in elementary cellular automata. *Complex Systems*, 15(1), 1–40.
7. Couclelis, H. (1985). Cellular worlds: a framework for modeling micro–macro dynamics. *Environment and Planning A*, 17(5), 585–596.
8. Frazer, J. (1995). *An Evolutionary Architecture*. Architectural Association, London.
9. Gardner, M. (1970). Mathematical Games: The fantastic combinations of John Conway's new solitaire game "life". *Scientific American*, 223(4), 120–123.
10. Herr, C. M., & Kvan, T. (2007). Adapting cellular automata to support the architectural design process. *Automation in Construction*, 16(1), 61–69.
11. Krawczyk, R. J. (2002). Architectural interpretation of cellular automata. *Generative Art 2002*, Milan.
12. Schelling, T. C. (1971). Dynamic models of segregation. *Journal of Mathematical Sociology*, 1(2), 143–186.
13. Tobler, W. R. (1979). Cellular geography. In S. Gale & G. Olsson (Eds.), *Philosophy in Geography* (pp. 379–386). Reidel.
14. Ulam, S. (1962). On some mathematical problems connected with patterns of growth of figures. *Proceedings of Symposia in Applied Mathematics*, 14, 215–224. AMS.
15. von Neumann, J. (1966). *Theory of Self-Reproducing Automata* (A. W. Burks, Ed.). University of Illinois Press.
16. White, R., & Engelen, G. (1993). Cellular automata and fractal urban form: a cellular modelling approach to the evolution of urban land-use patterns. *Environment and Planning A*, 25(8), 1175–1199.
17. Witten, T. A., & Sander, L. M. (1981). Diffusion-limited aggregation, a kinetic critical phenomenon. *Physical Review Letters*, 47(19), 1400–1403.
18. Wolfram, S. (1983). Statistical mechanics of cellular automata. *Reviews of Modern Physics*, 55(3), 601–644.
19. Wolfram, S. (1984). Universality and complexity in cellular automata. *Physica D*, 10(1–2), 1–35.
20. Wolfram, S. (2002). *A New Kind of Science*. Wolfram Media.
