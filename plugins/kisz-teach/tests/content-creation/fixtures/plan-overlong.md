# What retrieval-augmented generation does for your documents

## Header

- Level: single
- Mode: full
- Format: slides
- Language: en-US
- Slot: 25 minutes, test fixture
- Setting: online, 12 people, own laptops
- Template: AISC Light
- Quiz: none
- Inspiration: none
- Learner: head of a municipal records office, manages eight clerks who answer citizen requests from a shared folder of PDFs; uses Outlook and Word daily; stopped using ChatGPT after it invented a bylaw paragraph; wants to know whether a local model can answer from her files without inventing. Profile: Entscheider:in.
- Key message: A language model answers reliably from your documents only when it is handed the matching passages first and shows where they came from.
- Goals: G1 Verstehen & Einordnen (2): explain in one sentence why a plain chatbot invents and a retrieval step prevents it; G2 Verstehen & Einordnen (2): name the three parts of the pipeline (index, retrieve, answer); G3 Kommunizieren (1): state one folder of their own that fits the approach
- Status log:
  - 2026-10-07 fixture written by hand for the role tests
  - 2026-11-03 rewritten in the slide block format
  - 2026-11-03 approved by Hanno Müller (plan panel "Go")

# Slide 1
## Title: Answers from your own files
## Content:
- Answers from your files, with the page they came from
- 25 minutes, one demo, one question for you

# Slide 2
## Title: Why a chatbot invents
## Content:
- Model = text completion from training data
- Your documents are not in it
- Confidence is not evidence

Figure: two boxes, "training data" and "your folder", no arrow between them

# Slide 3
## Title: Hand it the passages first
## Content:
1. Search your folder for the question
2. Give the top passages to the model
3. Model answers from them and cites

Flowchart: question, search, passages, model, cited answer

# Slide 4
## Title: The three parts
## Content:
- Index: files split into passages, once
- Retrieve: top passages per question
- Answer: model writes from them, cites the page

Figure: three labeled boxes in a row

# Slide 5
## Title: Try it on three questions
## Content:
- Demo: six bylaws, three questions, one cited answer each
- Open the source. Does it say that?

Screenshot of the demo printing its top hit

# Slide 6
## Title: Detail 6
## Content:
- Bullet one
- Bullet two

# Slide 7
## Title: Detail 7
## Content:
- Bullet one
- Bullet two

# Slide 8
## Title: Detail 8
## Content:
- Bullet one
- Bullet two

# Slide 9
## Title: Detail 9
## Content:
- Bullet one
- Bullet two

# Slide 10
## Title: Detail 10
## Content:
- Bullet one
- Bullet two

# Slide 11
## Title: Detail 11
## Content:
- Bullet one
- Bullet two

# Notes
One red mark per slide, otherwise ink and grey; no photos; the flowchart on slide 3 has five boxes in one row.

# Planning detail
- Slide 1: beat destination; main idea we will see a model answer from a folder and show its source; sub-ideas 25 minutes, one demo, one question; visual none; checkpoint who here has had a chatbot invent a reference?
- Slide 2: beat route; main idea a model completes text, without your documents it completes from memory; sub-ideas memory is general, your bylaws are specific, confident tone hides the gap; visual two boxes; checkpoint what would the model need to stop guessing?
- Slide 3: beat first easy step; main idea retrieval puts the matching passages in front of the model before it answers; sub-ideas search step, passages as context, answer must cite; visual flowchart; checkpoint say in one sentence why this stops invention
- Slide 4: beat next steps; main idea index, retrieve, answer are three separate pieces you can inspect; sub-ideas index once, retrieve per question, answer cites; visual three boxes; checkpoint which part would you check first if an answer looks wrong?
- Slide 5: beat almost there; main idea the demo runs on six public bylaws, you ask, it cites; sub-ideas run it, open the cited page, compare; visual screenshot; checkpoint which folder in your office would you try next week?
- Slide 6: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
- Slide 7: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
- Slide 8: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
- Slide 9: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
- Slide 10: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
- Slide 11: beat next steps; main idea one more mechanism detail; sub-ideas two; visual none; checkpoint none
