---
name: write-narration
description: "Write or revise the spoken narration of lecture slides, the :NARRATION: drawers in org-mode Beamer sources that the narration toolchain turns into a narrated screencast in a speaker's cloned voice. Use when asked to narrate a chapter or a slide, to update narration after slides changed, to bring existing narration closer to a speaker's voice profile, or when a user says \"Vorlesung vertonen\", \"Narration schreiben\", \"Sprechertext für die Folien\", \"Screencast-Text\"."
---

# Writing narration

Narration is prose that is spoken aloud over a slide by a synthetic voice imitating a specific person. It is not a summary of the slide and not a transcript of one.

The toolchain that renders it is the `narration` repository, included by the course through `$NARRATION_HOME` in the course's `slides/Makefile` (see the plugin README). This skill is about the words. The voice profile comes from the `build-voice-profile` skill. Load `kisz-writing` for its hard rules on punctuation and markup; where the voice profile and `kisz-writing` disagree on register or sentence shape, the profile wins, because the text imitates a person.

## Orient first

1. Find the voice profile. The course Makefile sets `NARRATION_PROFILE` (prose, how this person talks) and `NARRATION_PROFILE_JSON` (the measured numbers). Read the prose one before writing a sentence. It is the brief; everything below is only mechanics.
2. Find what needs work. `make -C <chapter> narration-status` lists slides that are new or whose source changed after their narration was approved. Narrate those, not the chapter.
3. Read the actual slide source in the `.org` file, not a rendered PDF and not a summary. You need the build steps and the exact bullets.

## The format

Drawers sit directly under the slide they narrate:

```org
**** A frame headline
Some slide content
\pause
more content
:NARRATION:
[1] What is said while the first half is on screen.

[2:slow] What is said once the rest appears.
:END:
```

- One beat per build step. A slide with k `\pause` commands has k+1 overlays and needs beats `[1]` to `[k+1]`. Build steps are not only made by `\pause`; an `\only<4->` frame spans four pages with none. `narration-lint` checks the count and does not let this pass silently.
- Tiers set the speaking rate: `[2:slow]` for a derivation, `[3:fast]` for administrivia. Plain `[2]` is normal.
- A blank line inside a beat is a deliberate pause. Use it where the listener needs a moment, not for visual tidiness.
- Never narrate the first subsection of a section. Beamer emits no frame for it, so the narration would shift every later beat onto the wrong slide. Lint catches this.
- A content file can feed two decks. When another `X_content.org` in the chapter only `#+include`s this one (a lecture chapter and a workshop cut, say), headlines tagged for one deck (`:capstone:`, `:workshop:`) appear only there, but every untagged slide is in both. Its narration must make sense in both: no "in this chapter", "last week" or "in the workshop" there. The deck-specific framing belongs in the tagged slides.

## The rules that come from the medium

- Never speak the slide aloud. Bullets are written register. Read back verbatim they are flat, and the listener is already reading them. Say what the slide is for, what to notice, why it is true: the things not on the slide.
- Deixis does not survive. "This", "here", "that one" point at a board the listener cannot see. Every one becomes a named object: not "this term", but "the second term, the one with the minus sign".
- There is no emphasis. `*worse*` is read out as "asterisk worse", and the synthesizer has no contrastive stress to offer. Emphasis has to come from word order. Never put org or Markdown markup in a drawer.
- No LaTeX. Write mathematics as speech: not `$\lambda/\mu$` but "lambda over mu". Lint rejects backslashes, braces and dollar signs.
- Pronunciation. The lexicon (`templates/pronunciation.tsv`) only reaches Kokoro. For a cloned voice, a name it mispronounces must be respelled in the drawer, and the respelling needs testing: `Pwasson` fixed "Poisson" while `Pwah-sson` gave "twice on".

## The level of detail

Go into a reasonable level of detail. Do not only narrate the slide content. Provide the steps that the slide levels out; in a mathematical derivation, do not only narrate the individual steps but explain why each step is taken. Side aspects are fine when they help students put the slide into a bigger perspective. Where appropriate, create backward and forward references within a chapter and beyond it, even when the slide does not spell them out. The focus of a slide's narration is more often the "why" than the "how" or the "what" stated on the slide.

## Register

Narration imitates the speaker recording alone, not lecturing to a room. For one measured speaker those differ more than two speakers do: "right?" fell from 14.4 per 1000 words live to 3.16 recording alone, and German checking tags went to zero. If the profile reports both registers, write to the recorded column.

## Then check, and stop

```bash
make -C <chapter> narration-lint
make -C <chapter> narration-check
```

`narration-lint` checks structure, markup, LaTeX and beat counts. `narration-check` compares the draft against the speaker's measured numbers and is advisory: every check is a rate against that speaker's rate, so a draft that trips one may still be right. Read the finding, do not obey it. Expect `reads-the-slide` to fire on notation lines, where narrating the definition is the point.

Do not run `narration-approve`. That records "a human has read this and it matches the slides". It is the one gate in the pipeline, and an agent approving its own writing removes it. Hand the work back and say which slides changed.

## What not to do

- Do not invent technical content that is not on the slide or in the surrounding material. If a slide needs a claim you cannot support, say so rather than narrating it.
- Do not edit anything in the `.org` outside `:NARRATION:` drawers unless asked.
- Do not narrate every slide when asked to fix three. `narration-status` says which.
- Do not treat the measured profile as a target to hit. It describes a person; a draft that matches every number and says nothing is worse than one that misses a few.
