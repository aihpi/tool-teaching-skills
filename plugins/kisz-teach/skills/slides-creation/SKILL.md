---
name: slides-creation
description: "Plans one slide deck in a lean plan.md (one block per slide with exactly the on-slide text, a Notes section for steering), reviews the plan with the user in the plan panel, then builds the deck from the AISC template with the creator role and, in full mode, the audience and presenter roles. Use when content-creation routes a deck, talk or lecture section here, or when a user with a plan.md of Format: slides says \"draft the deck\", \"build the slides\", \"refine the slides\", \"Folien bauen\", \"Foliensatz überarbeiten\", \"review this deck\"."
---

# Slides creation

One deck, one `plan.md`, the user reads every sentence before it appears on a slide. Shared references live in `${CLAUDE_PLUGIN_ROOT}/skills/content-creation/references/` (abbreviated `CC/` below). Load `kisz-writing` before writing the plan and `hpi-corporate-design` before building; read `hpi-corporate-design/references/slides.md` for the layout principles.

Mode comes from the router or from the plan header: `lite` (plan, review by the user, build) or `full` (lite plus the Planning detail section and the audience and presenter roles). No mode in the header: ask once.

## Modes of a folder

| Folder contains | Do |
|---|---|
| no `plan.md`, no deck | create: interview, plan, review loop, build |
| `plan.md`, no deck | ask whether the plan is still current; if yes, build; if not, refine first |
| `plan.md` and deck | refine, unless the user asks for a review |
| deck, no `plan.md` | review: extract the outline (see Decks as material), write a plan skeleton in the slide format from it, let the user confirm, then offer refine |

## Create

1. Read any inspiration the user names.
2. Interview with `CC/interview.md`, one question at a time, each with a recommended answer, skipping what you can read. Lite asks the lite subset (language, slot, learner, key message, inspiration); full asks all rounds.
3. Write the plan from `references/slide-plan-template.md`: header, then one `# Slide N` block per slide with exactly the on-slide text, then `# Notes`, then in full mode `# Planning detail`. Mark open points `TBD` with the question that resolves them.
4. Review loop in the plan panel. In Claude Code call `EnterPlanMode`, write the slide plan into the plan file the harness names, and stop. The user reads it in the panel, comments, and you revise the same file. Only when the user approves (the panel's "Go") call `ExitPlanMode`, copy the approved text to `plan.md` in the deck's folder, and add the line `approved by <user> (plan panel "Go")` to the status log. Outside Claude Code, or if the user declines plan mode, run the loop in chat and record `confirmed by <user> ("draft now")` instead. Do not build before that line exists.
5. Full mode only: run the review pair on `plan.md` before handing it to the user the first time (see Roles); fold the findings in.
6. Build: spawn creator with the plan. Full mode: run the review pair on the deck, fix findings in the plan first (see Fixing findings), show the changed slide blocks, and spawn creator again after a yes. Lite mode: show the creator's report and stop.

## Refine

Read the plan and the deck outline. List where they diverge and what the user wants changed. Interview only on those points. Update the plan first (through the plan panel when the change touches more than two slides), then spawn creator, then in full mode the review pair.

## Review

Extract the outline, write the plan skeleton (one block per slide with the text the outline shows, header fields `TBD`), confirm the split with the user. Full mode: review pair on the outline; `review.md` next to the deck with audience findings, presenter findings, questions and answers, gaps to close, move to appendix. Lite mode: your own read against `CC/structure.md` (gap rule, concise main path) in the same file. One round only.

## Roles

Creator, audience and presenter are the agents `kisz-teach:content-creation-creator`, `-audience` and `-presenter`. Spawn with the task block:

```
Agent(subagent_type="kisz-teach:content-creation-<role>", run_in_background=false,
      prompt="## Task\nLevel: single\nMode: <lite | full>\nplan.md: <path>\nMaterial: <deck path and outline path, or none>\nComponent: deck\nCheck: <full; presenter only>\nQuestions: <audience questions; presenter only, or none>\nLanguage: <de | en-US>\nSlot: <minutes>")
```

If the type is not registered, spawn `general-purpose` with the agent file's body and the task block, and note `unrestricted tools` in the status log.

**Decks as material.** Audience and presenter cannot open a `.pptx`. Before spawning either on a deck, extract the outline and name it in the `Material:` line:

```bash
uv run --with python-pptx python "${CLAUDE_PLUGIN_ROOT}/skills/pingo-lecture-quiz/scripts/pptx_extract.py" deck.pptx -o deck.outline.md
```

**Review pair.** Audience first, then presenter with the audience's questions in its `Questions` line. Never in parallel. Lite mode never spawns them.

**Status log.** One line per role run in the plan's status log: date, role, check, status (`complete`, `incomplete`, `escalation`). No line, it did not happen.

**Fixing findings.** Fix the plan, never the deck. Show the user the changed `# Slide N` blocks (old and new) and wait for a yes before spawning creator again.

## Rules that are easy to miss

- The Content block is the slide. Nothing on a slide that is not in the plan; nothing in the plan that is not on the slide, except Notes and Planning detail.
- A visual is one prose line in Content. Figures for slides use the HPI red accent and the layout principles of `hpi-corporate-design/references/slides.md`; `figures-bw` is for notebooks and papers.
- One new thought per slide (gap rule, `CC/structure.md`). More than five bullets is a soft warning, not a block.
- Sentence case in titles even though the AISC template placeholders are set to all caps; the creator switches the caps property off.
- Every number you repeat to the user (minutes, slide count) comes from the plan header or the presenter's table, never from two sources at once.
- `Quiz: pingo` in the header: creator runs `pingo-lecture-quiz` on the finished deck.

## Purpose

One run takes one deck from the request to a built `.pptx` as far as the user's answers carry it: interview, slide plan, plan-panel approval, creator run, and in full mode the review pair. It is done when the plan's status log has the approval line and one line per role run, the creator's report names the deck file and the slide count from the plan header, and the reply says which findings were fixed and which are open.

## Authority

Decide alone: question order, the recommended answers, the plan skeleton in review mode. Propose: every slide text, every cut, every visual; the user confirms through the plan panel. Never: build before the approval line, add text the plan lacks, write speaker notes, spawn the review pair in lite mode, send or publish anything. Budget: three plan-panel rounds per create or refine run; then stop and list what is still open.

## State

`plan.md` and its status log persist in the deck's folder. The harness plan file is a working copy and may be overwritten by the next run. Nothing else is kept; an unapproved plan draft is forgotten when the session ends.

## Rules

Load `kisz-writing` before writing the plan and `hpi-corporate-design` (slides recipe and `references/slides.md`) before building. No evidence line, it did not happen: every role run has its status log line, every number comes from the plan header or the presenter's table. The Content block is the slide; nothing on a slide that is not in the plan.

## Handoffs

In: mode, folder and request from the router (or the plan header on a repeated run); inspiration decks the user names. Out: the deck to the user; for a workshop, the built section back to workshop-creation. Escalate at once: a role that returns `escalation`; a missing template; the plan and the deck outline contradicting each other (a refine, never silently resolved). Refuse: building without the approval line; speaker notes; a review pair in lite mode.

## Exceptions

A failed role run is retried once, then played inline and marked `inline after failed run`. Budget reached: stop with the plan as it stands and the open points. Contradiction between plan and deck: refine. Duplicate run: a creator run on the same plan without a result line is asked about before another starts.

## Tests

`${CLAUDE_PLUGIN_ROOT}/tests/slides-creation/README.md` (three runs of this skill); the role runs are in `${CLAUDE_PLUGIN_ROOT}/tests/content-creation/README.md`.
