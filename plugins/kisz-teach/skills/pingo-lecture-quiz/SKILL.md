---
name: "pingo-lecture-quiz"
description: "Create PINGO live-quiz questions for a lecture chapter: write the questions, export them as a PINGO import CSV, and put them into the slides at the point where each should be asked — as \"PINGO!\" alertblocks in org-mode Beamer files, or as inserted \"PINGO!\" slides in PowerPoint (.pptx) decks. Use this whenever the user wants in-class quiz / clicker / audience response / PINGO questions for slides or a lecture chapter, wants a quizzes CSV in \"pingo format\", or wants PINGO pointers, blocks or slides added to a deck — even if they just say \"quizzes for chapter 7\" or \"same PINGO thing for this deck\".\n"
---

# PINGO questions for lecture slides

PINGO (pingo.coactum.de) is a web-based audience response system. The lecturer
imports questions from a CSV, and during the lecture students answer on their
phones. This skill produces two things per chapter, kept in sync:

1. `quizzes_chXX.csv` — the PINGO import file
2. the questions placed in the slides, right after the slide whose content
   each question checks:
   - **org-mode Beamer**: a `PINGO!` alertblock at the end of that frame
   - **PowerPoint**: a new `PINGO!` slide inserted after that slide

After importing the CSV, the lecturer usually links each in-slide question to
its PINGO question (in org: `[[pingo://pingo.coactum.de/<session>/<id>][question text]]`;
in PowerPoint: a hyperlink on the question text). That's why the in-slide text
must be the exact question text from the CSV: it is how the lecturer matches
slides to imported questions. Both insertion scripts recognise questions that
are already present and skip them, so re-running is safe.

## Workflow

### 1. Read the chapter

Read the whole deck; it is the source of truth, not your memory of the topic. Question text and distractors follow the `kisz-writing` skill.

**org-mode Beamer (`.org`)**: read the file directly. `*` and `**` are
sections, `***` headings are frames (slides), `****` headings are blocks
within a frame. Ignore subtrees whose heading starts with `COMMENT` or carries
`:noexport:`; they never appear in the slides.

**PowerPoint (`.pptx`)**: extract an outline and render the slides:

```bash
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/pptx_extract.py deck.pptx -o outline.md --render slides_png/
```

Read `outline.md`. It lists each slide with its original number, title,
bullets (indented by level), tables, speaker notes and diagram labels, and
flags slides as `[hidden]`, `[figure-heavy]` or `[PINGO]`. Then look at the
figure-heavy slides: `slides_png/figures-NN.png` shows them four to an image,
labelled with their slide numbers; open a single `slide-NNN.png` when you need
more detail (hidden slides have no PNG). In older
decks much of the content (timing diagrams, protocol figures, tables as
images) is only visible there, and a question built from the outline alone
can miss or contradict what the slide actually shows. Skip hidden slides as
content and as anchors. Section-divider/agenda slides (e.g. repeated
"Overview" slides) are poor anchors.

In both cases: if a `quizzes_chXX.csv` or PINGO blocks/slides already exist,
look at them first and add to or replace them only as the user asks.

### 2. Pick the moments and write the questions

Default: **10 questions per chapter** unless the user says otherwise.

Choose moments spread over the whole lecture, ideally right after a concept is
introduced, at a point where a lecturer would pause anyway. Good PINGO
questions for a live lecture:

- test understanding, not recall of a slide's wording: apply a definition to
  a scenario, compute a small number, predict what a protocol does, spot the
  flaw in a naive design
