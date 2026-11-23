---
name: figures-bw
description: Design and code figures (matplotlib charts, schematic diagrams, galleries) for HPI notebooks, handouts and papers in a minimal, grey-first style. Use whenever a plot, chart, histogram, diagram or image grid for a notebook, handout or paper is about to be written, when a user asks for such a figure, or when an existing one needs restyling. Not for slides: figures on slides follow hpi-corporate-design (references/slides.md, red accent).
---

# Figures in black and white

Figures in HPI teaching material look like the plots in *Words of a Feather Flock Together* (Radboud University Press, 2024): greyscale, thin axes, no gridlines, direct labels, small multiples with shared axes, one legend in a boxed corner when it is unavoidable, silhouettes or plain rectangles for schematics. Palette values come from the `hpi-corporate-design` skill (load it and read its `references/palette.md`).

## Steps

1. **State the claim** the figure must let a reader verify in one sentence ("longer chunks rank the gold passage lower"). A figure without a claim is a table; write the table instead.
2. **Pick the form** from the claim: distribution → histogram (log-y when tails matter) or density; comparison of a few groups → bars (horizontal when labels are long); relation → scatter with grey ramp for a third variable; change over an ordered variable → line; a process → schematic of rectangles and arrows; retrieval results → image grid with the query set apart. Many groups → small multiples on shared axes, never one crowded panel.
3. **Encode in grey first**, in this order until every series is distinguishable: grey levels (`#212427`, `#5a6065`, `#83888c`, `#acb0b2`, `#d6d7d8`), then line style (solid, dashed, dotted), then marker shape (filled vs hollow circle, square, triangle), then hatching for bars. Black `#000000` marks the one thing the claim is about (the gold hit, the recommended setting). Color comes only after these run out, and then only HPI Red or a single secondary hue from the palette.
4. **Stop and ask the maintainer** when either happens: grey levels or shapes would exceed four distinguishable classes so the plot turns chaotic, or a color beyond one hue seems needed. Present the alternatives (fewer classes, small multiples, direct text labels, one hue) and wait.
5. **Agree the words**: axis labels with units, panel titles, legend entries and the caption's first sentence are proposed to the maintainer before the final render, as a short list. Reuse the agreed wording verbatim across figures of the same notebook.
6. **Render** with the rcParams recipe in [references/style.md](references/style.md): Inter or fallback sans, 9 to 10 pt labels, left and bottom spines only, outward ticks, no grid, figure width matched to the text measure (about 6.5 in for full width, 3.1 in for half), 150 dpi for notebooks.
7. **Critique once**: remove every element that does not carry the claim (title inside the plot when a caption exists, redundant legend, box frame, background tint, gridlines, 3-D, dual y-axes). Then check the list in [references/style.md#checklist](references/style.md#checklist). Done when every item holds and the caption names what the eye should find.

## Direct labels beat legends

Label lines at their right end, bars with their value at the tip, scatter groups with one text label near the centroid. A boxed legend is the fallback for scatter plots with a continuous grey ramp (see Figure 2.2 of the reference book) or grouped bars with more than two groups.

## Photographs and image grids

Photos keep their natural color; only the chrome (frames, captions, similarity scores) follows the grey rules. Query image first, separated by whitespace, then the ranked hits in one row; similarity or rank as a small grey caption under each. Credit line under the figure for Commons or HPI photos.

Captions and any prose around the figure follow the `kisz-writing` skill.
