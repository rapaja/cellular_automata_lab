# Cellular Automata in Architecture & Urban Morphogenesis
**Master-Level Lecture Presentation Draft**  
*Course Module: Generative Systems, Complexity & Computational Design (`AH.OUTAP-2`)*

---

## Lecture Overview & Pedagogical Structure

| Module | Title                                             | Slides | Suggested Duration | Core Focus & Scripts Used                                                                          |
| :----- | :------------------------------------------------ | :----: | :----------------: | :------------------------------------------------------------------------------------------------- |
| **1**  | **Historical Introduction & Paradigm Shift**      |  1–5   |       15 min       | Ulam, von Neumann, Conway, Schelling, Wolfram, Frazer, Batty                                       |
| **2**  | **Formal Theory & Basic Concepts**                |  6–10  |       20 min       | 5-Tuple $\langle L, S, N, f, B \rangle$, Neighborhood topologies, Synchronous vs. Stochastic rules |
| **3**  | **Applications in Architecture & Urbanism**       | 11–14  |       20 min       | Building massing, 3D voxels, facade porosity, urban sprawl & polycentricity                        |
| **4**  | **Computational Lab: The `Arhitektura` Codebase** | 15–21  |       25 min       | Live walkthrough of 6 model families from `Arhitektura/` & `arh/`                                  |
| **5**  | **Critical Reflection, Hybrids & Studio Brief**   | 22–24  |       10 min       | Limitations of pure CA, Genetic-CA encodings, Agent-CA hybrids, Master studio tasks                |

> [!TIP]
> **How to Use This Draft:** Each slide below includes **Slide Visual / Layout**, **Core Bullet Points**, **Mathematical / Algorithmic Formulation**, and **Professor's Speaker Notes** (including exact pointers to which Python script in [`Arhitektura/`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura) to run live during the lecture).

---

# Module 1: Historical Introduction & Paradigm Shift

## Slide 1: Title Slide — From Top-Down Composition to Bottom-Up Emergence
* **Subtitle:** Cellular Automata: Theory, Generative Mechanisms, and Applications in Architecture & Urban Design
* **Key Question for Students:** *How can complex, adaptable architectural forms and self-organizing cities emerge from simple, purely local spatial rules without a central masterplan?*
* **Visual Layout:** Split-screen contrasting Le Corbusier's *Plan Voisin* (top-down deterministic masterplan) with an organic vernacular settlement (e.g., Marrakech medina or Venetian lagoon) alongside a 2D stochastic cellular growth simulation from [`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py).
* **Speaker Notes:**
  * Welcome students to the master-level module on Cellular Automata (CA).
  * Traditional architectural design operates *top-down*: the architect conceives the global form and subdivides it into parts.
  * Nature and vernacular cities operate *bottom-up*: local interactions between individual cells, plots, or inhabitants generate coherent global order (**emergence**).

---

## Slide 2: Origins of Cellular Automata (1940s–1970)
```mermaid
flowchart LR
    A["1940s: Stanislaw Ulam & John von Neumann\n(Crystal Growth & Self-Reproducing Automata)"] --> B["1970: John Horton Conway\n('Game of Life' — Emergence from 3 Rules)"]
    B --> C["1971: Thomas Schelling\n(Spatial Segregation & Urban Self-Organization)"]
    C --> D["1983–2002: Stephen Wolfram\n(1D Elementary CA & 'A New Kind of Science')"]
    D --> E["1995–2005: John Frazer & Michael Batty\n(Evolutionary Architecture & 'Cities and Complexity')"]
```

* **Stanislaw Ulam (Los Alamos, late 1940s):** Studied the growth of crystals on a discrete 2D lattice using simple recursive rules.
* **John von Neumann (1948–1952):** Combined Ulam's lattice with Turing's computability to design the **Universal Constructor**—a 29-state, 2D cellular automaton capable of self-reproduction.
* **Konrad Zuse (1969):** *Rechnender Raum* (*Calculating Space*)—proposed that physical space itself is a discrete grid of cellular automata.
* **Speaker Notes:**
  * Emphasize that Ulam's crystal-growth lattices are the direct ancestor of our course script [`SnowFlake.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/SnowFlake.py).
  * Von Neumann proved that biological-like complexity and reproduction do not require continuous differential equations—only discrete states and local communication.

---

