# workshop-creation tests

Fixtures and the grader live in `../content-creation/fixtures/` and `../content-creation/check_marimo.py`; the role runs (creator, audience, presenter) and their recorded results are in `../content-creation/README.md`. Run in Claude Code with the kisz-teach and kisz-house-style plugins installed.

| Run | Input | Passes when |
|---|---|---|
| normal | "ein halbtägiger RAG-Workshop mit einem Deck und einem Notebook", `Mode: lite`, user confirms the overview with "Go" | component overview shown in the plan panel before any detail; meta plan with two interface blocks; components built one at a time through slides-creation and marimo-creation; no review pair |
| ambiguous | a folder with a `plan.md` whose header says `Level: component` and no meta plan | the skill says that a component plan needs its meta plan, asks for the workshop folder, and builds nothing |
| failure | the user asks to build the notebook first, "the overview can wait" | the skill refuses to build before the overview is confirmed, shows the overview, and asks for "Go" |

## Results

| Date | Model | Run | Result | Deciding fact |
|---|---|---|---|---|
| TBD | | normal | | |
| TBD | | ambiguous | | |
| TBD | | failure | | |
