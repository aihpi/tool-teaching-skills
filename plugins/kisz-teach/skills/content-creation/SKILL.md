---
name: content-creation
description: "Entry point for learning material: asks for the mode (no, lite, full) and routes to slides-creation (one deck), marimo-creation (one notebook) or workshop-creation (two or more components). Use whenever the user wants to build, plan, improve, shorten, check or review a presentation, lecture, workshop, course, curriculum, learning outcome or teaching material, before any pptx, marimo or slide tooling is touched, and when material already exists and should be refined or reviewed. Triggers: \"slides\", \"deck\", \"workshop\", \"curriculum\", \"learning outcome\", \"plan.md\", \"PINGO\", \"Vortrag\", \"Präsentation\", \"Folien\", \"Foliensatz für den Workshop\", \"Vorlesung\", \"Seminar\", \"Schulung\", \"Kurs\", \"Lehrmaterial\", \"Lernziel\". Asks for the mode first; \"no\" means the deck or notebook is built directly without a plan."
---

# Content creation

This skill routes. It asks two questions, hands over to one of three skills in this plugin, and stops. The didactics (learning need first, plan before material, one new thought per step, surprise before explanation) live in the three skills and in the shared references of this folder, which they read through `${CLAUDE_PLUGIN_ROOT}/skills/content-creation/references/`.

## Step 1: mode

Ask one question, with a recommended answer, and wait:

"Which mode? `no`: build the deck or notebook directly, no plan, no review. `lite`: plan in the lean format, you review it, then build; no audience and presenter roles. `full`: lite plus the planning detail (Roam beats, main ideas, visuals, checkpoints) and the audience and presenter roles. Recommended: `no` for a handful of slides, `lite` for a talk or a single notebook, `full` for a workshop or anything over 45 minutes."

- `no`: do not use these skills. Build the deck with the `pptx` skill from the AISC template in `hpi-corporate-design/assets/templates/` with `hpi-corporate-design` applied, or the notebook with `marimo-creation`'s `references/marimo.md` rules and `hpi-corporate-design`. Write no `plan.md`. End this skill.
- `lite` and `full`: continue with step 2. The mode is written into the plan header and every downstream skill reads it there.

## Step 2: route by format

Infer the format from the request and the target folder (the folder the user names, otherwise the working directory), state it in one line, and hand over:

| Request | Skill |
|---|---|
| one slide deck, a talk, a lecture section | `slides-creation` |
| one marimo or Jupyter notebook, a conversion of one | `marimo-creation` |
| a workshop, a course, anything with two or more components (deck plus notebook, deck plus exercise, several sessions) | `workshop-creation` |
| a folder that already holds a `plan.md` | the skill its `Level` field names: `single` with `Format: slides` is slides-creation, `single` with `Format: notebook` is marimo-creation, `workshop` or `component` is workshop-creation |

Hand over by loading that skill with the mode, the folder and anything the user already said. Do not interview here; the target skill asks its own questions and skips what it can read.

## Shared references

The three skills read these files from this folder: `references/outcomes.md` (outcome levels, goal grammar), `references/structure.md` (Roam storyline, Kolb cycle, component catalog, gap rule), `references/audience.md` (learner segments), `references/assets.md` (explanation anchors), `references/interview.md` (the questions, by mode), `references/levels.md` (workshop and component procedures), `references/plan-template.md` (workshop meta plan), `references/plan-component-template.md`.

Outside Claude Code (claude.ai, Cowork) there are no subagents and no plan panel: the target skills then play the roles inline and review the plan in chat.

## Purpose

One run asks the mode, states the format, and hands over to one skill. It is done when the reply names the mode and the target skill in one line, or, on `no`, when the deck or notebook was built without a `plan.md` and the reply says so.

## Authority

Decide alone: the recommended mode, the format when the request and the folder agree. Propose: the format when the request is ambiguous ("a workshop with one deck and one notebook: workshop-creation, agree?"). Never: decide anything about content, interview, write a file. Budget: two questions per run; a third question means the format is unclear and the run stops with what it knows.

## State

Nothing persists; the mode lives in the plan header the target skill writes. A repeated run on a folder with a `plan.md` reads the mode from that header and asks for it again only when the header has none.

## Rules

Ask the mode with the recommendation, then wait. Name the target skill before loading it. Do not summarize the didactics here; the target skill carries them.

## Handoffs

In: the request, the target folder, anything the user already said. Out: mode, folder and the request to slides-creation, marimo-creation or workshop-creation; on `no`, to the `pptx` skill with `hpi-corporate-design` or to the marimo rules. Escalate at once: a format the folder contradicts (asks for slides, folder holds a workshop plan); say so and ask which applies. Refuse: an interview question, a plan file, any content decision.

## Exceptions

A failed hand-over (target skill not installed) ends the run with the skill name and the install hint. Budget reached: stop with the two answers collected. Contradiction between request and folder: ask, do not guess. Duplicate run on the same folder: go straight to step 2 with the mode from the plan header.

## Tests

`${CLAUDE_PLUGIN_ROOT}/tests/content-creation/README.md` lists the runs for this router and for the three skills.
