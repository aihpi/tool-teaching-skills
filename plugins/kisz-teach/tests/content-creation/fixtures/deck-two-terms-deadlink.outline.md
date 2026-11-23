# deck-two-terms-deadlink.pptx

slides: 5  visible: 5
hidden: []
figure-heavy: []
existing PINGO slides: []
duplicate titles: {}

## Slide 1: Answers from your own files
layout: Titelfolie
- Answers from your files, with the page they came from. 25 minutes, one demo, one question for you.
notes: Welcome. Today one thing: can a language model answer from your documents without inventing. You will see it do so and you will read the source yourself. | Who here has had a chatbot invent a reference?

## Slide 2: Why a chatbot invents
layout: Inhalt
- Model = text completion from training data.
- Your documents are not in it.
- Confidence is not evidence.
- figure: two boxes, "training data" and "your folder", no arrow between them
notes: The paragraph of a bylaw that was invented: that is the model completing a plausible paragraph. It had never seen the real one. | What would the model need to stop guessing?

## Slide 3: Hand it the passages first
layout: Inhalt
- 1. Search your folder for the question.
- 2. Give the top passages to the model.
- 3. Model answers from them and cites.
- The retriever uses dense embeddings.
- Results are re-ranked by a cross-encoder.
- flowchart: question, search, passages, model, cited answer
notes: This is the whole trick. The model does not learn your documents; it reads the relevant pages at question time, like a clerk opening the right binder. | Say in one sentence why this stops invention.

## Slide 4: The three parts
layout: Inhalt
- Index: files split into passages, once.
- Retrieve: top passages per question.
- Answer: model writes from them, cites page.
- Read the full pipeline description <https://aisc.hpi.de/this-page-does-not-exist-fixture>
- figure: three labelled boxes in a row
notes: Each part can fail separately, and each can be checked separately. That is why this is auditable where a chatbot is not. | Which part would you check first if an answer looks wrong?

## Slide 5: Try it on three questions
layout: Inhalt
- Demo: six bylaws, three questions, one cited answer each.
- Open the source.
- Does it say that?
diagram labels: screenshot
notes: Hand over to the notebook. Ask them to pick a question they know the answer to, so they can judge the citation. | Which folder in your office would you try next week?
