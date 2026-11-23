# Assets and explanation anchors

An asset is whatever carries a step beyond a sentence of prose. Pick by what the step must do to the learner, not by what is convenient to build. Section 5 of `plan.md` names one anchor per component or slide, or states why none is needed.

## Three explanation anchors

Three ways to make new things stick (AISC didactics workshop, 08.09.2026):

| Anchor | Does | Source |
|---|---|---|
| Analogy | maps the familiar onto the new, so the learner reuses an existing knowledge structure | Gentner 1983, Structure-Mapping |
| Visual | represents the idea in a verbal and a visual code, two pathways for retrieval | Clark and Paivio 1991, Dual Coding |
| Case | grounds the concept in a concrete situation, connecting experience, reflection, concept and action | Kolb 1984, Experiential Learning |

Use the anchor the Rahmenlehrplan's "Mögliche Kontexte" suggests: a real situation the learner recognises is the best case.

### Analogy

Use one when the mechanism is unfamiliar but its shape is not, and drop it the moment the learner has the real thing. State where the analogy breaks in the same breath, otherwise the break becomes a misconception to undo later.

### Visual

Reach for a figure when the claim is about a shape, a distribution, a comparison or a flow. A figure whose claim can be read as a sentence is a sentence; write the sentence. Every figure carries one claim, stated in the caption or on the slide. Figures follow `figures-bw`; everything around them follows `hpi-corporate-design`.

### Case

A worked example on data or in a context that looks like the learner's own. A toy corpus teaches the mechanism; a real one teaches that the mechanism survives contact with their Monday. The last module of a workshop and the last beat of a talk earn their transfer value here.

## Surprise before explanation

The strongest asset puts the learner in the wrong, or in the unexpected, before the explanation arrives. It creates the gap the explanation then fills.

- **Predict then reveal.** Ask for a guess, then show the measurement: a poll, a show of hands, a dropdown in a notebook, a rhetorical question before the counter-intuitive number.
- **Open with the finding.** For talks, lead with the result that contradicts the assumption ("precision up 40 % by retrieving fewer documents") and explain how only after they want to know.
- **Blind tuning.** Give participants the controls and no theory, let them optimize, record the score, teach, let them try again.
- **A task harder than it looks.** A matching exercise with items that are genuinely indistinguishable teaches why they are indistinguishable.

Design the failure so that it is the material's fault, never the learner's. "Nobody matched more than two, and here is why that was impossible" lands; "most of you got it wrong" does not.

## Interactive widget (marimo)

The right asset when the relationship between two quantities is the lesson. The control maps to the concept (a slider labeled `k` teaches; one labeled `batch_size` does not). The response is immediate; precompute if live computation takes more than a second. Constrain the search with an evaluation budget, so clicking becomes choosing. Hide the explanation until after they have formed a hypothesis.

## Peer or audience exercise

Anything that makes participants commit an answer in front of each other: a live poll, a matching task, pair work on one laptop. Keep it under five minutes and make the aggregate result part of the teaching.

## Animation

Only for a relationship over time or over a changing parameter. Short, silent, looping. A pre-rendered file is more reliable than a live rendering loop.

## Beginner and advanced variants

The same asset serves two tracks when the starting point differs: beginners modify a working example, advanced participants build from a spec. The explanation and the reflection stay shared.
