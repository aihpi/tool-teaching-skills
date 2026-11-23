# deck-overlong.pptx

slides: 11  visible: 11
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
- flowchart: question, search, passages, model, cited answer
notes: This is the whole trick. The model does not learn your documents; it reads the relevant pages at question time, like a clerk opening the right binder. | Say in one sentence why this stops invention.

## Slide 4: The three parts
layout: Inhalt
- Index: files split into passages, once.
- Retrieve: top passages per question.
- Answer: model writes from them, cites page.
- figure: three labelled boxes in a row
notes: Each part can fail separately, and each can be checked separately. That is why this is auditable where a chatbot is not. | Which part would you check first if an answer looks wrong?

## Slide 5: Try it on three questions
layout: Inhalt
- Demo: six bylaws, three questions, one cited answer each.
- Open the source.
- Does it say that?
diagram labels: screenshot
notes: Hand over to the notebook. Ask them to pick a question they know the answer to, so they can judge the citation. | Which folder in your office would you try next week?

## Slide 6: Detail 6
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.

## Slide 7: Detail 7
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.

## Slide 8: Detail 8
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.

## Slide 9: Detail 9
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.

## Slide 10: Detail 10
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.

## Slide 11: Detail 11
layout: Inhalt
- Bullet one.
- Bullet two.
notes: Two minutes of explanation that the learner did not ask for.
