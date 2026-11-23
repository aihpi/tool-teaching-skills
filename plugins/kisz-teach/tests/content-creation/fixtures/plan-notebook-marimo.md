# How chunk size decides what a search finds

## 1. Header

- Level: single
- Format(s): notebook
- Language: en-US
- Slot: 15 minutes, test fixture
- Setting: on site, 20 people, own laptops; participants open the notebook in the browser and do not read code
- Notebook flavour: marimo
- Template: none
- Quiz: none
- Inspiration: none
- Status log:
  - 2026-10-09 fixture written by hand for the marimo creator tests
  - 2026-10-09 confirmed by the test author ("draft now")

## 2. Learner

Clerk in a municipal records office who answers citizen questions from a folder of bylaws. Has seen a chatbot answer from documents in the morning session and wants to know why it sometimes misses the right paragraph. No programming background; comfortable with sliders and buttons.

- Segment: Verwaltung, Sachbearbeitung
- Profile: Anwender:in
- Technische Tiefe: nicht-technisch
- "I aim to ...": understand why the search missed a paragraph
- "I need ...": to change one setting and see the effect

## 3. Results

| Level | Result | Statement |
|---|---|---|
| Cognitive | Key Message | How a document is cut into chunks decides which passage a search can find. |
| Skill-based | Final Destination | She has run the search at two chunk sizes and can say which one found the fee paragraph. |
| Affective | Transfer Value | She names one long bylaw in her folder that probably needs smaller chunks. |

## 4. Learning goals

| # | Kompetenz (Niveau) | Profile | Participants can ... | Observable as |
|---|---|---|---|---|
| G1 | Anwenden (2) | all | run the search at two chunk sizes | clicks the button twice with different slider values |
| G2 | Verstehen & Einordnen (2) | all | explain why a smaller chunk found the fee paragraph | says it at the checkpoint of cell 5 |

## 5. Structure

### Notebook

| # | Cell | Purpose | Final text or code sketch | Expected output | Checkpoint |
|---|---|---|---|---|---|
| 1 | md | Purpose line | Change the chunk size, run the search, and see which passage it finds. | none | none |
| 2 | md | Context | A search does not read a whole bylaw at once. The bylaw is first cut into pieces of a fixed number of characters, called chunks, and the search compares your question with each chunk separately. If the chunk is too long, the paragraph you need is mixed with unrelated text and its match gets weaker. If it is too short, the paragraph is split and no single piece contains the whole answer. In this notebook you choose the chunk size yourself. | none | none |
| 3 | code | The bylaw | `BYLAW` is this text as one string: "Section 1. Market days are Tuesday and Friday. Section 2. Stalls must be set up by 7 am and cleared by 2 pm. Section 3. The fee for a market stall is 12 euros per day, payable to the market office. Section 4. Waste must be taken away by the stall holder." `QUERY = "How much is the fee for a market stall?"` | none | none |
| 4 | code | Chunk size control | A slider from 40 to 200 characters in steps of 20, default 140, labelled "Chunk size (characters)". | the slider | none |
| 5 | code | Run the search on a button and show the top passage | A button labelled "Run search". On click: cut `BYLAW` into chunks of the slider's size; score each chunk by the number of words it shares with `QUERY` (lowercase, punctuation stripped); this stands in for a search service, so wait 1.5 seconds with `time.sleep(1.5)` to mimic the network. One search per chunk size: after a successful search the button reads "Done" and cannot be clicked again until the slider moves to another size. Below the button show "Top passage (chunk N of M): <text>". | at the default 140 the top passage does not contain "12 euros"; at 60 it does | Which chunk size found the fee, and why? |
| 6 | code | Compare view, only after a search | Once a search has run, show a radio with the options "Top chunk only" and "All chunks", default "Top chunk only", and below it either the top chunk or all chunks with their scores. Before any search, show the text "Run a search first." instead. | "Run a search first." before the click | none |
| 7 | md | Optional detail for those who want it | Why not always use tiny chunks? Smaller chunks make each piece more precise, but a question often needs two sentences that sit next to each other, and a tiny chunk cuts them apart. Search systems also store one entry per chunk, so halving the chunk size doubles the number of entries to compare and store. In practice teams try a few sizes on questions they know the answer to and keep the size that finds the right passage most often, often with a small overlap so that a sentence cut at a border appears in both chunks. | none | none |
| 8 | code | Figure | Bar chart: number of chunks for each chunk size from 40 to 200 in steps of 20 for `BYLAW`. x axis "Chunk size (characters)", y axis "Number of chunks". | a bar chart with 9 bars | Which size gives the most chunks, and what does that cost? |

FAQ cells: none

## 6. Bridges

| From | To | The one new thought |
|---|---|---|
| cell 4 | cell 5 | Pick a size, then let the search try it. |
| cell 5 | cell 7 | If small found it, why not always small? |

## 7. Parking lot

| Item | Destination | Reason |
|---|---|---|
| Overlap between chunks | drop | Mentioned in cell 7 only |

## 8. Expectations and pre-communication

- Told beforehand: 15 minutes, no installation, browser only.
- Interaction: two searches per participant, checkpoint after cell 5.
