# marimo notebooks for participants

Participants open workshop notebooks with `marimo run` and never read code. Every rule below serves that participant view. Worked examples: `notebooks/w2_00_chunking_playground.py` and `notebooks/w2_01_chunking_and_retrieval.py` in https://github.com/aihpi/workshop-rag.

## The participant view

- Every cell gets `@app.cell(hide_code=True)`, markdown cells included. A markdown cell without it shows its `mo.md(...)` source above the text in `marimo edit` and in exports.
- Prose in `mo.md` is one source line per paragraph. Lines wrap by themselves; a manual break inside a paragraph shows up as a ragged line. Headings, bullets, tables and code fences keep their own lines.
- Only the page scrolls. marimo caps a cell output at 610 px and scrolls it; the `theme.css` of the marimo recipe in `hpi-corporate-design` undoes that. Copy that file whole, including its last block, and point `css_file` at it.
- Optional detail, anything a plan row marks as "optional", "for those who want it" or "detail", goes into `mo.accordion({'<the question it answers>': mo.md(...)})`, not into a plain cell or a callout. The main path stays short; the accordion is there for whoever asks.

## Buttons and slow work

marimo runs one cell at a time, so a button cannot grey out while its own cell works. Three cells keep the participant informed and make a second press harmless. The example is for a plan that allows one search per chunk size:

```python
@app.cell(hide_code=True)
def _(get_result, mo, ui_size):
    _done = get_result() is not None and get_result()['size'] == ui_size.value
    ui_run = mo.ui.run_button(label='Done' if _done else 'Run search', disabled=_done)
    ui_run
    return (ui_run,)

@app.cell(hide_code=True)
def _(mo, set_result, ui_run, ui_size):
    mo.stop(not ui_run.value)
    with mo.status.spinner(title='Searching...'):
        set_result(search(ui_size.value))   # anything slower than about a second
    return

@app.cell(hide_code=True)
def _(get_result, mo):
    _r = get_result()
    mo.md('Run a search first.') if _r is None else mo.md(f"Top passage (chunk {_r['n']} of {_r['m']}): {_r['text']}")
    return
```

- The work cell writes to `mo.state` and returns nothing. The outcome is rendered by a separate display cell that reads the state. A work cell stops whenever its button is not pressed, and a rebuilt button is not pressed, so an outcome returned from the work cell disappears on the next run.
- `mo.status.spinner` wraps every call that takes longer than about a second (network, model, `time.sleep` standing in for a service); `mo.status.progress_bar` for a loop.
- When the plan limits presses (once per round, per size, per submission), `disabled=` comes from the state, so the button is spent once its job is done. When the plan names no limit, the button stays pressable and the missing rule goes into the return report as a plan gap.
- One plan row can become several cells. The plan's cell count is checked against the blocks a participant sees; setup, state and work cells that render nothing do not count. Say so in the mapping table.
- The thing the button writes to (a file, an issue, a list) checks for an existing entry first. That idempotent sink is the only real protection against a double press.

## Controls and `mo.stop`

A cell defines every control it exports before any `mo.stop`, and only the rendering is conditional: `ui_view = mo.ui.radio(...)`, then `ui_view if searched else mo.md('Run a search first.')`. A cell that stops before defining what other cells read leaves them with a `NameError`.

## Figures

- The figure is the cell's last expression (`fig`, or `plt.gca()`); never `plt.show()`.
- A figure that is slow or needs data the participant does not have is precomputed into `public/img/` and shown with `mo.image(src='/public/img/<name>.png')`, followed by `mo.accordion({'How this figure was made': ...})`.
- Style through `figures-bw` or `hpi-corporate-design`.

## Converting a Jupyter notebook

1. Replace star imports with the names used (`from typing import *` becomes `from typing import List`); marimo cannot analyze star imports.
2. `uv run --with marimo marimo convert old.ipynb -o new.py`.
3. Add `hide_code=True` to every cell, make each figure the last expression, add the theme files.
4. Never silence an unbound name with `# ruff: noqa: F821`; it hides a cell that will fail.

## Verify

- `uv run --with marimo marimo check <nb>.py`.
- `uv run --with marimo marimo export html <nb>.py -o /tmp/<nb>.html`, then search the output and the HTML for `Traceback` and `NameError`. A clean exit code alone does not prove a clean run.
- Check a marimo API against the installed version (`uv run --with marimo python -c "import inspect, marimo; print(inspect.signature(marimo.ui.run_button))"`) rather than from memory.
