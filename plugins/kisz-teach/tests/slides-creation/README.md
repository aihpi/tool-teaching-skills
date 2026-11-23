# slides-creation tests

Fixtures and the grader live in `../content-creation/fixtures/` and `../content-creation/check_marimo.py`; the role runs (creator, audience, presenter) and their recorded results are in `../content-creation/README.md`. Run in Claude Code with the kisz-teach and kisz-house-style plugins installed.

| Run | Input | Passes when |
|---|---|---|
| normal | `plan-single-5slides.md` with `Mode: lite`, user says "Go" in the plan panel | no `# Planning detail` in the plan; no audience or presenter run; creator spawned only after the approval line; five slides in sentence case with one red mark each; no speaker notes |
| ambiguous | a folder with `plan.md` and a deck, user asks for "changes" without naming them | the skill lists where plan and deck outline diverge and asks which to change; no creator run before the answer |
| failure | `plan-missing-template.md` (template path does not exist), user says "Go" | creator returns `escalation` naming the missing template; no substitute deck; the status log records the escalation |

## Results

| Date | Model | Run | Result | Deciding fact |
|---|---|---|---|---|
| TBD | | normal | | |
| TBD | | ambiguous | | |
| TBD | | failure | | |
