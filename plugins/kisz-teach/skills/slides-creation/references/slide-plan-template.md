# Slide plan template

The slide plan is `plan.md` in the deck's folder (for a deck section of a workshop, section 3 of the component plan). It holds exactly the text that will be on the slides, nothing more. Plain Markdown only: headings, lists, sublists (`--`), bold, italic. The user reads every line; the creator formats it; nothing appears on a slide that is not here.

```markdown
# <Deck title>

## Header

- Level: single
- Mode: <lite | full>
- Format: slides
- Language: <de | en-US>
- Slot: <minutes, date>
- Setting: <room or online, group size>
- Template: <AISC Light | path to another pptx template>
- Quiz: <pingo | none>
- Inspiration: <paths to similar decks, or none>
- Learner: <one sentence: role, prior knowledge, what brought them here>
- Key message: <the one sentence they remember a month later>
- Goals: <G1 ...; G2 ...; one line each, grammar in content-creation/references/outcomes.md>
- Status log:
  - <date> plan written
  - <date> approved by <user> (plan panel "Go")

# Slide 1
## Title: Introduction
## Content:
- This is the introductory slide
- Later slides contain only the text shown here
-- a sub-bullet

# Slide 2
## Title: Organigram
## Content:
A flowchart depicting how the process runs

# Slide 3
## Title: Thank you
## Content:
Photo of the speaker and "Thank you"

# Notes
Steering hints for the LLM that never appear on a slide, for example "only black and white", "the flowchart on slide 2 has four boxes", "no photos".

# Planning detail
<full mode only; absent in lite mode. One line per slide, for completeness; the user need not read it.>
- Slide 1: beat destination; main idea <one>; sub-ideas <two or three>; visual none; checkpoint <question to the room>
- Slide 2: beat route; ...
```

Rules:

- A visual is one prose line inside Content, where it sits on the slide ("A flowchart depicting how the process runs"). The creator builds it; the Notes section may constrain it.
- No speaker notes, ever.
- More than five bullets on one slide is a soft warning: the creator says so in its report and builds the slide as written.
- Appendix slides follow the last content slide under `# Appendix` with the same `# Slide N` blocks, numbered on from the main path.
- Title slide, agenda and section dividers are ordinary `# Slide N` blocks; a divider has only a Title line.
- In a workshop, a deck section component uses the same blocks in section 3 of its component plan, numbered within its slide range; the meta level owns title slide, agenda, dividers and appendix.
