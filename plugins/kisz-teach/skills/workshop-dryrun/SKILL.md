---
name: workshop-dryrun
description: "Checks that a workshop repository works for a participant, once before the workshop. Use when a workshop is coming up and its repository changed since the last dry run (\"dry run\", \"before the workshop\", \"Probelauf\", \"Generalprobe\", \"läuft das Repo noch\", \"test the workshop repository\", \"a participant cannot run the notebook\", \"Teilnehmer kann das Notebook nicht starten\"), or when pr-review hands over a branch to verify. Not after every commit."
---

# workshop-dryrun

A dry run replays a participant's first hour on a clean machine: every README step as written, every notebook in the participant's view, every README claim against the code.

## Purpose

Input: a repository URL, optionally a ref (branch, tag, PR head) and a scope (named notebooks or README sections, as pr-review sends). Done when the report is saved with one row per README step, notebook and claim, each with command, exit code, an excerpt of at most five lines and a verdict (`pass`, `fail`, `unclear`, `contradiction`, `env`); every other verdict than `pass` links a patch or issue draft; the clone and its containers are gone.

## Authority

- Alone: clone into a temp folder, `uv sync` there, start and stop the README's containers and servers, run notebooks, write report, patches, issue drafts.
- Propose: README changes, repo fixes, issues (body file plus a one-line `gh issue create` command).
- Never: commit, push or open issues; touch the user's working tree; install globally; print or quote a secret; report an OS you did not run as tested.
- Budget: one clone, 20 minutes per notebook, 90 minutes per run.

## State

- Persists: `${KISZ_DRYRUN_DIR:-~/.config/kisz/dryrun}/<slug>/<YYYY-MM-DD>-<sha7>.md` with `patches/`, `issues/` and logs of non-passing rows. `<slug>` is the URL's last two path segments without `.git`, joined by `-` (`aihpi-workshop-rag`).
- Per run: the temp folder and the compose project `dryrun-<sha7>`, both removed at the end.
- Forgotten: secret values; workarounds used to reach later steps.

## Rules

- No evidence line, it did not happen.
- Literal: the README's commands, in its order. A step without a command is `unclear` with a question; to reach later steps run the obvious command and mark the row `workaround`.
- Servers (`marimo run`, an app, `docker compose up` without `-d`): background under `timeout 60`, `pass` when the port answers to `curl`, then stop; exit 124 is not a failure.
- Participant view: `marimo run` hides `print`; check promised output in the exported HTML.
- A failure caused by this machine (VPN, busy port, active virtualenv, slow link) is `env`: a troubleshooting line if participants can hit it, never a repo change.
- Prerequisites: only what https://github.com/aihpi/workshop-getting-started installs; read its README once per run.
- Report prose: load `kisz-writing`.

## Steps

1. Skip: `git ls-remote <url> <ref or HEAD>`. If `<slug>/*-<sha7>.md` exists, stop with "No changes since the dry run on <date>: <path>" unless the user asks for a rerun.
2. `D=$(mktemp -d)`; clone into `$D/repo`; check out the ref (PR head: `fetch origin pull/<n>/head`, `checkout FETCH_HEAD`).
3. Read the root README and every README it sends participants to. Each step is a row.
4. A step needs a key: ask the user for a file to copy into the clone; without one the row is `unclear (needs secret)` and the run goes on.
5. Run each step with `timeout`; record exit code and output tail. Set `COMPOSE_PROJECT_NAME=dryrun-<sha7>` before `docker compose`.
6. Notebooks in scope. marimo: `timeout 1200 uv run marimo export html <nb> -o "$D/out/<name>.html"`; a non-zero exit or `Traceback`, `NameError`, `AssertionError` in the HTML fails; `uv run marimo check <nb>` errors fail, warnings are notes. Jupyter: `timeout 1200 uv run --with nbconvert jupyter nbconvert --to notebook --execute <nb> --output-dir "$D/out"`.
7. Claims: prerequisites, ports, "Docker must be running", promised outputs, each `.env` key (`grep -rn <KEY>`). `pass`, or `contradiction` citing README line and code line.
8. For each row that is not `pass`: `patches/<row>.diff` (unified diff of the README) or `issues/<row>.md`.
9. Report: header (URL, ref, SHA, date, OS, tool versions), table `# | Step | Command | Exit | Evidence | Verdict | Fix`, notes, questions. Save at the state path.
10. `docker compose -p dryrun-<sha7> down -v`, stop servers, `rm -rf "$D"`.
11. Reply: counts per verdict, blockers first, questions, report path.

## Handoffs

- In: the user before a workshop; workshop preparation; a colleague who cannot run a notebook; pr-review with ref and scope (return report path and verdicts).
- Escalate at once: a needed secret is missing; an AI Hub model is down (`env`); a paid account is required; less than 5 GB free disk.
- Out: patches and issues to the user; layout problems (template, README sections, topics) to `aihpi-repo` (plugin kisz-code).
- Refuse: fixing main directly.

## Exceptions

- Clone or `uv sync` fails: one `fail` row, report, clean up, stop.
- Notebook at 20 minutes: `fail (timeout)`; continue while the 90 minutes last, then the rest is `not run` and the report `incomplete`.
- READMEs contradict each other or workshop-getting-started: `contradiction` citing both lines; do not choose.
- Duplicate run: step 1. Leftover containers go only through their own `dryrun-<sha7>` project, never by image or port.
