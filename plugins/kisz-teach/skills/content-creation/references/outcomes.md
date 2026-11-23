# Outcomes and learning goals

Kraiger's framework names three outcome domains, and transfer to the job happens when all three are reached (Kraiger and Ford 2023, The Science of Workplace Instruction). The AISC team writes them learner-facing, so the same three rows appear in every `plan.md` under section 3.

| Level | Result in plan.md | Learner's words | Question it answers |
|---|---|---|---|
| Cognitive | Key Message | the "aha" | What do they now understand? |
| Skill-based | Final Destination | "I aim to ..." | What can they now do, and what did they produce? |
| Affective | Transfer Value | "I need ..." | What do they now want, trust or doubt, so that they act next week? |

A workshop with only cognitive outcomes is a lecture. A talk with only cognitive outcomes is a report. The affective level is rarely a goal the learner states, which is why it is the one most often skipped and the one that decides whether the material is used.

## The observability test

Every outcome and every learning goal must answer: what would I see a participant do, if they had reached it, that I would not see otherwise? A sentence that fails this is a topic label.

| Fails | Passes |
|---|---|
| Understand embeddings | Explain why two paraphrases land close together and an antonym pair does not |
| Learn about chunking | Choose a chunk size for a new corpus and justify it from the length distribution |
| Appreciate evaluation | Notice unprompted that a metric improved for the wrong reason |
| Know our strategy | Describe which customer segment we are not serving and why |

## Learning goal grammar (Rahmenlehrplan)

Every goal in section 4 follows the AISC Rahmenlehrplan für AI-Workshops, which crosses three axes: content, Kompetenzbereich and Niveaustufe. A goal is one cell of that cube. The grammar is:

```
Kompetenz (Niveau): [object] [condition or criterion] [verb in the infinitive] (z.B. [concrete examples])
```

preceded by the stem "Die Teilnehmenden können ..." or "Participants can ...". Conditions carry the level: "unter Anleitung", "anhand von ...", "für einen gegebenen Anwendungsfall", "an einem eigenen Beispiel", "begründet", "eigenständig".

### Five Kompetenzbereiche

| Kompetenz | Means |
|---|---|
| Verstehen & Einordnen | name, explain, locate a concept in its landscape |
| Anwenden | use, configure, adapt an existing system |
| Analysieren & Bewerten | diagnose, compare, judge with reasons |
| Kommunizieren | explain to a named audience, from a layperson to decision-makers |
| Gestalten & Verantworten | design, decide and own a solution and its risks |

### Four Niveaustufen with their verbs

| Niveau | Can-do | Typical verbs |
|---|---|---|
| 1 Grundlagen | knows the core terms, understands the concept in outline | erklären, benennen, erkennen, wiedergeben / explain, name, recognise |
| 2 Anwendung | uses, configures and lightly adapts an existing system | einordnen, unterscheiden, anwenden, konfigurieren, einschätzen / apply, configure, distinguish |
| 3 Vertiefung | understands relationships in detail, diagnoses problems, decides with reasons | in Beziehung setzen, kombinieren, systematisch analysieren, begründet bewerten / relate, analyse, justify |
| 4 Produktionsreife | designs, optimises and owns production-ready systems | entwerfen, verantworten, umfassend beurteilen, vertreten / design, own, defend |

### Examples

- Verstehen & Einordnen (1): ein KI-bezogenes Konzept in eigenen Worten erklären und einem Alltagsbeispiel zuordnen.
- Kommunizieren (2): das Konzept "Sprachmodell" einer fachfremden Person mit einer eigenen Analogie erklären.
- Analysieren & Bewerten (2): den Einfluss der Chunk-Größe auf die Retrieval-Qualität an einem Beispiel einschätzen.
- Kommunizieren (3): den gewählten Autonomiegrad eines Agenten gegenüber Stakeholdern begründen.
- Gestalten & Verantworten (4): ein Qualitäts- oder Risikokonzept überzeugend vor Entscheidungsträger:innen vertreten.
- Anwenden (2), English: serve a 7B model locally with vLLM for a given prompt set and obtain a completion.

One content item usually fills several cells; that is the rule, not the exception. A talk mostly fills Verstehen & Einordnen (1 to 2) and Kommunizieren; a hands-on workshop adds Anwenden (2) and Analysieren & Bewerten (2 to 3). Aim one level above recall in every section and keep level 1 goals only where later sections depend on the vocabulary.

Prerequisites are recommendations for self-assessment, never entry criteria. Competences are independent of the content they were practised on, so the same goal can be served by different exercises for beginners and advanced participants.

## Skill-based outcomes name the artefact

For workshops and notebooks: a hands-on artefact on the participant's own machine, with tool and output named ("serve a 7B model locally with vLLM and get a completion out of it", not "gain experience with local inference"). For talks: a decision made or a next step taken, with scope ("deprioritise keyword search on structured tables before the next sprint"). For reference material: a lookup completed without help.

## Affective outcomes are traceable to a moment

| Affective outcome | The moment that produces it |
|---|---|
| "This is not magic, I can inspect it" | Opening the retrieved chunks and seeing plain text |
| "My defaults were costing me" | Their own score before teaching against their score after |
| "This will break in my data" | A live failure on a document that looks like theirs |
| "We have been solving the wrong problem" | A single number that reframes the whole conversation |

If no moment in section 5 produces the feeling, add the moment or delete the outcome. For talks the moment must arrive before the last slide; the last slide is too late to change intent.