- can be read and answered in about a minute; keep questions under ~40 words
  and answers short (they're read on a phone)
- have distractors drawn from real misconceptions (the off-by-one in a
  formula, the property of the neighbouring concept, the plausible naive
  design), not obviously silly options
- don't give the answer away: avoid the correct option always being the
  longest, the most qualified, or the only one using slide vocabulary
- check that exactly one option is defensibly correct for `single`; if
  reasonable students could argue for two, rewrite or switch to `multi`
- a "predict-then-reveal" question placed *before* the slide that resolves it
  is fine and often great; choose the anchor accordingly
- an occasional open `text` question ("name one scenario where…") works well
  to start discussion

Mostly use `single`; use `multi` when "select all that apply" is natural, and
`text` sparingly. Verify any arithmetic in a question by computing it, using
the numbers from the slides (tables and figures included).

### 3. Write a spec file

One JSON spec drives the CSV script and the insertion script. Write it to the
session's scratch/outputs folder, not next to the slides:

```json
{
  "tag": "vs-ch04",
  "questions": [
    {
      "type": "single",
      "slide": "Example: Disks in a data center",
      "question": "A data center has 10,000 disks, each with MTTF = 500,000 h ...?",
      "answers": ["50 hours", "500 hours", "5,000 hours", "500,000 hours"],
      "correct": 1
    },
    {
      "type": "multi",
      "slide": "Protocol buffers",
      "question": "What does Protocol Buffers give you that msgpack does not? Select all that apply.",
      "answers": ["Compile-time type checking", "Serialization at all", "Cross-language code generation"],
      "correct": [1, 3]
    },
    {
      "type": "text",
      "slide": "Blocking vs. non-blocking receive",
      "question": "Name one scenario where you would choose non-blocking receive."
    }
  ]
}
```

- `tag`: course prefix + chapter, e.g. `vs-ch04` (ask once if the course
  prefix isn't known; reuse the one from existing CSVs if there are any)
- `slide` — where the question goes; omit it to put a question only in the CSV:
  - **org**: a substring of the `***` frame heading; must match exactly one
    active frame
  - **pptx**: the slide *number* from `outline.md` (titles repeat too often in
    real decks to be usable alone), plus `"slide_title"` with part of that
    slide's title as a cross-check. If the deck was edited since the outline
    was made, the check fails and nothing is written.
  For pptx a question entry looks like:
  `{"type": "single", "slide": 53, "slide_title": "Competing during backoff", "question": "...", "answers": [...], "correct": 1}`
  (`slide` is a JSON integer).
- `answers`: 2–9 options; `correct`: 1-based index (or list for `multi`) in
  the order you wrote them. Write the correct answer wherever is convenient;
  the CSV script shuffles.

### 4. Generate the CSV

```bash
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/pingo_csv.py spec.json <chapter-dir>/quizzes_chXX.csv
```

The script writes the 13-column PINGO format (`type, question, a1..a9,
correct, tags`; `multi` uses `1;3`; `text` rows leave answers and `correct`
empty and put the per-participant answer limit, default 1, in the last
column), validates every row, and reorders answers reproducibly so that the correct
single-choice answers are spread evenly over the positions (students notice
when it's always option 1). It prints the resulting position distribution. No header row by default (`--header` adds one).

### 5. Put the questions into the slides

Always dry-run first, then run for real.

**org-mode:**

```bash
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/insert_pingo_blocks.py spec.json <chapter>.org --dry-run
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/insert_pingo_blocks.py spec.json <chapter>.org
```

Each block lands at the end of its frame, preceded by `\pause` (so the slide
content shows first and the question pops up on the next click):

```org
\pause

**** PINGO!                                                       :B_alertblock:
     :PROPERTIES:
     :BEAMER_env: alertblock
     :END:
<question text>
```

The `\pause` goes *before* the `****` heading, never inside the block. The
script doesn't add a second `\pause` if the frame already ends with one,
never touches COMMENT/noexport subtrees, refuses to write anything if a
`slide` anchor matches zero or several frames, and keeps a `.bak` copy. Use
`--frame-level` if a deck uses a frame level other than 3.

**PowerPoint:**

```bash
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/insert_pingo_slides.py spec.json deck.pptx --dry-run
uv run --with python-pptx "${CLAUDE_PLUGIN_ROOT}"/skills/pingo-lecture-quiz/scripts/insert_pingo_slides.py spec.json deck.pptx -o deck-pingo.pptx
```

Each question becomes a new slide right after its anchor slide, built from
the deck's own most-used title-and-content layout (override with `--layout
NAME`), with title `PINGO!`, the question as body text, and the anchor
slide's footer and slide number. The speaker notes list the options with the
correct one marked, so the lecturer can see the answer without opening PINGO.
`--show-answers` also puts the options on the slide (off by default because
students see them in PINGO). The input deck is never modified. The script
refuses anchors that are hidden, are PINGO slides, or whose title doesn't
match `slide_title`. Already-present questions are skipped *before* anchors
are checked, so re-running an old spec on the output deck is harmless; to add
more questions later, re-extract the outline from the current deck, because
the inserted PINGO slides shift the numbers. A separate slide is used rather than a click-in
animation on the existing slide because adding animations to slides that
already have their own is fragile.

### 6. Check and report

- **org**: grep for `PINGO!`, confirm count and positions, skim one or two
  blocks in context.
- **pptx**: re-run `pptx_extract.py` on the output with `--render`, check that
  the `[PINGO]` slides sit at the intended numbers, and look at one or two of
  the rendered PINGO slides to make sure they match the template.

Then tell the user, briefly: number of questions, where the CSV and the
updated slides are, and which slides got questions. Mention any question you
are unsure about (e.g. a debatable distractor, or a figure you had to
interpret) so the lecturer can check it before class.
