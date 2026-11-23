# kisz-house-style

How everything we produce should look and read. Install this plugin first; the other kisz plugins load its skills by name.

Skills: `hpi-corporate-design` (colors, Inter type, layout rules, the AISC Light slide template under `assets/templates/`, slide layout principles in `references/slides.md`), `figures-bw` (grey-first charts and diagrams for notebooks, handouts and papers; slides use the corporate design's red accent instead), `kisz-writing` (the team's writing rules for every genre, American English). The skill texts are American English; `grey` stays as the token name and the HPI color name.

Hook: a session-start reminder to load the three skills before writing prose, styling an artefact or plotting.

Prerequisites: figures need `uv` and matplotlib (`uv run --with matplotlib`). Inter is loaded from Google Fonts in HTML; Office documents fall back to Verdana.

Try before merging: `claude --plugin-dir plugins/kisz-house-style`.

The center's claude.ai organization syncs this marketplace from GitLab (Organization settings, Plugins & skills). In the claude.ai chat, skills and commands work, agents and hooks do not; in Claude Code signed in with a claude.ai account, the synced plugin loads its skills, agents and hooks as described under "Install" in the root README. The folder here stays the source.

## Personal overlays

Team skills stay the same for everyone. Personal additions, such as your own voice, spelling or background for `linkedin-posts`, go into `~/.config/kisz/overlays/<skill>.md` (or the folder in `KISZ_OVERLAYS`) on your machine and never into this repository. At session start the hook lists the overlays it finds, and Claude reads the matching overlay when it uses that skill; the overlay wins where the two conflict. Keep the folder in your own dotfiles repository and symlink it, so it survives a new machine. Overlays work in Claude Code only, because claude.ai runs no hooks.
