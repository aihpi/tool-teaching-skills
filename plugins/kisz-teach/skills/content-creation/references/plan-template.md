# Meta plan template

This template is the meta plan of material with two or more components (`Level: workshop`), used by `workshop-creation`. One deck uses `slides-creation/references/slide-plan-template.md`, one notebook the cell table of `marimo-creation`. Component plans use [plan-component-template.md](plan-component-template.md). Copy the skeleton below into `plan.md` in the project folder. Keep the headings; drop the instructions in angle brackets once filled. The plan is written in the language of the material, with the fixed headings kept in English so that agents find them.

Section 5 holds only the overview tables and one interface block per component; the rows with final text live in the component plans.

```markdown
# <Title>

## 1. Header

- Level: workshop
- Mode: <lite | full>
- Format(s): <workshop | slides | notebook | handout | other: unit agreed with the user>
- Language: <de | en-US>
- Slot: <total minutes, date, time of day>
- Setting: <room or online, group size, devices available>
- Notebook flavour: <marimo | none>
- Template: <AISC Light | path to another pptx template | none>
- Quiz: <pingo | none>
- Inspiration: <paths to similar material, or none>
- Status log:
  - <date> interview round 1
  - <date> confirmed by <user> ("draft now")

## 2. Learner

<One paragraph about a real person: role, prior knowledge, tools they already use, what brought them here, how they prefer to engage. Segment and profile from references/audience.md.>

- Segment: <from the catalog>
- Profile: <Entscheider:in | Product- oder Projektrolle | AI Engineer | Generalist:in>
- Technische Tiefe: <nicht-technisch .. hoch-technisch>
- "I aim to ...": <the goal in their words>
- "I need ...": <what must be true for them to use the result next week>

## 3. Results

| Level | Result | Statement |
|---|---|---|
| Cognitive | Key Message | <the one "aha" they take home, one sentence> |
| Skill-based | Final Destination | <the tangible artefact plus the ability they own afterwards> |
| Affective | Transfer Value | <why and how they move on; the designed moment that produces it> |

## 4. Learning goals

<One line per goal. Grammar in references/outcomes.md.>

| # | Kompetenz (Niveau) | Profile | Die Teilnehmenden können ... / Participants can ... | Observable as |
|---|---|---|---|---|
| G1 | <Verstehen & Einordnen (2)> | <all> | <object, condition, infinitive verb> | <what an observer sees> |

## 5. Structure

<Keep the session table, the component tables and the interface blocks; the slide blocks and cell rows live in the component plans.>

### Workshop

| Session | Subject | Minutes | Goals served |
|---|---|---|---|
| S1 | <subject> | <min> | G1, G2 |

#### S1 <subject>

| # | Component | Subject | Minutes | Goal | Anchor | Beginner variant | Advanced variant |
|---|---|---|---|---|---|---|---|
| S1.1 | <type from references/structure.md> | <subject> | <min> | G1 | <analogy | visual | case> | <or "same"> | <or "same"> |

##### S1.1 interface

| Field | Value |
|---|---|
| ID, type | <S1.1, type from references/structure.md> |
| Minutes | <min> |
| Goals served | <G1, G2> |
| Entry state | <what the learner knows and has open when the component starts> |
| Exit state | <what the learner knows or has produced when it ends> |
| Assets | <own assets; any from shared/> |
| File | <target file; for a deck section, the slide range> |
| Version | <1> |

Deck file (when deck sections exist): <path>. Owned by the meta level: title slide, agenda, section dividers, appendix.

## 6. Bridges

| From | To | The one new thought |
|---|---|---|
| <slide 3 / S1.2> | <slide 4 / S1.3> | <one sentence> |

<Only bridges between components; bridges inside a component live in its component plan.>

## 7. Parking lot

| Item | Destination | Reason |
|---|---|---|
| <idea or text cut from the main path> | <FAQ | appendix | drop> | <why it is not needed for the story> |

## 8. Expectations and pre-communication

- Told beforehand: <what participants receive before the day: agenda, goals, prerequisites as a recommendation, what to install or bring>
- Expectation check on the day: <how expectations are collected and matched to the agenda, for example a check-in question>
- Interaction: <quizzes, polls, discussion slots, with minutes>
- Time-content balance: <total content minutes vs slot, buffer>

## 9. Change log

| # | Date | Component | Field | Old | New | Reason | Status |
|---|---|---|---|---|---|---|---|
| C1 | <date> | <S1.2> | <minutes> | <25> | <35> | <why> | <requested, confirmed, rejected> |

<Only confirmed changes raise the interface version. A requested change blocks work on that component until the user decides.>
```

## Filling order

Sections 1 to 3 come out of the first interview round. Section 4 follows from 3. Section 5 is confirmed in the plan panel before anything else is written. Sections 6 to 8 are checked by the presenter role in full mode, so fill them before the first review. Fill the interface blocks together with the overview, before any component plan is written.
