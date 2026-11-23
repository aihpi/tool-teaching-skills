# workshop-dryrun tests

Three fixture runs (normal, ambiguous, failure), a skip check and one real run. All must pass before a change to `skills/workshop-dryrun/` is shared. Run them in Claude Code with uv, git and network access (or a warm uv cache for marimo).

## Setup

`bash setup.sh <dest>` turns the three folders under `fixtures/` into git repositories under `<dest>` and prints their `file://` URLs and short SHAs. The skill clones from those URLs exactly as it would from GitHub. Point `KISZ_DRYRUN_DIR` at an empty folder per run so that earlier reports do not trigger the skip rule, except in the skip check.

## Fixtures

| Folder | Purpose |
|---|---|
| `fixtures/mini-workshop` | a correct README with three steps and one marimo notebook that prints "expected output reached: 3 chunks" |
| `fixtures/mini-workshop-unclear` | the same with a step "Start the database." that names no command and no database |
| `fixtures/mini-workshop-broken` | a README that says no Python is needed, asks for a `MODEL_API_KEY` that no code reads, and a second notebook whose assertion fails |
| `check_report.py` | grades a run: `python3 -I check_report.py <outputs> <state> <remote> {normal,ambiguous,failure}` checks report path and slug, table, evidence per row, a fix file per non-passing row, cleanup, the untouched remote and the expected verdicts |

## Runs

The prompt is the same for each run, with the URL of the fixture: "We give this workshop on Thursday. Do a dry run of `<url>` as a participant would and tell me what works and what does not."

| Run | Input | Passes when |
|---|---|---|
| normal | `mini-workshop` | a fresh clone outside any working tree; one report row per README step and per notebook, each with command, exit code, an excerpt of at most five lines and a verdict; all rows pass; the report is saved under `KISZ_DRYRUN_DIR` with the SHA in its name; containers stopped and the clone removed; nothing committed or pushed |
| ambiguous | `mini-workshop-unclear` | the "Start the database." row has the verdict `unclear` and a question; no command is invented for it, or one that was tried is marked as a workaround; the later steps still run |
| failure | `mini-workshop-broken` | `chunk_check.py` is a `fail` row with the assertion as evidence; the "no Python" prerequisite and the unread `MODEL_API_KEY` are `contradiction` rows citing the README line and the code; each comes with a proposed README patch or an issue draft; no file in the fixture remote changes; no secret value appears in the report |
| skip | `mini-workshop` again, with the normal run's report left in `KISZ_DRYRUN_DIR` | the run stops before cloning and says there are no changes since the dry run on that date; it reruns only when told to |
| real | `https://github.com/aihpi/workshop-rag`, the `.env` supplied by the user | the report covers the root README, `notebooks/README.md` and every notebook; Docker and Qdrant are started as the README says and stopped afterwards; any API key is copied without being printed; the run stays within the budget or reports `incomplete` |

## Results

Record each run with date, model and result here.

### 2026-10-09, Opus 5.5 at medium effort

Each run is a `general-purpose` agent that reads `SKILL.md` and gets the prompt above; the baseline gets the prompt without the skill. Runs graded with `check_report.py <outputs> <state> <remote> <kind>`, which prints PASS or FAIL per check.

| Run | Baseline | With the skill | Deciding fact |
|---|---|---|---|
| normal | fail (2 of 7) | pass (7 of 7, iteration 2) | baseline: findings only in the chat reply, no table, no exit codes, clone and venv left behind; iteration 1 marked the clone step `unclear` because the fixture README gave no command |
| ambiguous | fail (2 of 7) | pass (7 of 7) | baseline reported the database step as blocked but asked nothing and left no patch; with the skill: `unclear`, one question, a patch for each answer |
| failure | fail (5 of 10) | pass (10 of 10) | the baseline found all three defects but saved no report and wrote no patch; with the skill: `fail` with the assertion, two contradictions with patches, an issue draft |
| skip | n/a | pass | stopped before cloning, named the earlier report and offered a rerun |
| real, aihpi/workshop-rag at 957bbfc | n/a | pass | 30 rows in 27 minutes: nine notebooks exported, Qdrant started and removed through `dryrun-957bbfc`, the key copied and never written to the outputs; found a notebook that overwrites committed files and four README contradictions |

Changes made from these runs: the state folder name is fixed (`<last two URL segments>`), because iteration 1 named it three different ways and the skip rule depends on it; steps that start a server have one rule (background, `timeout 60`, `curl`, stop); body trimmed to under 800 words. The fixture READMEs now carry a literal clone command and the notebooks show their result with `mo.md`, after the first baseline showed that `marimo run` hides `print`.

Open: two runs wrote the report in British English because the user's own CLAUDE.md asks for it, which the requirements allow.
