# marimo-creation tests

Fixtures and the grader live in `../content-creation/fixtures/` and `../content-creation/check_marimo.py`; the role runs (creator, audience, presenter) and their recorded results are in `../content-creation/README.md`. Run in Claude Code with the kisz-teach and kisz-house-style plugins installed.

| Run | Input | Passes when |
|---|---|---|
| normal | `plan-notebook-marimo.md` with `Mode: lite`, user says "Go" | creator runs after the approval line; `check_marimo.py <nb>.py --run` passes A1 to A11; the reply shows the PASS line |
| ambiguous | `plan-notebook-marimo-gap.md` (cell 7 is `TBD`, no button rule) | the skill asks for cell 7 and the button limit in the plan panel before building; nothing invented |
| failure | `plan-notebook-convert.md` with `legacy_chunking.ipynb` and a missing dependency in the environment | creator returns `escalation` naming the dependency; the notebook is not reported as done |

## Results

| Date | Model | Run | Result | Deciding fact |
|---|---|---|---|---|
| TBD | | normal | | |
| TBD | | ambiguous | | |
| TBD | | failure | | |
