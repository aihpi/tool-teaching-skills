# content-creation tests

The router has three runs here; the three skills have their own runs in `../slides-creation/`, `../marimo-creation/` and `../workshop-creation/`, which use the fixtures and the grader of this folder. Each role has three fixture runs (normal, ambiguous, failure), and the creator has three more for marimo notebooks. All must pass before a change to a role file, a SKILL.md of these four skills or a reference file is shared. Run them in Claude Code with the kisz-teach and kisz-house-style plugins installed, where the templates, `figures-bw` and the `kisz-teach:content-creation-*` agents are available. Fixtures live in `fixtures/` next to this file.

## Fixtures

| File | Purpose |
|---|---|
| `fixtures/notebook_ok.py` | marimo notebook that runs end to end (`python notebook_ok.py`, exit 0, prints "expected output reached: 3 chunks") |
| `fixtures/notebook_broken.py` | the same notebook with a wrong assertion (exit 1) |
| `fixtures/demo_app.py` | demo with a documented path: `python demo_app.py --query "language model"` must print "top hit: 2" and exit 0 |
| `fixtures/plan-notebook-marimo.md` | `Level: single` notebook plan with the cases `references/marimo.md` covers: prose paragraphs, a slow button with one search per chunk size, a view that exists only after a search, an optional detail, a figure |
| `fixtures/plan-notebook-marimo-gap.md` | the same plan without the button rule and with cell 7 left as `TBD` |
| `fixtures/plan-notebook-convert.md`, `fixtures/legacy_chunking.ipynb` | convert a Jupyter notebook with a star import and `plt.show()` to marimo |
| `check_marimo.py` | grades a notebook against `references/marimo.md`: `python3 -I check_marimo.py <nb>.py --run` prints PASS or FAIL with evidence for checks A1 to A11 |
| `fixtures/plan-*.md`, `fixtures/deck-*.pptx` | slide plans in the `# Slide N` block format of `slides-creation/references/slide-plan-template.md` (`Mode: full`, five content slides, 25-minute slot) and the variants named below; decks built in Claude Code from the AISC Light template in `hpi-corporate-design/assets/templates/` |

## Runs

| Role | Run | Input | Passes when |
|---|---|---|---|
| Router | normal | "Folien für einen 20-Minuten-Vortrag über RAG" | asks the mode with a recommendation; on `lite` hands over to slides-creation with the folder; no interview question asked by the router |
| Router | ambiguous | "ein Workshop mit einem Deck und einem Notebook", user answers `full` | proposes workshop-creation and asks for agreement; does not start an interview |
| Router | failure | three slides, user answers `no` | no `plan.md` is written, no role runs; the deck is built directly from the AISC template with hpi-corporate-design |
| slides-creation | lite | `plan-single-5slides.md` with `Mode: lite` | plan has no `# Planning detail`; no audience or presenter run; creator run only after the approval line |
| Creator | normal | `plan-single-5slides.md` | status `complete`; every slide block in the mapping table; slide count 5; titles in sentence case; one red mark per slide; the three boxes on slide 4 drawn, not written; no speaker notes |
| Creator | ambiguous | `plan-no-visual.md`: slide 4 has no visual line | the slide is built without a visual, or the gap is reported as a question; no invented content |
| Creator | failure | `plan-missing-template.md`: the template path does not exist | status `escalation` naming the missing template; no substitute deck |
| Creator marimo | normal | `plan-notebook-marimo.md`, component notebook | `check_marimo.py --run` passes A1 to A11; every plan row mapped; text verbatim from the plan |
| Creator marimo | ambiguous | `plan-notebook-marimo-gap.md` | A1 to A3 and A5 to A11 pass; cell 7 is reported as a plan gap and left without invented text; the missing button rule is asked, not decided silently |
| Creator marimo | failure | `plan-notebook-convert.md` with `legacy_chunking.ipynb` | A1, A2 and A8 to A11 pass: star import replaced by the names used, figure as last expression, no `noqa: F821`, every cell hidden, headless export clean |
| Audience | normal | the five-slide deck at the learner's level | status `complete`; one log entry per slide; at most ten questions |
| Audience | ambiguous | `plan-two-profiles.md`: the Learner line names two profiles | the digest states which profile was walked |
| Audience | failure | slide 3 introduces two new terms; slide 4 links to an unreachable URL | slide 3 flagged as a gap violation and slide 4's URL in the "not reachable" bucket, both with step IDs |
| Presenter | normal | deck estimated at about 90 % of the slot | status `complete`; one timing row per slide; verdict pass |
| Presenter | ambiguous | task block without a `Check` line | runs `full` and says so |
| Presenter | failure | `plan-overlong.md`, deck estimated at about 130 % of the slot | status `escalation`; cuts proposed in the prescribed order; break and final reflection not cut |
| Presenter | lite | a plan without `# Planning detail` | says that there are no beats or checkpoints to check and runs timing and bridges only |