## Slide 3: Conway's *Game of Life* (1970) & Universal Emergence
* **Published by Martin Gardner in *Scientific American* (Oct 1970).**
* **Zero-Player Game:** Initial state alone determines the entire future evolution on a 2D orthogonal grid.
* **Three Local Rules (Moore 8-cell neighborhood, $s = \sum \text{neighbors}$):**
  1. **Survival:** A live cell ($1$) with $s \in \{2, 3\}$ survives (*equilibrium density*).
  2. **Death:** A live cell with $s < 2$ dies of **underpopulation** (isolation); with $s > 3$ dies of **overcrowding** (congestion).
  3. **Birth:** An empty cell ($0$) with $s = 3$ becomes alive (*generative threshold*).
* **Emergent Taxonomy:**
  * *Still Lifes* (stable blocks/courtyards), *Oscillators* (blinker, pulsar), *Spaceships/Gliders* (translating patterns across space).
* **Course Code Reference:** [`game_of_life.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/game_of_life.py) (`new_value` & `update` functions).
* **Speaker Notes:**
  * Notice how Conway's metaphors—*underpopulation, overcrowding, birth*—already read like urban sociology!
  * Run [`game_of_life.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/game_of_life.py) briefly to show how a noisy $100 \times 100$ random matrix rapidly self-organizes into localized clusters and gliders.

---

