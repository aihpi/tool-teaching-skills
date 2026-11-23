---
name: anki-lecture-deck
description: >
  Generate Anki flashcard decks (.apkg files) from lecture slide material.
  Use this skill whenever someone wants to create Anki cards, flashcard decks,
  or study cards from lecture slides, course notes, or teaching material.
  Triggers on: "generate Anki cards/deck", "make flashcards from my slides",
  "create a study deck", "turn my lecture into Anki", "Anki cards for my
  course", "create .apkg from lecture notes", or any request that combines
  Anki/flashcards with lecture/teaching/slides/course material. Works best
  with org-mode Beamer files and PowerPoint (.pptx) decks, and also handles
  Markdown and LaTeX Beamer slides.
  Produces one .apkg per chapter/file, importable directly into Anki.
  Also triggers on German requests: "Karteikarten aus den Folien",
  "Lernkarten erstellen", "Anki-Deck aus der Vorlesung", "Lernkarten zum
  Kapitel".
---

# Anki Lecture Deck Generator

This skill turns lecture slide files into Anki flashcard decks. The workflow
has three phases: **discover & count** (find files, estimate card counts),
**generate** (spawn parallel agents to write Q&A pairs), and **compile**
(build .apkg files with the bundled script).

The card density that works well empirically: **one card per five slides**.
Each slide represents one focused idea, so five slides cover enough ground for
one meaningful flashcard question. Adjust the ratio if the user requests it.

---

## Phase 1: Discover files and count slides

Find the lecture files. Ask the user if not obvious from context:
- Which directory or files to process
- The file format (org-mode, Markdown, etc.)
- The course/deck name for Anki's hierarchy
- Where to save the .apkg files (default: same folder as each source file)

**Count slides per file** using headings as a proxy:

For **org-mode Beamer** files (`.org`):
```bash
# 3-star and 4-star headings map to Beamer frames / sub-slides
stars3=$(grep -c '^\*\*\* ' "$file")
stars4=$(grep -c '^\*\*\*\* ' "$file")
total=$(( stars3 + stars4 ))
target_cards=$(( total / 5 + 1 ))
```

For **Markdown** files (`.md`):
```bash
h2=$(grep -c '^## ' "$file")
h3=$(grep -c '^### ' "$file")
total=$(( h2 + h3 ))
target_cards=$(( total / 5 + 1 ))
```

For **LaTeX Beamer** files (`.tex`):
```bash
total=$(grep -c '\\begin{frame}' "$file")
target_cards=$(( total / 5 + 1 ))
```

For **PowerPoint** files (`.pptx`), extract an outline and render the slides
with the extractor shared with the pingo-lecture-quiz skill (rendering needs LibreOffice):
```bash
uv run --with python-pptx python "${CLAUDE_PLUGIN_ROOT}/skills/pingo-lecture-quiz/scripts/pptx_extract.py" deck.pptx -o deck_outline.md --render deck_png/
```
The outline's header gives the slide count; use the number of *visible*
slides (hidden slides are excluded) for `target_cards`. The outline lists
each slide's title, bullets, tables, speaker notes and diagram labels, and
flags `[figure-heavy]` slides whose content is mainly in a picture or drawn
diagram. `deck_png/figures-NN.png` shows those slides four per image with
their slide numbers; single slides are in `deck_png/slide-NNN.png`.

A single deck doesn't come with a `ch_XX_*` folder structure. Take the chapter
id and title from the user, the file name (`mobcom_ch_5_WLAN.pptx` → `05`) or
the title slide, and pass `--out-dir` to the build script (below) to choose
where the `.apkg` goes.

Show the user a summary table (file, slide count, target card count) and
confirm before proceeding, or proceed directly if context is clear.

---

## Phase 2: Generate card content (parallel agents)

Spawn **one agent per file** simultaneously (single `Agent` tool call with
multiple tool-use blocks). Each agent must:

1. Read the lecture file
2. Understand the content structure and topic coverage
3. Write exactly `target_cards` question-answer pairs proportionally across
   the file's content
