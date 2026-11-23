---
name: marimo-creation
description: "Plans one teaching notebook as a cell table in plan.md, reviews it with the user, then builds the marimo notebook with the creator role (participant view, hidden code, buttons and spinners for slow work, HPI theme) and, in full mode, the audience and presenter roles; also converts Jupyter notebooks to marimo. Use when content-creation routes a notebook here, or when a user says \"build the notebook\", \"marimo notebook\", \"convert this ipynb\", \"Notebook für den Workshop\", \"Notebook überarbeiten\", \"review this notebook\"."
---

# marimo creation

One notebook, one `plan.md` with a cell table, the user reads every markdown cell before it exists. Shared references live in `${CLAUDE_PLUGIN_ROOT}/skills/content-creation/references/` (`CC/`); the notebook rules are in `references/marimo.md` here. Load `kisz-writing` before writing the plan, `hpi-corporate-design` (marimo recipe) before building; `frontend-design` may decide what the corporate design leaves open, but takes colors, type and principles from `hpi-corporate-design`. Figures follow `figures-bw`.

Mode comes from the router or the plan header: `lite` (plan, user review, build, your own run check) or `full` (lite plus the audience and presenter roles).

## Modes of a folder

Same table as slides-creation: no plan and no notebook is create; plan without notebook is build after asking whether the plan is current; both is refine; notebook without plan is review (read the notebook, write the cell table from it, confirm, offer refine). An `.ipynb` without a plan is a conversion: write the cell table from its cells, confirm, then build with the conversion steps of `references/marimo.md`.

## Create

1. Read any inspiration the user names.
2. Interview with `CC/interview.md` (lite subset or all rounds), one question at a time with recommended answers.
3. Write `plan.md`: header (`Level: single`, `Mode`, `Format: notebook`, `Notebook flavour: marimo`, language, slot, learner, key message, goals, status log), then the cell table:

   | # | Cell | Purpose | Final text or code sketch | Expected output | Checkpoint |
   |---|---|---|---|---|---|

   followed by FAQ cells listed separately, a Notes section for steering ("precompute the figure", "one search per chunk size"), and in full mode the Kolb order of the notebook (do, reflect, conceptualise, apply) as one line per phase.
4. Review loop: in Claude Code through `EnterPlanMode` as in slides-creation (write the plan into the harness plan file, revise on comments, `ExitPlanMode` on "Go", copy to `plan.md`, status line `approved by <user> (plan panel "Go")`); otherwise in chat with `confirmed by <user> ("draft now")`. No build before that line.
5. Full mode only: review pair on the plan first.
6. Build: spawn creator (task block as in slides-creation, `Component: notebook`). The creator runs the notebook and the checks of `references/marimo.md` (Verify). Full mode: review pair on the notebook, fixes through the plan, creator again after a yes. Lite mode: run `python3 -I "${CLAUDE_PLUGIN_ROOT}/tests/content-creation/check_marimo.py" <nb>.py --run` yourself and report PASS or FAIL with the evidence.

## Refine and review

As in slides-creation, with the cell table instead of slide blocks and the notebook itself as material (the roles can read `.py` files; no outline step).

## Rules that are easy to miss

- Only the blocks a participant sees count against the plan's cell count; setup, state and work cells that render nothing do not (`references/marimo.md`).
- Optional detail goes into an accordion, never into the main path.
- A button that may be pressed once is spent through state; without a limit in the plan the button stays pressable and the creator reports the missing rule as a plan gap.
- Every notebook runs end to end before it is reported; a clean exit code alone does not prove it (search the export for `Traceback` and `NameError`).

## Purpose

One run takes one notebook from the request to a running marimo file: interview, cell table, plan-panel approval, creator run, and the check (`check_marimo.py --run` in lite mode, the review pair in full mode). It is done when the status log has the approval line and one line per role run, the notebook ran end to end, and the reply reports PASS or FAIL with the failing checks.

## Authority

As in slides-creation: decide question order and recommendations alone; propose every cell text, the user confirms through the plan panel. Never: build before the approval line, invent a missing cell, leave a notebook unrun. Budget: three plan rounds per run.

## State

`plan.md` persists in the notebook's folder; nothing else. The harness plan file is a working copy.

## Rules

Load `kisz-writing` before the plan and `hpi-corporate-design` (marimo recipe) before building; `references/marimo.md` decides what a participant sees. No evidence line, it did not happen: the PASS or FAIL line names the checks and the export search for `Traceback` and `NameError`.

## Handoffs

In: mode, folder and request from the router or workshop-creation; an `.ipynb` to convert. Out: the notebook to the user or back to workshop-creation. Escalate at once: a notebook that cannot run for a reason outside the material (missing dependency, unavailable service), reported by the creator; a role that returns `escalation`. Refuse: building without the approval line; a notebook reported as done without a run.

## Exceptions

As in slides-creation: failed role run retried once then inline; budget reached stops with the open points; a contradiction between plan and notebook is a refine; a duplicate creator run is asked about first.

## Tests

`${CLAUDE_PLUGIN_ROOT}/tests/marimo-creation/README.md` (three runs of this skill); the role runs are in `${CLAUDE_PLUGIN_ROOT}/tests/content-creation/README.md`.
