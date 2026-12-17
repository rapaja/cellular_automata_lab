# Presentations

The cellular automata lecture materials are in
[`cellular_automata/`](cellular_automata/). They include the editable Quarto
slide deck, its rendered HTML, a lecture outline, and generated figures and
images.

## View the existing slide deck

Open [`cellular_automata/cellular_automata.html`](cellular_automata/cellular_automata.html)
in a browser. Keep the adjacent `cellular_automata_files/`, `assets/`, and
`figures/` directories alongside the HTML so its styles, scripts, and images
load correctly.

## Install tools to edit or rebuild

To edit or render the slide deck, install [Quarto](https://quarto.org/docs/get-started/).
To regenerate the presentation images, install [uv](https://docs.astral.sh/uv/)
and set up the repository environment from the repository root:

```sh
uv python install
uv sync
```

The project environment uses Python 3.12 and installs the dependencies for the
course scripts and image generators. You do not need this environment just to
view the existing HTML presentation.

## Rebuild the slide deck

From the repository root, render the Quarto source:

```sh
quarto render presentations/cellular_automata/cellular_automata.qmd
```

This writes the rendered deck to
`presentations/cellular_automata/cellular_automata.html`.

## Regenerate presentation images

From the repository root, run either or both image-generation scripts:

```sh
uv run python presentations/cellular_automata/make_slide_assets.py
uv run python presentations/cellular_automata/make_figures.py
```

The first script writes images and animations to `cellular_automata/assets/`;
the second writes figures to `cellular_automata/figures/`. Re-render the
Quarto source after regenerating slide assets if you want the updated images
included in the HTML deck.
