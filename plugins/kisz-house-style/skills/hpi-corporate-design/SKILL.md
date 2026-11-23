---
name: hpi-corporate-design
description: Apply the HPI corporate design (colors, Inter type, layout rules) to anything HPI or AISC branded. Use this skill every time you create or restyle a slide deck or presentation (pptx, Beamer, HTML slides), a public-facing Markdown document (a repository README, docs site, GitHub Pages), a Word document, letter, report or PDF, a LaTeX article or Beamer deck, a poster, flyer or graphic, a certificate, a figure or chart, a marimo/Jupyter notebook, an HTML page or dashboard, even when the user never mentions branding. Also use it when a user says "HPI theme", "corporate design", "brand colors", "Hausfarben", "CI" or "CD", names the KI-Servicezentrum or the AISC template, asks for Vorstellungsfolien, intro slides or a roll-up, or asks for anything to look like HPI.
---

# HPI corporate design

Source of truth: *HPI Corporate Design Manual, May 2025* (Communication & Marketing). This skill caches the rules a designer would otherwise look up there. Figure content (marks, encodings, axes) is the job of the `figures-bw` skill; this skill covers everything around the figure.

## Tokens

| Token | Value | Role |
|---|---|---|
| paper | `#ffffff` | ground of every page; the logo sits on white |
| ink | `#212427` | body text (HPI Dark Grey, the website text color) |
| grey | `#5a6065` | secondary text, captions, axes, table rules |
| rule | `#d6d7d8` | hairlines (HPI Grey at 25 %) |
| accent | `#b1063a` | HPI Red; one mark per view |
| note | `#fde9bf` | HPI Yellow at 25 %; ground of a callout |

Full palette with tints and the CMYK/PANTONE values: [references/palette.md](references/palette.md).

## Steps

1. **Name the surface**: marimo notebook, static HTML/README, slide deck, or matplotlib chrome. Each has a recipe in [references/recipes.md](references/recipes.md); use it rather than restyling from scratch. Slide decks also follow the layout principles in [references/slides.md](references/slides.md).
2. **Set type**: Inter for anything on a screen (weights 400 body, 500 headings, 300 for a quiet display line); Verdana for Office documents; Neo Sans only when the license is present (print). Fallback stack `Inter, Verdana, Arial, sans-serif`. Body line-height 1.35, headings 1.2, measure at most 72 characters, sentence case throughout. Details in [references/typography.md](references/typography.md).
3. **Place the accent once**: a 48 × 3 px HPI-red rule under the page title, or the current-step marker in a stepper. Everything else is ink, grey and rule. Links are ink with a grey underline, red on hover.
4. **Choose at most one secondary hue** (violet, blue, light green, dark green) only when a course or event needs thematic differentiation, and keep it for the whole artifact. Default is none.
5. **Structure with whitespace and hairlines**: section breaks are a rule-colored 1 px line plus vertical space. Callouts sit on the note ground with no border and 2 px corner radius. Skip cards, shadows, gradients and colored section headers; the website gradients belong to hpi.de, not to documents.
6. **Check before shipping**: logo on white, text contrast ≥ 4.5:1 (ink and grey on paper both pass), one red mark, one or zero secondary hues, no all-caps labels, photo credits as `Photo: HPI/Name`. Done when every item holds.

## Rules that are easy to miss

- Primary colors may be combined with **one** secondary color, never several at once.
- Tints (75/50/25 %) of primary and secondary colors are allowed and are the way to get lighter variants; do not invent new hues.
- Logo variants beyond the standard color-on-white need approval from Communication & Marketing; in notebooks use the AISC/BMFTR logo pair that the workshop repository ships in `public/img`.
- Photography: natural, bright, warm-neutral, people in interaction, no private situations, consent obtained, stock imagery avoided, AI images only in specific contexts.
