---
name: build-voice-profile
description: "Build a prose voice profile of a speaker from recordings of them talking, the document that the write-narration skill writes against: sentence architecture, rhetorical habits, what to avoid. Use when asked to profile a speaker's voice, to create or refresh a voice-profile.md for a course from newer recordings, or when a user says \"Sprecherprofil\", \"Stimmprofil erstellen\", \"wie rede ich\", \"Profil aus Vorlesungsaufnahmen\"."
---

# Building a voice profile

A voice profile is the brief a narration writer works from. It answers "what would this person actually say here, and how", for somebody who has never heard them. The transcription and measurement tools are the `narrationtext` package of the `narration` repository (see the plugin README). Load `kisz-writing` for the profile's own prose; the quoted lines stay as the speaker said them.

It has two halves and they are gathered differently. Count the first, read for the second. A profile that is only numbers is useless to a writer; a profile that is only impressions is unfalsifiable.

## 1. Get transcripts

```bash
python -m narrationtext transcribe RECORDING... --lang en --out transcripts/scripted
```

Audio is enough. Everything a profile records lives in the words: sentence length, tags, particles, what gets hedged, which analogies recur. Video tells you what was on screen, which the profile does not use. Audio-only recordings are fine, in any format ffmpeg reads.

Two things about the material matter more than its quantity:

- Solo speech. A second voice in the recording is measured and read as the speaker.
- Both registers, if you can get them. Put screencasts and recorded talks in `scripted/` and live lectures in `live/`. Narration imitates the scripted one, and for one measured speaker the two differed more than two speakers do: "right?" at 14.4 per 1000 words live against 3.16 recording alone. If you only have live lectures, say so in the profile's limits section, because everything downstream will lean the wrong way.

Aim for tens of thousands of words. A couple of minutes gives rates that are sampling noise. Check the marks-per-100-words figure `transcribe` prints: an unpunctuated transcript makes every sentence statistic meaningless.

## 2. Measure

```bash
python -m narrationtext measure transcripts/scripted/*.txt --against transcripts/live/*.txt --lang en --name "Ada" --json narration-baseline.json
```

Put the table it prints into the profile unchanged. Do not round, re-describe or improve the numbers; they are the part a reader can check.

## 3. Read the transcripts

This is the actual work and no tool does it. Read a few thousand words end to end, not grep, not a summary. You are looking for habits a writer could imitate on purpose:

- Sentence architecture. The numbers give a median; reading tells you the shape. One careful long sentence followed by two or three very short ones reads completely differently from a steady stream of medium ones, and both give the same median.
- The checking habit, and what it is for. Most speakers have one: a tag, a particle, a rhetorical question. Note where it sits, how often, and what it does. Inviting assent to a claim is not the same move as checking someone is still following a derivation.
- What recurs. Analogies that come back; a joke structure; verbatim repetition of their own phrase for emphasis rather than a synonym or an intensifier.
- What they refuse to do. Decline to do messy algebra live. Refuse to let a convenient analogy stand when it is inexact. Announce a simplification instead of hiding it. These are the most imitable things in a profile and the easiest to miss.
- How they handle not knowing. Admitting ignorance, guessing openly, being wrong and saying so. A flawlessly authoritative narrator is the commonest failure mode.
- Register collisions. Precise technical vocabulary next to something silly.
- How steps are motivated. "Otherwise I cannot see anything" is a different lecturer from one who says "now we substitute".

Quote real lines as evidence. A claim in a profile that is not anchored to something the speaker actually said will be imitated confidently and wrongly.

## 4. Write it

Structure that works:

1. Evidence base and its limits. How much material, which genres, which registers, and what the evidence cannot show. Whisper normalizes disfluencies, so hesitation placement is not recoverable. Undiarized transcripts mean student turns contaminate the counts. Say so.
2. Measured shape. The table, verbatim.
3. The signature moves. Numbered, each with a quote and a note on how often to use it. Say where the line is: "less often and it stops sounding like him; much more often and it turns into parody".
4. Warnings for narration. What does not survive the medium. Board deixis is the universal one: "this", "here", "that one" point at something the listener cannot see.

Write it to be corrected. Say so at the top: it is a description of a person, made by someone reading transcripts, and the person is the authority. Keep it in the course repository rather than with the tooling. Profiles are per course and keep evolving, and courses at different levels drift into different registers.

## What not to do

- Do not invent a habit to fill a heading. An empty section is honest; a plausible fabrication is imitated.
- Do not describe the content of the lectures. The profile is about how they talk.
- Do not write the profile from the numbers alone. If you have not read several thousand words of transcript, say that rather than dressing up statistics as insight.
- Do not treat existing narration as evidence of how the person talks. It is evidence of how somebody wrote for them.
