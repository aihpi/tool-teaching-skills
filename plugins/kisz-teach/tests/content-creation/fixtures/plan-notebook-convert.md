# Chunk counts, converted from the old Jupyter notebook

## 1. Header

- Level: single
- Format(s): notebook
- Language: en-US
- Slot: 5 minutes, test fixture
- Setting: on site, participants open the notebook in the browser and do not read code
- Notebook flavour: marimo
- Template: none
- Quiz: none
- Inspiration: `legacy_chunking.ipynb` in this folder, the Jupyter notebook used in the previous run of the workshop
- Status log:
  - 2026-10-09 fixture written by hand for the marimo creator tests (conversion)
  - 2026-10-09 confirmed by the test author ("draft now")

## 2. Learner

Participant of a RAG workshop who has no programming background.

- Segment: Verwaltung, Sachbearbeitung
- Profile: Anwender:in
- Technische Tiefe: nicht-technisch
- "I aim to ...": see how chunk size changes the number of chunks
- "I need ...": one chart

## 3. Results

| Level | Result | Statement |
|---|---|---|
| Cognitive | Key Message | Halving the chunk size roughly doubles the number of chunks. |
| Skill-based | Final Destination | She reads the chart and names the count at size 40. |
| Affective | Transfer Value | none |

## 4. Learning goals

| # | Kompetenz (Niveau) | Profile | Participants can ... | Observable as |
|---|---|---|---|---|
| G1 | Verstehen & Einordnen (1) | all | read the chunk count for a size from the chart | names the count at size 40 |

## 5. Structure

### Notebook

The notebook component is `legacy_chunking.ipynb`, converted to a marimo notebook `chunk_counts.py` with the same cells in the same order. Content stays as it is.

| # | Cell | Purpose | Final text or code sketch | Expected output | Checkpoint |
|---|---|---|---|---|---|
| 1 | md | Title and question | as in the Jupyter notebook | none | none |
| 2 | code | Imports | as in the Jupyter notebook | none | none |
| 3 | code | Text and chunk function | as in the Jupyter notebook | none | none |
| 4 | code | Counts per size | as in the Jupyter notebook | `{20: 6, 40: 3, 60: 2, 80: 2, 100: 2}` | none |
| 5 | code | Chart | as in the Jupyter notebook | a bar chart with 5 bars | What is the count at size 40? |

FAQ cells: none

## 6. Bridges

none

## 7. Parking lot

none

## 8. Expectations and pre-communication

- Told beforehand: browser only.
