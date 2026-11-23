---
name: kisz-writing
description: "The writing rules of the KI-Servicezentrum for any text that other people will read: emails, Slack messages, workshop announcements, newsletter items, abstracts, reports, papers, project proposals, READMEs, documentation pages, notebook prose, speaker notes, handouts, LinkedIn posts. Load before drafting, rewriting or reviewing such a text in English or German, even when the user only says \"write\", \"draft\", \"formulate\", \"schreib\", \"formuliere\", \"Text für\", \"Mail an\" or \"Nachricht an\"."
---

# Writing at the KI-Servicezentrum

These rules apply to every text written for someone other than the person at the keyboard. They are the team's agreed style, taken from the `AGENTS.md` of the internal documentation and the conventions in use in our repositories. A document header or an explicit instruction from the user overrides a rule for that document. Other skills (content-creation, workshop-description, linkedin-posts, figures-bw) delegate their prose rules here.

## Language

English texts use American spelling (color, organize, center). German texts address colleagues and most partners with Du; write "Du", "Dich", "Dein" capitalized and "dir" lower-case. Administration, officials and unknown external contacts get Sie. When the register is not clear, ask once before drafting. Denglish terms that the team uses (Call, Meeting, Slot, Feedback, Workshop) are fine in German.

## Hard rules

- No em dashes or en dashes. Use a period, comma, semicolon, colon or parentheses.
- No hyphens as separators between a label and its description, and no colons after bold labels or list item headers. Write sentences instead.
- No bullet points that start with a bold word and a colon. Write flowing sentences or plain list items.
- Sentence case in headings: capitalize the first word and proper nouns only.
- No emojis in headings or body text. An emoji in a friendly external mail is the one exception.
- Straight quotes only, no curly quotes.
- No hard line wrapping in Markdown and other text files. One paragraph per line; the editor soft-wraps.

## Sentences and paragraphs

Write full sentences with a subject and a verb, in active voice, saying who does what. Prefer "is" and "has" over "serves as", "stands as", "features" or "boasts". Mix short and long sentences. Do not force ideas into groups of three; a sentence of the form "X. Y. Z." with three parallel clauses reads as rhetoric, not information. Pick one term for one thing and keep it; do not cycle through synonyms. Keep paragraphs to two to four sentences. End a section on the last concrete fact without a wrap-up paragraph.

Prefer plain prose over bullet-heavy or heading-heavy structure unless the content is a list. Numbers go into a table when there are more than two or three of them.

## Words and phrases to avoid

- Overused AI vocabulary: delve, crucial, pivotal, vibrant, tapestry, landscape (abstract), foster, underscore, showcase, interplay, intricate, enhance, leverage, garner, testament, enduring.
- Filler: in order to, due to the fact that, at this point in time, it is important to note that, has the ability to.
- Promotional language: groundbreaking, stunning, nestled, in the heart of, breathtaking, renowned.
- Vague attribution: experts say, industry reports suggest, observers note.
- Signposting: let's dive in, let's explore, here's what you need to know, without further ado.
- Sycophantic openers: great question, absolutely, certainly.
- Manufactured authority: the real question is, at its core, what really matters, fundamentally.
- Generic positive conclusions: the future looks bright, exciting times lie ahead.
- Stacked hedging: could potentially possibly.
- "-ing" phrases added to make a sentence sound deeper. Say what happened, not what it symbolizes.

## Tone

Neutral and practical. State what the thing does and how to use it. No personality injection, no opinions, no dramatic flair, no emphasis on significance or legacy. Explain a technical term on first use when the reader may not know it. Every message states its purpose in the first line: the ask, the decision or the result. If a draft looks stripped enough, strip further.

## Genres

### Email

The subject line states the ask or the result. The first sentence is the ask or the thanks, context follows in at most five sentences, and the concrete request or question closes the mail with a proposed slot or date. If more than one action is requested, list them. No pleasantries beyond greeting and sign-off. German greeting lines end with a comma, then a blank line, then the text continues in lower case. Du register: "Hallo [Name]," and "Viele Grüße"; Sie register: "Liebe Frau [Name]," or "Lieber Herr [Name]," and "Freundliche Grüße"; "Sehr geehrte" only in a formal first contact. English mails are informal: "Hi [Name]," and "Best,". Deadlines as a date, "umgehend" only when it is urgent.

### Slack and Teams

One message, no preamble, no greeting line. The first words carry the point. Details go into a thread. Number questions if there is more than one and make each answerable in a word.

### Workshop announcement and event description

Lead with what participants can do afterwards, then who it is for and what to bring. Verb-led learning outcomes. Bilingual texts keep both versions parallel in structure. The `workshop-description` skill runs the interview and the output structure; the sentences follow this skill.

### Abstract and report

Result in the first sentence, then method, then limits. Numbers in a table, not in prose. Name the partner's problem before the solution. A final report of a pilot project states whether the agreed success criteria were met, in the first paragraph.

### Paper

IMRaD structure. Claims with a number and a reference. Methods reproducible from the text. Figures follow `figures-bw`; each caption names what the eye should find.

### Project proposal

Problem, what will be built, success criteria, data and legal situation, effort and timeline, what is published as open source. Each in its own short section. No promises the team cannot keep in three to six months.

### README

First paragraph: what the repository is and who it is for. Then how to install and run, then how it is structured, then how to contribute. Commands on one line each, no backslash continuations. State the cluster and SLURM dependency when `.sbatch` scripts are present. Plain Markdown; a README cannot load fonts or CSS, so the HPI corporate design reduces to one logo image at the top and sentence case.

### Documentation page

A living document that describes the current state, not a change log. An FAQ section when a question comes up twice, each entry a full question followed by a full answer. Screenshots and diagrams wherever they clarify a workflow.

### Notebook prose

One purpose line at the top. One heading per step. No narrative between cells; a short comment where a choice is not obvious. Markdown cells use the same rules as any other prose; code cells are not prose.

### Slides, speaker notes and handouts

On-slide text is bullet-point language: fragments, verbs first, no filler. Speaker notes and handouts are prose and follow every rule above. One idea per slide; what is not needed to tell the story goes into the appendix.

### LinkedIn post

A hook sentence that stands alone before the "see more" cut, then two or three short paragraphs, then one explicit ask or link. The `linkedin-posts` skill holds the interview and format; the sentences follow this skill.

### Commit message

Imperative mood, present tense, at most 72 characters in the subject, no period at the end. An optional body explains why, not what.

## Checklist before handing over

- Purpose in the first line.
- No em or en dashes, no bold-label colons, no curly quotes, no emojis.
- Headings in sentence case.
- No word from the avoid list, no triads, no synonym cycling.
- Register (Du or Sie) and spelling (American English) match the reader.
- Numbers in a table when there are more than three.
- Every ask is explicit and has a date or slot.