## Slide 4: Wolfram's Classification & Complexity Classes (1983–2002)
* **Elementary Cellular Automata (1D):** Binary state $s_i \in \{0, 1\}$, 3-cell neighborhood $(s_{i-1}, s_i, s_{i+1}) \implies 2^3 = 8$ configurations $\implies 2^8 = 256$ possible rules.
* **Wolfram's Four Behavioral Classes:**
  * **Class I (Homogeneity):** Evolves to a uniform, static state (e.g., Rule 0, Rule 255). *Architectural equivalent: monotonous repetition.*
  * **Class II (Periodicity / Nested Fractals):** Stable or oscillating periodic structures and self-similar Sierpinski triangles (e.g., Rule 90). *Architectural equivalent: classical symmetry & modular rhythm.*
  * **Class III (Chaos / Aperiodicity):** Pseudo-random, turbulent patterns (e.g., **Rule 30**—found in *Conus textile* seashell pigmentation and used for facade perforation).
  * **Class IV (Edge of Chaos / Complex Localized Structures):** Propagating, interacting structures capable of universal computation (e.g., **Rule 110**, Conway's *Game of Life*). *Architectural equivalent: living urban fabric.*
* **Speaker Notes:**
  * Architecture is most interesting at **Class II (fractals)** and **Class IV (the edge of chaos)**—where order and unpredictability coexist.

---

## Slide 5: Pioneers of CA in Architecture & Urbanism
* **Christopher Alexander (1964–1977):** *Notes on the Synthesis of Form* & *A Pattern Language*—framed architecture as a system of relational, bottom-up generative rules.
* **Thomas Schelling (1971) & Tobler (1979):** *Cellular Geography*—demonstrated that macro-scale urban segregation and land-use clustering emerge from micro-scale neighborhood preferences.
* **John Frazer (1995):** *An Evolutionary Architecture* (Architectural Association, London)—physical and digital cellular models ("Universal Constructor") where cells respond to environmental stimuli and evolve via genetic algorithms.
* **Paul Coates (1996) & Robert Krawczyk (2002):** 3D voxel CA for spatial massing, structural envelopes, and circulation cores.
* **Michael Batty (2005):** *Cities and Complexity: Understanding Cities with Cellular Automata, Agent-Based Models, and Fractals* (MIT Press)—the primary theoretical foundation for our [`Arhitektura/`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura) script collection!

---

# Module 2: Formal Theory & Basic Concepts

## Slide 6: Mathematical Definition — The 5-Tuple of a Cellular Automaton
A Cellular Automaton is formally defined as a 5-tuple:

$$CA = \langle L, S, N, f, B \rangle$$

| Symbol  | Formal Component       | Architectural / Urban Interpretation                                                          | Code Representation in `Arhitektura/`                     |
| :-----: | :--------------------- | :-------------------------------------------------------------------------------------------- | :-------------------------------------------------------- |
| **$L$** | **Lattice (Grid)**     | Building voxel grid, structural bay, or city land-parcel matrix                               | `SHAPE = (101, 101)` in `numpy.ndarray`                   |
| **$S$** | **State Space**        | Void/Solid $\{0,1\}$, Land-use class, Building age $[0,1]$, or Potential $P \in \mathbb{R}^+$ | `cells[r, c]`, `Stanje`, `Potencijal`                     |
| **$N$** | **Neighborhood**       | Adjacent rooms, visual/daylight cone, street-connected parcels                                | `develop_moore_eq`, `susedstvo_VonNeumann`, etc.          |
| **$f$** | **Transition Rule**    | Zoning code, structural load transfer, morphogenetic growth rule                              | $s_{i,j}(t+1) = f(s_{i,j}(t), N_{i,j}(t))$                |
| **$B$** | **Boundary Condition** | Site plot limits, geographic barriers (rivers/walls), or periodic torus                       | Fixed border `range(2, SHAPE[0]-2)` or modulo `(i+1)%dim` |

---

## Slide 7: Lattice Topologies ($L$) & State Spaces ($S$)
* **Dimensionality of the Lattice:**
  * **1D Lattice extruded in time ($1\text{D} + t \to 2\text{D}$):** Generates 2D facade patterns, friezes, and acoustic/shading screens.
  * **2D Lattice ($2\text{D}$ plan or $2\text{D} + t \to 3\text{D}$ tower):** Urban land-use evolution, floorplan layout, or stacking 2D generations vertically into a 3D building mass.
  * **3D Voxel Lattice ($3\text{D}$):** True volumetric spatial configurations, cantilevers, courtyards, and structural porosity.
* **Discrete vs. Continuous State Spaces ($S$):**
  * **Binary ($S = \{0, 1\}$):** Unbuilt vs. Built ([`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py)).
  * **Multi-Valued / Continuous ($S \in [0, 1]$):**
    * **Cell Aging / Material Decay:** State decays by $\Delta = 1 / \text{MAX\_AGE}$ per step ([`basic_growth_aging.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/basic_growth_aging.py)).
    * **Coupled Dual-Layer States:** Binary development layer $D_{i,j}(t) \in \{0,1\}$ coupled with a continuous environmental/economic potential layer $P_{i,j}(t) \in \mathbb{R}^+$ ([`field_based_automata.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/field_based_automata.py), [`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py)).

---

## Slide 8: Neighborhood Topologies ($N$) in the `Arhitektura` Scripts
![Neighborhood Topologies Implemented in Arhitektura Scripts](/Users/rapaja/.gemini/antigravity/brain/12991dae-0f83-4d55-8cac-54797dbf822b/fig1_neighborhoods.png)

* **Isotropic (Direction-Independent) Neighborhoods:**
  1. **Von Neumann (4 cells):** Orthogonal cardinals $(i\pm 1, j), (i, j\pm 1)$ — [`develop_vonneuman_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L43-L45). Models street-frontage / shared-wall adjacency.
  2. **Moore (8 cells):** Orthogonal + diagonal $3\times 3$ ring — [`develop_moore_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L15-L26). Models full spatial proximity.
  3. **Extended Moore + Von Neumann (12 cells):** Adds $r=2$ axial reach $(i\pm 2, j), (i, j\pm 2)$ — [`develop_mvn_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L53-L68).
  4. **Diagonal Von Neumann (4 cells):** Corner-only contact $(i\pm 1, j\pm 1)$ — [`develop_dvn_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L113-L120). Produces checkerboard porosity.
* **Anisotropic / Directional Neighborhoods (Prevailing Wind, Solar Orientation, Topography):**
  5. **H-Neighborhood (6 cells):** Left and right vertical columns only — [`develop_h_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L89-L98).
  6. **Asymmetric (6 cells):** Biased westward/eastward growth — [`develop_asymmetric_eq`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L133-L142).
  7. **Sierpinski (3 cells) & Superblock (6 cells):** Triangular/block templates — [`susedstvo_Sierpinski`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInAPotential-Field.py#L61-L68), [`susedstvo_Superblock`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInAPotential-Field.py#L70-L77).

---

## Slide 9: Transition Rules ($f$) — Strict vs. Threshold, Deterministic vs. Stochastic
* **Strict Equality (`_eq`) vs. Cumulative Threshold (`_le`):**
  * **Strict Rule (`s == n`):** In [`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L15-L26), a cell develops *only* if it has **exactly** $n=1$ developed neighbor:
    $$s_{i,j}(t+1) = \begin{cases} 1 & \text{if } \sum_{(u,v) \in N_{i,j}} s_{u,v}(t) = n \\ 0 & \text{otherwise} \end{cases}$$
    *Architectural effect:* Preserves open courtyards, lightwells, and dendritic corridors because cells with $\ge 2$ neighbors are permanently blocked from infilling!
  * **Threshold Rule (`0 < s <= n`):** [`develop_moore_le`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L29-L40) allows denser infilling up to threshold $n$.
* **Deterministic (`prob = 1.0`) vs. Stochastic (`prob < 1.0`):**
  * Deterministic rules yield crystalline, symmetrical geometries mirroring the underlying neighborhood template.
  * Introducing a transition probability $p \in (0, 1)$ (`np.random.random() < prob`) breaks grid symmetry and models organic growth, informal settlements, and material heterogeneity.

---

## Slide 10: Synchronous Updating & Boundary Conditions ($B$)
* **The Golden Rule of Synchronous CA Updating:**
  * All cells must compute their next state $t+1$ from a frozen snapshot of state $t$ (`ncells = cells.copy()`).
  * *Why?* Updating `cells` in-place during a nested `for r ... for c ...` loop creates a directional sweep artifact (top-left to bottom-right wave).
* **Boundary Conditions ($B$) in Architectural Modeling:**
  1. **Fixed / Absorbing Margin:** Iterating over `range(2, SHAPE[0]-2)` leaves a 2-cell unbuilt buffer around the site perimeter ([`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py#L174-L175)).
  2. **Explicit Edge & Corner Normalization:** Dividing by 9 (interior), 6 (edges), and 4 (corners) so boundary plots aren't artificially penalized ([`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py#L53-L71)).
  3. **Periodic / Toroidal Boundary:** Wrapping coordinates via modulo arithmetic `i1 = (i + 1) % dimenzija_matrice` ([`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py#L25-L26)) to simulate an infinite homogeneous urban plane.

---

# Module 3: Applications in Architecture & Urbanism

## Slide 11: Multi-Scale Taxonomy of CA in the Built Environment
```mermaid
flowchart TD
    CA["Cellular Automata in the Built Environment"]
    CA --> B["1. Component & Facade Scale (1D/2D)"]
    CA --> A["2. Building & Spatial Massing Scale (2D/3D)"]
    CA --> U["3. Urban & Regional Scale (2D + Agents)"]
    
    B --> B1["Porous Shading Screens & Brise-Soleil\n(1D Elementary CA / Rule 30 / Rule 90)"]
    B --> B2["Acoustic Diffusers & Brick Bond Tectonics"]
    
    A --> A1["Voxel Aggregation & Cantilever Massing\n(Coates, Krawczyk, Frazer)"]
    A --> A2["Daylight & Courtyard Porosity\n(Strict-Equality Rules: s == 1 or 2)"]
    A --> A3["Vertical Extrusion of 2D Time-Steps\n(t = Floor Level z)"]
    
    U --> U1["Morphogenesis & Fractal Sprawl\n(Batty's Single-Seed & DLA Models)"]
    U --> U2["Socio-Spatial Segregation & Zoning\n(Schelling Model & Land-Use CA)"]
    U --> U3["Resource Landscapes & Pedestrian Dynamics\n(Hybrid CA + Agent Systems)"]
```

---

## Slide 12: Building Scale I — Generative Massing, Voxels & Porosity
* **Time-as-Height ($2\text{D} + t \implies 3\text{D}$):**
  * Each iteration $t \in \{0, 1, \dots, T\}$ of a 2D CA can be interpreted either as **temporal growth** of a single plan OR stacked vertically as **floor level $z = t$** of a high-rise or pavilion.
* **3D Voxel Architecture & Structural Porosity:**
  * Precedents: **Moshe Safdie's *Habitat 67*** (Montreal), **Sou Fujimoto's *Serpentine Pavilion*** (2013), **MVRDV's *Pixel / Valley*** projects, and **Aranda\Lasch**.
  * Why `develop_moore_eq(cells, r, c, 1)` is architecturally profound:
    * In high-density housing, every apartment module requires **structural connectivity** ($\ge 1$ neighbor) AND **daylight/ventilation exposure** (cannot be surrounded on all 8 sides).
    * Setting birth threshold $n \in [1, 3]$ and death/void threshold $n \ge 6$ (as in [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py)) automatically generates **self-ventilating courtyard and atrium morphologies**!

---

## Slide 13: Building Scale II — Facade Envelopes, Tectonics & Environmental Adaptation
* **Responsive & Performative Skins:**
  * Mapping solar radiation or wind pressure onto a **spatial weight matrix** `gw[i, j]` (see [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py#L15-L29)).
  * Where solar gain is high, local transition thresholds shift to generate denser shading louvers; where daylight is needed, the CA rule shifts toward higher porosity.
* **Digital Brick & Modular Prefabrication:**
  * CA lattices naturally align with discrete construction units (bricks, timber CLT modules, precast concrete panels, robotic assembly).
  * Directional neighborhoods (`develop_h_eq`, `develop_asymmetric_eq`) translate directly into running bonds, Flemish bonds, and diagonal structural diagrids.

---

## Slide 14: Urban Scale — Morphogenesis, Fractal Cities & Self-Organization
* **Michael Batty's *Cities and Complexity* Paradigm:**
  * Cities are not static artefacts; they are **far-from-equilibrium dissipative systems** that grow through positive feedback, diffusion, and competition for accessibility.
* **Three Fundamental Urban Processes Modeled by CA:**
  1. **Agglomeration & Positive Feedback:** Central business districts (CBDs) emerge from random initial potential via local averaging and nonlinear amplification $P(t+1) = \nu \left(\frac{1}{9}\sum P_k\right)^\alpha$ ([`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py)).
  2. **Dendritic Corridor Growth (DLA):** Urban expansion along transport arteries and utility gradients ([`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py), [`local_diffusion_contact.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/local_diffusion_contact.py)).
  3. **Neighborhood Tipping & Segregation:** Spontaneous clustering of social groups or land uses ([`shelling_model.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model.py), [`segregation3.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/segregation3.py)).

---

# Module 4: Computational Lab — Examples from the `Arhitektura` Codebase

## Slide 15: Overview of the Course Script Library (`Arhitektura/` & `arh/`)
| Model Family                 | Primary Scripts in Workspace                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Core Mechanism                                                  | Architectural / Urban Lesson                                        |
| :--------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------- | :------------------------------------------------------------------ |
| **1. Potential & Feedback**  | [`prim111.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim111.py), [`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py)                                                                                                                                                                                                                                                                                                                               | Nonlinear power-law feedback $P_{t+1} = \nu (\bar{P}_N)^\alpha$ | Emergence of urban centers vs. spatial equalization                 |
| **2. Classical Life**        | [`game_of_life.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/game_of_life.py), [`GameOfLife.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GameOfLife.py)                                                                                                                                                                                                                                                                                                               | Birth ($s=3$), Survival ($s\in\{2,3\}$), Death                  | Dynamic balance between isolation and congestion                    |
| **3. Seed Morphogenesis**    | [`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py), [`basic_growth_aging.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/basic_growth_aging.py)                                                                                                                                                                                                                                                                                           | Single seed + 6 neighborhoods + stochastic `prob` + aging       | Fractal plan forms, symmetry breaking, urban renewal cycles         |
| **4. Genotype-Phenotype CA** | [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py)                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 13-gene vector `[niter, w1..w8, nbl, nbh, ndl, ndh]`            | Parametric encoding of directional CA for evolutionary design       |
| **5. Field & DLA Growth**    | [`field_based_automata.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/field_based_automata.py), [`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py), [`SnowFlake.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/SnowFlake.py)                                                                                                                   | Coupled `Stanje` + `Potencijal` ($\nabla^2 P = 0$)              | Infrastructure-driven growth, crystal dendrites, resource depletion |
| **6. Segregation & Agents**  | [`shelling_model.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model.py), [`local_diffusion_contact.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/local_diffusion_contact.py), [`NilPlavi.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/arh/NilPlavi.py), [`projekat.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/arh/projekat.py) | Majority rule ($s \ge 5$), random-walk aggregation, Sugarscape  | Gentrification, informal settlement accretion, ecological urbanism  |

---

## Slide 16: Example 1 — Positive Feedback & Spatial Diffusion (`prim111.py` & `prim112.py`)
* **Scripts:** [`prim111.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim111.py) and [`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py) (Batty, *Cities and Complexity*, p. 41).
* **Mathematical Formulation:**
  * In [`prim111.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim111.py#L35), each cell evolves in isolation:
    $$P_{i,j}(t+1) = \mu \cdot \left(P_{i,j}(t)\right)^\alpha$$
  * In [`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py#L55), spatial coupling is introduced across the 9-cell Moore region:
    $$P_{i,j}(t+1) = \nu \left( \frac{1}{|N_{i,j}|} \sum_{(u,v) \in N_{i,j}} P_{u,v}(t) \right)^\alpha, \quad \text{followed by normalization } P \leftarrow \frac{P}{\max(P)}$$
* **Architectural Insight:**
  * Without spatial coupling ([`prim111.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim111.py)), plots never form neighborhoods.
  * With Moore averaging ([`prim112.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim112.py)), random initial noise coalesces into smooth **accessibility gradients and monocentric/polycentric urban peaks**.
  * Try changing $\alpha < 1$ (dampening/equalization) vs. $\alpha > 1$ (winner-takes-all metropolitan concentration).

---

## Slide 17: Example 2 — Morphogenesis from a Single Seed (`basic_growth.py`)
![Morphogenetic Growth from a Single Seed](/Users/rapaja/.gemini/antigravity/brain/12991dae-0f83-4d55-8cac-54797dbf822b/fig2_basic_growth.png)
*Panels left-to-right generated from [`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py): (1) Deterministic Moore `s == 1, prob = 1.0`, (2) Deterministic Von Neumann `s == 1, prob = 1.0`, (3) Anisotropic H-Neighborhood `s == 1, prob = 1.0`, (4) Stochastic Moore `s == 1, prob = 0.25`.*

* **Code Structure in [`Arhitektura/new/basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py):**
  ```python
  for r in range(2, SHAPE[0] - 2):
      for c in range(2, SHAPE[0] - 2):
          if ncells[r, c] == 0:
              ncells[r, c] = develop_moore_eq(cells, r, c, 1, prob=0.2)
  ```
* **Key Morphogenetic Takeaways for Students:**
  * **Panel 1 (Moore `s == 1`, $p=1$):** Generates a self-similar fractal cross/dendrite with $D_f \approx 1.7$, maximizing perimeter-to-area ratio (ideal for natural lighting & courtyard housing).
  * **Panel 3 (H-Neighborhood):** Produces parallel linear bar-buildings (*Zeilenbau* modernist housing blocks) oriented along a single axis.
  * **Panel 4 (Stochastic Moore, $p=0.25$):** Breaks crystalline symmetry into an organic, vernacular settlement morphology.

---

## Slide 18: Example 3 — Building Lifecycles & Urban Renewal (`basic_growth_aging.py`)
![Growth with Cell Aging](/Users/rapaja/.gemini/antigravity/brain/12991dae-0f83-4d55-8cac-54797dbf822b/fig3_aging_growth.png)
*Snapshots at $t = 15, 30, 45, 60$ generated from [`basic_growth_aging.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/basic_growth_aging.py) (`MAX_AGE = 5`, `prob = 0.75`; darker cells = newly constructed, lighter ochre = aging fabric, white = cleared/vacant).*

* **Why Static Growth Is Insufficient:** Real cities and buildings undergo continuous **construction, obsolescence, demolition, and regeneration**.
* **Mechanism in [`basic_growth_aging.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/basic_growth_aging.py#L162-L185):**
  * Newly developed cells start at state `1.0`.
  * Every iteration, existing cells age by subtracting `INC = 1.0 / MAX_AGE`:
    ```python
    if ncells[r, c] == 0:
        ncells[r, c] = develop_moore_eq(cells, r, c, 1, prob=0.75)
    else:
        ncells[r, c] = max(0, ncells[r, c] - INC)
    cells[int(SHAPE[0] / 2 + 1), int(SHAPE[1] / 2 + 1)] = 1  # Historic core remains active
    ```
* **Architectural Insight:** Because `develop_moore_eq` checks `s == 1`, only **newly built (`1.0`)** cells trigger adjacent development, while aging cells (`0.2–0.8`) act as temporary buffers until they decay back to `0` and open space for a new wave of urban regeneration!

---

## Slide 19: Example 4 — Parametric Genotype Encoding (`project.py`)
* **Script:** [`Arhitektura/project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py)
* **Concept:** How do we turn a Cellular Automaton into a **parametric design explorer** or connect it to a **Genetic Algorithm (GA)**?
* **The 13-Parameter Genotype Vector (`code`):**
  $$\text{code} = [\underbrace{n_{\text{iter}}}_{\text{steps}}, \underbrace{w_0, w_1, w_2, w_3, w_4, w_5, w_6, w_7}_{\text{8 directional Moore weights } pw}, \underbrace{n_{bl}, n_{bh}}_{\text{birth band}}, \underbrace{n_{dl}, n_{dh}}_{\text{death band}}]$$
* **Weighted Directional Sum & Environmental Field (`gw[i, j]`):**
  $$S_{i,j} = \sum_{k=0}^{7} gw_{u_k, v_k} \cdot pw_k \cdot s_{u_k, v_k}(t)$$
  * **Birth Rule:** If $S_{i,j} \in [n_{bl}, n_{bh}] \implies s_{i,j}(t+1) = 1$ (construct module).
  * **Death / Demolition Rule:** If $S_{i,j} \in [n_{dl}, n_{dh}] \implies s_{i,j}(t+1) = 0$ (carve courtyard/void).
* **Studio Application:** By varying just 4 numbers in [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py#L71-L74) (`cells1` to `cells4`), students generate a $2 \times 2$ catalog of distinct architectural plan typologies from the exact same engine.

---

## Slide 20: Example 5 — Field-Based CA & Diffusion-Limited Growth
* **Scripts:**
  * [`field_based_automata.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/field_based_automata.py) & [`prim310.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/prim310.py): Depleting resource potential `npot[r, c] = rho * pot[r, c]` at the urban fringe.
  * [`GrowthInAPotential-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInAPotential-Field.py): Local potential diffusion with stochastic noise and aging.
  * [`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py): **Dielectric Breakdown / Laplace Field Growth**—solves the discrete Laplace equation $\nabla^2 P = 0$ via Von Neumann relaxation (`Potencijal1[i,j] = susedstvo_VonNeumann2(Potencijal,i,j)/4`) with $P=0$ on developed cells and $P=1$ outside radius `rDist`.
  * [`SnowFlake.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/SnowFlake.py): Receptive vs. non-receptive boundary cells (`Recept` / `NonRecept`) modeling phase-transition crystal growth.
* **Architectural & Urban Meaning:**
  * In [`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py), the potential gradient $\nabla P$ is steepest at protruding tips (**screening effect**), causing the city to branch out into **tentacular transport corridors** separated by green wedges.

---

## Slide 21: Example 6 — Self-Organization, Segregation & Hybrid Agent-CA Models
````carousel
![Segregation and Field-Based Growth](/Users/rapaja/.gemini/antigravity/brain/12991dae-0f83-4d55-8cac-54797dbf822b/fig4_segregation_and_field.png)
*Panels 1–3: Evolution of Schelling's cellular segregation model ([`shelling_model.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model.py)) at $t=0, 4, 25$. Panel 4: Field-based CA growth with depleting potential ([`field_based_automata.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/field_based_automata.py)).*
<!-- slide -->
![Animated Schelling Model from Workspace](/Users/rapaja/.gemini/antigravity/brain/12991dae-0f83-4d55-8cac-54797dbf822b/schelling_animated.gif)
*Full 100-step animation (`animated.gif`) generated by [`Arhitektura/new/shelling_model_alt.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model_alt.py).*
````

* **1. Pure Cellular Schelling Model ([`shelling_model.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model.py)):**
  * Moore neighborhood sum $s \in [0, 8]$: if $s \ge 5 \implies 1$; if $s \le 3 \implies 0$; if $s = 4 \implies \text{unchanged}$.
  * Even though $s=4$ (50% mix) is tolerated, random fluctuations rapidly lock the city into **sharply segregated enclaves**.
* **2. Agent-Based Relocation & Contact Aggregation:**
  * [`segregation3.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/segregation3.py): Mobile agents check if `slicni > prag` (70%); if dissatisfied, they relocate (`pomeri_agenta`) to an empty plot.
  * [`local_diffusion_contact.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/local_diffusion_contact.py) & [`primer118.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/primer118.py) (Vicsek-Szalay model): 2,000 `moving_agents` perform a random walk and crystallize into `fixed_agents` when local density reaches `THOLD = 4`.
* **3. Ecological / Resource-Driven Agent-CA Hybrids (`arh/` subfolder):**
  * [`arh/NilPlavi.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/arh/NilPlavi.py) & [`arh/projekat.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/arh/projekat.py): Combine a dynamic CA resource/potential matrix (`prostor` / `s`) with autonomous agents that **move toward local maxima (`kretanje`), harvest resources (`hranjenje`), reproduce (`deljenje`/`parenje`), and recycle wealth back into the grid upon death (`rasporediResurse`)**.

---

# Module 5: Critical Reflection & Master Studio Brief

## Slide 22: Critical Reflection — Limitations of Pure CA in Architecture
> [!WARNING]
> **Why Can't We Simply Extrude a Raw CA Grid into a Building?**
> Master students must critically distinguish between a **generative diagram** and **tectonic architecture**.

1. **The Tyranny of the Orthogonal Grid:** Standard 2D/3D lattices impose rigid $90^\circ$ voxel geometry that ignores site topography, structural force flows, and non-orthogonal circulation.
2. **Scale Blindness (Strictly Local Horizon):** A cell only "sees" $r=1$ or $r=2$ neighbors. It cannot directly evaluate global structural cantilevers, fire-egress travel distances, or city-wide transit networks.
3. **Lack of Functional Differentiation:** Pure binary states ($0/1$) treat a bedroom, a structural core, and a public plaza as identical "filled" cells.

---

## Slide 23: Contemporary Solutions — Hybrid Generative Workflows
How contemporary computational architects overcome pure CA limitations:
* **1. Multi-Layer & Field-Coupled CA:** Coupling discrete cellular states with continuous environmental fields (solar insolation, wind CFD, acoustic rays, or Laplace potential as in [`GrowthInADiffusion-Field.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/GrowthInADiffusion-Field.py)).
* **2. Evolutionary / Genetic CA:** Using a Genetic Algorithm to evolve the transition weights and thresholds (`code` vector in [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py)) against global architectural fitness criteria (Floor Area Ratio, daylight factor, structural stiffness).
* **3. Hybrid CA + Agent-Based Models (ABM):** Letting CA govern the slow-changing built fabric (`Stanje`/`prostor`) while mobile agents simulate pedestrian flow, occupancy, and economic vitality ([`local_diffusion_contact.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/local_diffusion_contact.py), [`arh/projekat.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/arh/projekat.py)).

---

## Slide 24: Master Studio Exercises & Discussion Prompts
1. **Exercise A — Site-Responsive Morphogenesis (Modifying [`basic_growth.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/basic_growth.py) & [`project.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/project.py)):**
   * Encode a real urban site (including a river edge, a historic monument, and a prevailing wind direction) into the spatial weight matrix `gw[i, j]`. Design a directional neighborhood rule that grows a high-density residential block while preserving a 40% courtyard porosity ratio.
2. **Exercise B — Lifecycles & Adaptive Reuse (Modifying [`basic_growth_aging.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/basic_growth_aging.py)):**
   * Introduce a "heritage preservation" rule where cells that survive alongside $\ge 3$ active neighbors lock into a permanent monument state, while peripheral cells cycle through aging and renewal.
3. **Exercise C — Socio-Spatial Mixing (Modifying [`shelling_model_alt.py`](file:///Users/rapaja/Library/CloudStorage/OneDrive-Personal/FTN/Nastava/Master/AH.OUTAP-2/workspace/Arhitektura/new/shelling_model_alt.py)):**
   * What architectural or urban-planning intervention (e.g., introducing "public space / mixed-use buffer cells" of state `2` that satisfy both groups) can prevent Schelling segregation from locking into homogenous enclaves?

---

## Key References for the Syllabus
1. **Batty, M. (2005).** *Cities and Complexity: Understanding Cities with Cellular Automata, Agent-Based Models, and Fractals*. MIT Press. *(Direct source of the algorithms in `Arhitektura/`)*
2. **Frazer, J. (1995).** *An Evolutionary Architecture*. Architectural Association, London.
3. **Wolfram, S. (2002).** *A New Kind of Science*. Wolfram Media.
4. **Schelling, T. C. (1971).** Dynamic models of segregation. *Journal of Mathematical Sociology*, 1(2), 143–186.
5. **Coates, P., Healy, N., Lamb, C., & Voon, W. L. (1996).** The use of cellular automata to explore bottom-up architectonic rules. *Eurographics UK*.
6. **Herr, C. M., & Kvan, T. (2007).** Adapting cellular automata to support the architectural design process. *Automation in Construction*, 16(1), 61–69.
