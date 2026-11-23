# Component plan template

A component plan holds the detail of one component of a workshop with two or more components. The meta plan (`plan.md` at the workshop root, `Level: workshop`) owns everything that crosses a component boundary; this file owns everything inside the component. Copy the skeleton into `components/<ID>-<slug>/plan.md`. Keep the headings in English so that agents find them; write the content in the language of the material.

Sections 1 to 4 of the meta plan (learner, results, learning goals) are not repeated here. Read them from the meta plan.

```markdown
# <ID> <Subject>

## 1. Header

- Level: component
- ID: <S1.2>
- Meta: ../../plan.md
- Status log:
  - <date> created from interface version <n>
  - <date> confirmed by <user> ("draft now")

## 2. Interface (read-only copy)

<Copied from the meta plan. Never edit here; changes go to the meta plan's change log as a change request.>

| Field | Value |
|---|---|
| ID, type | <S1.2, notebook> |
| Minutes | <min> |
| Goals served | <G2, G3> |
| Entry state | <...> |
| Exit state | <...> |
| Assets | <...> |
| File | <target file; for a deck section, the slide range> |
| Version | <n> |

## 3. Structure

<Keep only the block for this component's type. Columns as in plan-template.md, section 5.>

### Workshop module (exercise, discussion, demonstration and other activities)

<Kolb order: do, reflect, conceptualise, apply. Then the steps, one new thought each, with the exercise instruction as the participant reads it.>

| # | Step | Minutes | Instruction or text | Beginner variant | Advanced variant |
|---|---|---|---|---|---|
| 1 | <step> | <min> | <final text> | <or "same"> | <or "same"> |

### Slides (deck section)

<One `# Slide N` block per slide, numbered within this component's slide range, in the format of `slides-creation/references/slide-plan-template.md`: `## Title:` and `## Content:` with exactly the on-slide text, then `# Notes` for steering and, in full mode, `# Planning detail`. No title slide, agenda, section divider or appendix here; the meta level owns them.>

### Notebook

| # | Cell | Purpose | Final text or code sketch | Expected output | Checkpoint |
|---|---|---|---|---|---|
| 1 | md | <purpose> | <final text> | <none> | <question> |

FAQ cells: <same table, listed separately>

## 4. Internal bridges

| From | To | The one new thought |
|---|---|---|
| <step 1> | <step 2> | <one sentence> |

<The first row starts from the entry state, the last row ends at the exit state.>

## 5. Parking lot

| Item | Destination | Reason |
|---|---|---|
| <idea cut from the main path> | <FAQ, appendix or drop> | <why> |

<Appendix items for a deck section are handed to the meta level, which owns the appendix.>
```

## Filling order

Section 2 is copied first, from the current meta plan. Section 3 is drafted by you and read by the user. Section 4 is checked by the presenter role, so fill it before the first review.
