---
name: workshop-creation
description: "Plans a workshop or course with two or more components (deck sections, notebooks, exercises, discussions) in a meta plan.md with a confirmed component overview, interface blocks and a change log, then hands each component to slides-creation or marimo-creation and runs the integration review. Use when content-creation routes a workshop, course or curriculum here, or when a user with a plan.md of Level: workshop or component says \"next component\", \"refine S1.2\", \"integration review\", \"Workshop planen\", \"nächste Komponente\", \"Workshop-Plan überarbeiten\"."
---

# Workshop creation

Material with two or more components: a meta `plan.md` owns everything that crosses a component boundary; each component has its own plan and is built by `slides-creation` (deck sections) or `marimo-creation` (notebooks); exercises, discussions and other modules are planned here in the component plan and built by the creator role directly. Shared references live in `${CLAUDE_PLUGIN_ROOT}/skills/content-creation/references/` (`CC/`); the procedures for both levels are `CC/levels.md`, the templates `CC/plan-template.md` (meta) and `CC/plan-component-template.md`. Load `kisz-writing` before writing any plan.

Mode comes from the router or the meta plan header. `lite`: meta plan, overview confirmed in the plan panel, components built one by one, no audience and presenter roles, no integration review beyond your own time balance. `full`: everything in `CC/levels.md`, including the review pair per component and the integration review at the end.

## Definitions

A component is one self-standing piece with its assets: a deck section, a notebook, an exercise, a discussion. A deck split by other components is several section components that write into one deck file owned by the meta level (title slide, agenda, dividers, appendix). Each component has an interface block in the meta plan (ID, type, minutes, goals served, entry state, exit state, assets, file with slide range, version); the component plan holds a read-only copy. Only the meta level changes an interface field, only after the user confirms, through the change log.

```
<workshop>/
├── plan.md                    Level: workshop
├── shared/
└── components/<ID>-<slug>/    plan.md (Level: component), assets/
```

## Create

1. Read any inspiration the user names.
2. Interview with `CC/interview.md` (all rounds in full mode; in lite mode rounds 1 and 2 plus the overview questions), one question at a time with recommended answers.
3. Component overview first: the session and component tables of section 5 of the meta plan without any rows of detail, with types from the catalog in `CC/structure.md` and minutes from its heuristics. Confirm it in the plan panel (`EnterPlanMode`, write the overview into the harness plan file, revise on comments, `ExitPlanMode` on "Go"); in chat otherwise.
4. Write the meta plan (`CC/plan-template.md`, `Level: workshop`): sections 1 to 4, the confirmed overview, one interface block per component, cross-component bridges, parking lot, expectations, an empty change log. Create the component folders. Full mode: review pair on the meta plan, fold findings in. Loop with the user until the status log has the approval line.
5. Components in overview order, one at a time, each at component level (`CC/levels.md`): interface check, component plan from `CC/plan-component-template.md` (a deck section uses the slide blocks of `slides-creation/references/slide-plan-template.md` in its section 3; a notebook the cell table of marimo-creation), plan panel review, then hand the build to slides-creation or marimo-creation with `Level: component`, or spawn creator directly for an exercise or discussion. Full mode adds the review pair and the light integration check (presenter, `Check: light`) per component.
6. After the last component, full mode: integration review (`Check: integration`) over the whole workshop; lite mode: your own time balance against the slot from the meta plan. Report.

When the session grows long (as a guide, after the third component), suggest continuing in a new session in the same folder; the interface check makes that safe.

## Refine and review

Refine: read the meta plan and only the component plans the change touches; interface changes go through the change log and a confirmation. Review of material without a plan: split it into components by the definition above, write the meta plan skeleton with the overview and interface blocks, let the user confirm the split, then review each component with its skill.

## Numbers

Every minute, percentage and slide count reported to the user comes from the meta plan. Two roles estimating the same deck will disagree; show one figure and, if needed, the range.

## Purpose

One run takes one workshop from the request to its built components as far as the session carries it: interview, component overview confirmed in the plan panel, meta plan with interface blocks, then each component through slides-creation, marimo-creation or the creator role. It is done when the meta plan's status log has the approval line, every component has a result line or is listed as open, and in full mode the integration review has reported.

## Authority

Decide alone: the split into components when the user describes the material, the time heuristics, the order of component work. Propose: every interface value and every change to one; the user confirms. Never: change an interface field without the change log and a yes; build a component before its plan has the approval line; skip the overview confirmation. Budget: three plan-panel rounds for the overview, three per component plan; then stop and list what is open.

## State

The meta plan, the component plans and their status logs persist in the workshop folder; nothing else. The change log in the meta plan is the only record of interface changes.

## Rules

Load `kisz-writing` before writing any plan; `hpi-corporate-design` before the creator builds an exercise or discussion handout directly (the deck and notebook skills load it themselves). No evidence line, it did not happen: every component run has its status log line. Every minute and slide count reported comes from the meta plan.

## Handoffs

In: mode, folder and request from the router; the component procedures from `CC/levels.md`. Out: deck sections to slides-creation and notebooks to marimo-creation with `Level: component`; exercises and discussions to the creator role. Escalate at once: a role that returns `escalation`; a contradiction between two plans or two roles (ask, never choose a side); a session that grows long (suggest a new session after the third component). Refuse: building a component before its approval line; an interface change without the change log.

## Exceptions

`CC/levels.md`: a failed run is retried once then played inline; budget reached returns `incomplete`; escalation stops; contradictions between plans or roles are asked, never resolved by choosing a side; a creator run on a component without a result line is asked about before another starts.

## Tests

`${CLAUDE_PLUGIN_ROOT}/tests/workshop-creation/README.md` (three runs of this skill); the role runs are in `${CLAUDE_PLUGIN_ROOT}/tests/content-creation/README.md`.
