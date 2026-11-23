<div style="background-color: #ffffff; color: #000000; padding: 10px;">
<img src="00_aisc/img/logo_aisc_bmftr.jpg">
<h1> Teaching skills for Claude
</div>

This repository is a Claude Code plugin marketplace with the skills the KI-Servicezentrum Berlin-Brandenburg uses to make teaching material. A skill is a set of written instructions that Claude loads when a task matches its description. The skills here turn recurring teaching tasks into fixed procedures: planning a slide deck, building a notebook, adding quiz questions to a lecture, making flashcards.

## Features

The plugin `kisz-teach` holds the teaching skills.

| Skill | What it does |
|---|---|
| `content-creation` | Entry point. Asks how much you want to hand over (`no`, `lite` or `full`) and routes to one of the next three skills. |
| `slides-creation` | Plans one slide deck in a `plan.md` with exactly the text of every slide, waits for your approval, then builds the deck from the template. |
| `marimo-creation` | Plans and builds one teaching notebook in marimo, and converts Jupyter notebooks. |
| `workshop-creation` | Plans a workshop or course with several components and keeps them consistent. |
| `pingo-lecture-quiz` | Writes PINGO live quiz questions for a lecture chapter and inserts them into the slides. |
| `anki-lecture-deck` | Turns lecture slides into Anki flashcard decks. |
| `write-narration`, `build-voice-profile` | Write the spoken text for lecture slides in a speaker's own voice. |
| `workshop-dryrun` | Runs a workshop repository the way a participant meets it and reports what fails. |

The three modes of `content-creation` are steps of automation. In `no`, Claude only applies the layout. In `lite`, Claude writes a plan and you read every sentence before a slide exists. In `full`, Claude also runs a fixed interview (learner, key message, goals) and two review roles, an audience and a presenter, check the result.

The plugin `kisz-house-style` holds what the teaching skills load for look and wording: `hpi-corporate-design` with the AISC Light slide template, `figures-bw` for charts and diagrams, and `kisz-writing` for prose. If you teach outside HPI, name your own `.pptx` template in the plan header.

## Setup and installation

### Prerequisites

You need [Claude Code](https://code.claude.com/docs) with a Claude account. The skills that run scripts need [uv](https://docs.astral.sh/uv/). If you are new to these tools, start with https://github.com/aihpi/workshop-getting-started.

Slide decks are built with Anthropic's `pptx` skill. It is part of claude.ai. In Claude Code, install it once:

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

### Quick start

1. Add this marketplace in Claude Code:
   ```
   /plugin marketplace add aihpi/tool-teaching-skills
   ```

2. Install the two plugins, the house style first:
   ```
   /plugin install kisz-house-style@aihpi-teaching
   /plugin install kisz-teach@aihpi-teaching
   ```

3. Restart Claude Code and ask for teaching material, for example "Plan a 20-minute talk on retrieval-augmented generation for administrative staff".

## User guide

### Using the tool

1. Open Claude Code in an empty folder for your deck, notebook or workshop.
2. Describe what you need. `content-creation` asks for the mode and names the skill it hands over to.
3. Answer the interview questions. Each one comes with a recommended answer.
4. Read the plan in the plan panel and comment on it. Nothing is built before you approve.
5. Run `pingo-lecture-quiz` or `anki-lecture-deck` on existing lecture slides when you want quizzes or flashcards.

Each plugin has its own README with the details: [kisz-teach](plugins/kisz-teach/README.md) and [kisz-house-style](plugins/kisz-house-style/README.md).

### Recommendations

Start with mode `no` or `lite` on a small deck, and move to `full` once you trust the plan format. Keep the `plan.md` next to the deck; later changes go through the plan first.

## Limitations

- The plan panel and the review roles exist only in Claude Code. In the claude.ai app the skills review the plan in chat and play the roles themselves.
- `write-narration` and `build-voice-profile` need the narration toolchain at https://gitlab.hpi.de/itsw_lehre/narration, which requires an HPI GitLab login.
- The skills produce drafts. The lecturer stays responsible for the content and reads every slide text before it is built.
- This repository is a snapshot of the team's internal plugins. It is updated by hand and can lag behind.

## References

- [Claude Code plugins](https://code.claude.com/docs/en/plugins)
- [Anthropic skills](https://github.com/anthropics/skills)
- [PINGO](https://pingo.coactum.de/)
- [Anki](https://apps.ankiweb.net/)

## Author
- [Hanno Müller](https://hpi.de/kisz)

## Issues and the project board

`.github/workflows/add-issue-to-project.yml` adds every new issue to the [AIHPI project board](https://github.com/orgs/aihpi/projects/3). The repository is public, so it inherits the organization-level secret `ADD_ISSUE_TO_PROJECT` and needs no setup.

## License

MIT, see [LICENSE](LICENSE).

---

## Acknowledgements
<img src="00_aisc/img/logo_bmftr_de.png" alt="drawing" style="width:170px;"/>

The [AI Service Centre Berlin Brandenburg](http://hpi.de/kisz) is funded by the [Federal Ministry of Research, Technology and Space](https://www.bmbf.de/) under the funding code 16IS22092.
