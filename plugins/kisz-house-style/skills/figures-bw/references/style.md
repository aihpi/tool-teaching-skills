# Figure style recipe

## rcParams

```python
import matplotlib as mpl

GREYS = ["#212427", "#5a6065", "#83888c", "#acb0b2", "#d6d7d8"]
INK, GREY, RULE, ACCENT = "#212427", "#5a6065", "#d6d7d8", "#b1063a"

HPI_RC = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Verdana", "Arial", "DejaVu Sans"],
    "font.size": 9.5,
    "axes.titlesize": 10, "axes.titleweight": "medium", "axes.titlelocation": "left",
    "axes.labelsize": 9.5, "axes.labelcolor": INK,
    "axes.edgecolor": GREY, "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False, "axes.axisbelow": True,
    "axes.prop_cycle": mpl.cycler(color=GREYS[:4]),
    "xtick.color": GREY, "ytick.color": GREY, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
    "xtick.direction": "out", "ytick.direction": "out",
    "xtick.major.size": 3, "ytick.major.size": 3, "xtick.major.width": 0.8, "ytick.major.width": 0.8,
    "lines.linewidth": 1.4, "lines.markersize": 4.5,
    "patch.edgecolor": INK, "patch.linewidth": 0.6, "hatch.linewidth": 0.6, "hatch.color": INK,
    "legend.frameon": True, "legend.edgecolor": RULE, "legend.framealpha": 1, "legend.fontsize": 8.5,
    "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight",
    "figure.figsize": (6.5, 3.4), "figure.facecolor": "white", "axes.facecolor": "white",
    "text.color": INK,
}
mpl.rcParams.update(HPI_RC)
```

Widths: 6.5 in full measure, 3.1 in half, small multiples in a `plt.subplots(1, n, sharey=True)` row with `constrained_layout=True`.

## Encodings

| Need | First choice | Then |
|---|---|---|
| 2 series | `#212427` solid vs `#83888c` dashed | filled vs hollow markers |
| 3 to 4 series | greys 1 to 4 with distinct line styles | marker shapes |
| grouped bars, 2 groups | `#5a6065` vs `#d6d7d8` with ink edges | hatch `//` on the lighter bar |
| grouped bars, 3 groups | `#212427`, `#83888c`, `#d6d7d8` | hatch on the middle |
| the highlighted item | black `#000000`, others `#acb0b2` | or HPI Red `#b1063a` if black is taken |
| continuous third variable | grey ramp `Greys` with boxed legend | |
| uncertainty | band `#d6d7d8` alpha 1 behind an ink line | error bars in ink, capsize 2 |
| more than 4 classes | small multiples or text labels | ask the maintainer |

## Schematics

Rectangles with 0.8 pt ink edges and white or `#d6d7d8` fill, arrows in ink with small heads (`arrowstyle="-|>", mutation_scale=8`), labels inside in 9 pt, silhouettes (from a permissive icon set or drawn) in solid ink. One column of boxes for a pipeline, left to right; the stage under discussion in black fill with white text.

## Image grids

`plt.subplots(1, k + 1)` with the query in the first cell, a wider `wspace` between query and hits, axes turned off, each hit captioned `f"{score:.2f}"` in `#5a6065`. Frame the query with a 1.5 pt ink rectangle. Credit line via `fig.text(0, -0.02, "Photos: Wikimedia Commons, CC BY-SA", color=GREY, fontsize=8)`.

## Checklist

- Claim visible without reading the caption; caption states it anyway.
- Axis labels with units; tick labels in sentence case; numbers with thin-space thousands where large.
- Left and bottom spines only, no grid, no frame, white ground.
- Greys distinguishable at 150 dpi and in print; at most four classes per panel.
- Black or one hue for exactly one emphasized element, or none.
- Legend only when direct labels are impossible; then boxed, rule-colored edge.
- Same wording for the same quantity across all figures of the notebook.
- Photo credits present; no chart junk (3-D, shadows, gradients, dual axes).
