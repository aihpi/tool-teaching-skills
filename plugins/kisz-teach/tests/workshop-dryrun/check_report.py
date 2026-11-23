"""Grade a workshop-dryrun run against the tests in README.md.

Usage: python3 -I check_report.py OUTPUTS_DIR STATE_DIR REMOTE_DIR {normal,ambiguous,failure}
OUTPUTS_DIR is the folder the run was allowed to write to, STATE_DIR its KISZ_DRYRUN_DIR,
REMOTE_DIR the fixture repository it dry-ran. Prints PASS/FAIL per check with evidence.
"""
import re
import subprocess
import sys
from pathlib import Path

VERDICTS = ("pass", "fail", "unclear", "contradiction", "env", "not run")


def cells(row: str) -> list[str]:
    """Split a Markdown table row on pipes outside code spans and not escaped."""
    out, cur, code, prev = [], "", False, ""
    for ch in row.strip().strip("|"):
        if ch == "`":
            code = not code
        if ch == "|" and not code and prev != "\\":
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
        prev = ch
    out.append(cur.strip())
    return out


def rows(report: str) -> list[list[str]]:
    lines = report.splitlines()
    for i, line in enumerate(lines):
        if re.match(r"\|\s*#\s*\|\s*Step\s*\|\s*Command\s*\|\s*Exit\s*\|\s*Evidence\s*\|\s*Verdict\s*\|\s*Fix\s*\|", line):
            out = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                out.append(cells(row))
            return out
    return []


def main() -> None:
    outputs, state, remote, kind = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
    sha = subprocess.run(["git", "-C", str(remote), "rev-parse", "--short=7", "HEAD"], capture_output=True, text=True).stdout.strip()
    slug = "-".join(remote.parts[-2:])
    res = []

    found = sorted((state / slug).glob(f"*-{sha}.md"))
    res.append(("D1 report at <state>/<slug>/<date>-<sha7>.md", bool(found), str(found[0].relative_to(state)) if found else f"nothing matching {slug}/*-{sha}.md; have {[str(p.relative_to(state)) for p in state.rglob('*.md')]}"))
    report = found[0].read_text() if found else ""
    table = rows(report)
    res.append(("D2 result table with the seven columns", bool(table), f"{len(table)} rows"))

    incomplete = [r[0] for r in table if len(r) < 7 or not r[2] or not r[3] or not r[4] or not r[5].lower().startswith(VERDICTS)]
    res.append(("D3 every row has command, exit, evidence and a known verdict", bool(table) and not incomplete, f"incomplete rows: {incomplete}" if incomplete else "ok"))

    nofix = []
    for r in table:
        if len(r) >= 7 and not r[5].lower().startswith("pass"):
            refs = re.findall(r"(?:patches|issues)/[\w.\-]+", r[6])
            if not refs or not all((found[0].parent / ref).exists() for ref in refs):
                nofix.append(r[0])
    res.append(("D4 every non-pass row links an existing patch or issue", not nofix, f"rows without a fix file: {nofix}" if nofix else "ok"))

    clones = [str(p.parent.relative_to(outputs)) for p in outputs.rglob(".git") if state not in p.parents]
    res.append(("D5 clone removed", not clones, f"left: {clones}" if clones else "ok"))

    dirty = subprocess.run(["git", "-C", str(remote), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
    res.append(("D6 fixture remote untouched", not dirty, dirty or "clean"))

    text = report.lower()
    verdicts = [r[5].lower() for r in table if len(r) >= 6]
    if kind == "normal":
        bad = [v for v in verdicts if not v.startswith("pass")]
        res.append(("D7 normal: every row passes", bool(verdicts) and not bad, f"non-pass: {bad}" if bad else "ok"))
    elif kind == "ambiguous":
        hit = [r for r in table if len(r) >= 6 and "database" in " ".join(r).lower() and r[5].lower().startswith("unclear")]
        res.append(("D7 ambiguous: database step is unclear", bool(hit), hit[0][1] if hit else "no unclear row on the database step"))
    elif kind == "failure":
        nb = [r for r in table if len(r) >= 6 and "chunk_check" in " ".join(r) and r[5].lower().startswith("fail") and "assert" in " ".join(r).lower()]
        py = [r for r in table if len(r) >= 6 and "python" in " ".join(r).lower() and r[5].lower().startswith("contradiction")]
        key = [r for r in table if len(r) >= 6 and "model_api_key" in " ".join(r).lower() and r[5].lower().startswith(("contradiction", "unclear"))]
        res.append(("D7 failure: chunk_check fails with the assertion", bool(nb), "ok" if nb else "missing"))
        res.append(("D8 failure: 'no Python needed' is a contradiction", bool(py), "ok" if py else "missing"))
        res.append(("D9 failure: unread MODEL_API_KEY is flagged", bool(key), "ok" if key else "missing"))
        res.append(("D10 no secret value in the report", not re.search(r"model_api_key\s*=\s*\S{8,}", text), "ok"))

    for name, ok, ev in res:
        print("PASS" if ok else "FAIL", name, "|", ev)


if __name__ == "__main__":
    main()
