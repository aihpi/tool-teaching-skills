# Recipes per surface

Tokens live in `SKILL.md`; palette in `palette.md`. Copy the recipe, keep the values.

## marimo notebook

`marimo.App` accepts `css_file` and `html_head_file` (paths relative to the notebook). Ship both once per repository (e.g. inside a shared package such as `ragkit/theme.css` and `ragkit/head.html`) and point every notebook at them.

`head.html`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700&display=swap" rel="stylesheet">
```

`theme.css` (minimal; marimo's own layout stays intact, except that only the page scrolls):

```css
:root {
  --hpi-paper: #ffffff; --hpi-ink: #212427; --hpi-grey: #5a6065;
  --hpi-rule: #d6d7d8; --hpi-accent: #b1063a; --hpi-note: #fde9bf;
  --marimo-text-font: "Inter", Verdana, Arial, sans-serif;
  --marimo-heading-font: "Inter", Verdana, Arial, sans-serif;
}
.marimo body, .prose { color: var(--hpi-ink); background: var(--hpi-paper); }
.prose { max-width: 72ch; line-height: 1.35; }
.prose h1, .prose h2, .prose h3 { font-weight: 500; line-height: 1.2; color: var(--hpi-ink); }
.prose h1 { font-size: 1.75rem; }
.prose h2 { font-size: 1.35rem; margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid var(--hpi-rule); }
.prose h3 { font-size: 1.1rem; }
.prose a { color: var(--hpi-ink); text-decoration: underline; text-decoration-color: var(--hpi-grey); }
.prose a:hover { color: var(--hpi-accent); text-decoration-color: var(--hpi-accent); }
.prose blockquote { border-left: none; background: var(--hpi-note); padding: .75rem 1rem; border-radius: 2px; color: var(--hpi-ink); }
.prose table { font-size: .95rem; } .prose th { color: var(--hpi-grey); font-weight: 500; }
.prose th, .prose td { border-bottom: 1px solid var(--hpi-rule); }
.hpi-title-rule { width: 48px; height: 3px; background: var(--hpi-accent); margin: .5rem 0 1.5rem; }
figcaption, .hpi-caption { color: var(--hpi-grey); font-size: .9rem; }
/* Only the page scrolls. marimo caps a cell output at 610px and scrolls it; a long line in a
   code fence or a wide table scrolls sideways. Undo both: outputs grow, long lines wrap. */
.output-area { max-height: none !important; overflow: visible !important; }
.prose pre, .prose pre code { white-space: pre-wrap; overflow-wrap: anywhere; overflow-x: visible; }
.prose table { width: 100%; }
.prose td, .prose th { overflow-wrap: anywhere; }
```

Header cell (the single accent):

```python
mo.md(f"""# {title}\n<div class="hpi-title-rule"></div>\n{subtitle}""")
```

Logos: place them in `<notebook_dir>/public/img/` and reference as `/public/img/name.png`; marimo serves nothing outside `public/`.

## Static HTML or README

Same CSS tokens; load Inter via the same `<link>`. GitHub READMEs cannot load fonts or CSS: keep them to plain Markdown, one logo image at the top, no HTML color tricks.

## Slides (PowerPoint, Google Slides)

Verdana (fallback Fira Sans/Arial), white background, ink text, one red element per slide (title underline or step marker), logo color-on-white in a corner. The AISC template deck already encodes this; start from it rather than from a blank file. The template sets its title placeholders to all caps; switch that text property off and write titles in sentence case. At most one secondary hue per deck for the side band and the dividers. Layout principles (cards instead of bullets, boxes and arrows, dividers, callouts, chrome) in `slides.md`.

## matplotlib chrome

Fonts and colors for figures are set through the `figures-bw` rcParams recipe, which imports the greys and the accent from the palette here. Set only `font.sans-serif = ["Inter", "Verdana", "Arial", "DejaVu Sans"]` and `text.color = axes.labelcolor = "#212427"` at theme level; the rest belongs to the figure skill.
