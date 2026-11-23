# Slides

Layout principles for AISC decks, taken from the decks the team likes (IndiKar workshop 2026-10-28, LLM wiki talk at the RAG Forum 2026-11-02, Hands-on RAG at the AI Grid Summit 2026-10-14). They refine the slides recipe in `recipes.md`; the tokens and the one-accent rule in `SKILL.md` still apply. The creator role of kisz-teach reads this file before it builds a deck.

## Color on a deck

- One HPI-red mark per slide: the title rule, the current step, the filled point on a timeline, the one number that matters.
- At most one secondary hue per deck, chosen once (blue, orange, violet or green from `palette.md`). It colors the side band, the divider slides and the tinted backgrounds of boxes. Different blocks of a long deck may use tints of the same hue, not a second hue.
- Pale yellow (`#fde9bf`, the note token) is the callout ground: no border, 2 px radius, for the one sentence that matters on the slide (a quote, a warning, the question to the room).
- Everything else is ink, grey and rule.

## Every content slide

- Eyebrow, title, subtitle. A small section label in the side band (the block's name), a title that states the point of the slide (a finding or a question, in sentence case; switch the template's all-caps text property off), one subtitle line in grey when the title needs a second clause.
- One claim per slide. About forty words outside tables and cards. A longer explanation goes into one grey prose block at the bottom of the slide, not into more bullets.
- Fixed chrome from the template: logos top right, slide number bottom right, side band with the section label. Do not move them.

## Structure instead of bullets

- Cards: three or four numbered boxes in a row, each with a short heading and two lines of text, for steps, options or questions. Two-column question cards with a colored left border. Bullets live only inside a card, four at most; a slide with more than five bullets is a warning sign, not a rule.
- Boxes, arrows and hairlines carry the structure. A process is a row of labeled boxes joined by arrows; each box has a name and a function of about four words. Phases get a tinted background with a label ("once", "per request"). Hairlines separate; nothing is framed, shadowed or gradient-filled.
- Comparison tables with a pale-yellow header row, right-aligned numbers, no vertical rules.
- Agenda as a table with right-aligned minutes and a total; a timeline as circles on a line with the decisive point filled in red.
- Numbers as bars or sliders, not sentences: error bars for a comparison, a span with its middle and the actual value for an estimate.

## Deck structure

- Divider slides open every block: full-bleed in the deck's hue, block number, title, one line of subtitle.
- Title slide with speaker names, affiliation and date; the last slide with speaker cards (photo, role, mail, QR code to LinkedIn); an appendix after its own divider, "Background for questions, not part of the main path".
- A figure on a slide is drawn in the HPI palette with the single red accent; `figures-bw` (grey-first, black emphasis) is for notebooks, handouts and papers.