4. Save results as JSON to a temp directory (e.g., the session outputs folder)

### Agent prompt template

```
You are generating Anki flashcard content for a lecture.

Read the file at: <file_path>

Topics covered (from the file structure): <brief summary if known>

Generate exactly <N> question-answer flashcard pairs covering the breadth of
this file. Aim for roughly one card per five slides. Distribute coverage
proportionally; topics with more slides get more cards.

Card quality guidelines:
- Front: one specific, clear question per card
- Back: concise but complete answer; include key terms, formulas, algorithms,
  or short code/pseudocode snippets where they add clarity
- Prefer "explain", "compare", "what is the purpose of", "what happens when",
  "what is the difference between" framings over trivial yes/no questions
- Avoid cards that test pure memorization of a single fact with no reasoning

Save the result as JSON to: <output_path>/anki_ch<chapter_id>.json

Format:
{
  "chapter": "<id>",
  "title": "<chapter title>",
  "cards": [
    {"front": "...", "back": "..."},
    ...
  ]
}

Write exactly <N> cards. Output only the JSON file, no other content.
```

For a PowerPoint deck, give the agent the outline path instead of the
`.pptx`, plus the PNG folder, and add to its prompt: "Slides flagged
[figure-heavy] carry most of their content in a figure; look at
the contact sheets deck_png/figures-NN.png (four slides per image, labelled
with slide numbers) before writing cards about that material, and open a
single slide-NNN.png when a figure needs a closer look. Ignore [hidden] slides." Without this, cards silently skip the diagrams,
which in older decks are often the core content.

Wait for all agents to finish before proceeding to Phase 3.

---

## Phase 3: Compile .apkg files

Run the bundled compilation script; `uv` provides `genanki` for this run only:
```bash
uv run --with genanki python "${CLAUDE_PLUGIN_ROOT}/skills/anki-lecture-deck/scripts/build_anki.py" \
  --input-dir <json_output_directory> \
  --content-dir <root_dir_containing_chapter_folders> \
  --course-name "<CourseName>"
```

The script reads every `anki_*.json` from `--input-dir`, creates one Anki
deck per file under the `CourseName::` sub-deck hierarchy, and saves the
`.apkg` alongside the source file in `--content-dir`. It handles HTML escaping
so that `<`, `>`, and `&` in math/code don't break Anki's renderer.

If `--content-dir` is not given or has no matching `ch_XX_*` folder, `.apkg`
files go to `--out-dir` (default: next to the JSON files). The script prints a summary: file name, card count, output path.

---

## Card quality notes

Card fronts and backs are prose a learner reads; the agents follow the `kisz-writing` skill (plugin kisz-house-style) for it, so put "Follow the writing rules in kisz-writing: no em dashes, American spelling unless the course is German" into the agent prompt.


A good card makes a student think, not just recall. The back of a card should:
- Give the answer plus the key reason it is true
- For algorithms: state the invariant, complexity, or key step, not just the name
- For formulas: show the formula and say what each term means
- For comparisons: name the key differentiating property

If the back runs long (more than ~5 sentences), it probably covers two
concepts; split into two cards.

---

## Deck naming and tags

The Anki deck hierarchy uses `CourseName::ChChapterID: Title` so all decks for
a course appear nested under one parent in Anki. Each card receives a tag
`<course>-ch<id>` (e.g., `ds-ch07`) so students can filter by chapter.

Deck IDs come from course + chapter, and each note's ID from course + chapter
+ question text. Re-importing a regenerated deck therefore updates cards whose
front is unchanged (e.g. a corrected answer) instead of duplicating them;
cards with a reworded front arrive as new notes, and the old version has to
be deleted in Anki by hand.

---

## Presenting results

After compilation, tell the user:
- Total cards generated, broken down by chapter
- Where the .apkg files were saved
- That double-clicking any .apkg imports it into Anki

Offer to adjust the cards-per-slide ratio or regenerate specific chapters if
the user wants denser or sparser coverage.