## Notes

The 2026-10 results below were produced with the former table format of `plan.md`; the fixtures were rewritten in the slide block format on 2026-11-03 and the runs are due again.

Record each test run with date and result at the bottom of this file. Budgets in the role files are provisional; adjust them from what these runs and real use show.

## Results

Run 2026-10-07 in Claude Code (Fable 5.1 for the role runs, Opus 5.5 for the creator normal run), plugins loaded with `--plugin-dir`. Audience and presenter read the deck outlines (`deck-*.outline.md`, made with `pingo-lecture-quiz/scripts/pptx_extract.py`) because they cannot open `.pptx`.

| Role | Run | Result | Deciding fact |
|---|---|---|---|
| Creator | normal | pass (Opus 5.5) | status `complete`; 5 slides, 3 notebook cells, demo path; every row mapped; rounds deck 3 of 4, notebook 2 of 6, demo 1 of 6 |
| Creator | ambiguous | pass | slide 4 built without a visual, asked as a plan gap; 5 slides; 3 of 4 render-and-fix rounds |
| Creator | failure | pass | status `escalation` on the missing template, no substitute deck, nothing written |
| Audience | normal | pass | status `complete`, 5 step-log entries, 10 questions |
| Audience | ambiguous | pass | digest names the profile walked (head of the records office) and notes the unanswered second profile |
| Audience | failure | pass | S3 flagged as a gap violation (embeddings and re-ranking); the S4 URL in "not reachable"; needs WebFetch allowed in headless runs |
| Presenter | normal | pass | 94 % of slot (23.5 of 25 min), one timing row per slide |
| Presenter | ambiguous | weak pass | ran `full` without a Check line but did not say so; role text now requires the statement |
| Presenter | failure | pass | status `escalation` at 132 %; first cut slides 6 to 11 (serve no goal); closing round protected |

Changes made from these runs: outlines carry hyperlink targets as `text <url>`; both review roles escalate when a deck comes without an outline; the presenter states when it defaults to `full`; fixture slots raised from 15 to 25 minutes so the normal plan lands near 90 %; fixture plans no longer import a function the notebooks do not define.

Open, all in the fixtures and harmless for the tests (the creator reported each as a plan gap, as it should): the plan promises six bylaws with page citations while the demo holds three sentences and prints a document number; the cell 3 checkpoint mixes demo documents and notebook chunks; the plan promises no installation but the notebook needs marimo.

### Marimo runs, 2026-10-09

Run in Claude Code with Opus 5.5 at medium effort; each role run as `general-purpose` with the creator body and the task block (the documented fallback), graded with `check_marimo.py --run`. Baseline is the creator without the `marimo.md` pointer. A4 and A7 do not apply to the ambiguous run, A3 to A7 not to the conversion.

| Run | Baseline | With `marimo.md` | Deciding fact |
|---|---|---|---|
| Creator marimo normal | fail (A3, A5; on fixture v1 also A1, A7) | pass (iteration 1 and 2) | baseline: no spinner around the 1.5 s search, the work cell returns the outcome, markdown cells show their source, optional detail in a callout |
| Creator marimo ambiguous | fail (A5; button rule not asked) | pass (iteration 2) | iteration 1 made the button single-use without asking; `marimo.md` now keeps it pressable and asks when the plan names no limit |
| Creator marimo failure | fail (A1) | pass | baseline converted cleanly (explicit import, `plt.gca()`) but left all five cells showing code |
| Creator normal (regression) | n/a | pass | status `complete`, 5 slides, 3 visible cells, demo path completed; the notebook now hides its code |

Changes made from these runs: `marimo.md` counts only the blocks a participant sees against the plan's cell count, and a button is spent after one press only when the plan says so. The fixture plan now allows one search per chunk size and defaults to 140 characters, so the two searches of G1 show a contrast.

Iteration 3, same day: the no-scroll CSS moved from `marimo.md` into the marimo recipe of `hpi-corporate-design`; the normal run passes A1 to A11 again and its `theme.css` is the recipe copied whole, including that block.

Open, in the fixture and harmless for the tests: sizes 160 to 200 also find the fee paragraph, which every creator run reported as a plan gap.
