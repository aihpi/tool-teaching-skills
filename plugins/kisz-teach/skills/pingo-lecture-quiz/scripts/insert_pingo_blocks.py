#!/usr/bin/env python3
"""
insert_pingo_blocks.py — insert PINGO alertblocks into an org-mode Beamer file.

Usage:
  python insert_pingo_blocks.py spec.json lecture.org [--dry-run] [--frame-level 3]

Each question in the spec carries a "slide" field: (a unique substring of) the
heading of the frame whose content the question tests. The block is appended at
the END of that frame, i.e. just before the next heading of level <= frame
level, preceded by a \\pause so it appears after the slide content:

    \\pause

    **** PINGO!                                                       :B_alertblock:
         :PROPERTIES:
         :BEAMER_env: alertblock
         :END:
    <question text>

Rules:
  - frames inside COMMENT or :noexport: subtrees are never matched
  - a question whose text already appears in the file is skipped (idempotent)
  - no second \\pause is added if the frame already ends with one
  - insertions are applied bottom-up so line numbers stay valid
  - the original file is kept as <file>.bak (unless --dry-run)
"""
import argparse, json, re, shutil, sys

HEAD = re.compile(r"^(\*+)\s+(.*)$")
TAG_COL = 66  # column where :B_alertblock: starts, matching existing blocks

def norm(s):
    return " ".join(s.lower().split())

def frames(lines, level):
    """Yield (start, end, title) for active frames; end = index of next heading <= level."""
    heads = []
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))
    dead = None  # level of the enclosing COMMENT/noexport subtree
    out = []
    for k, (i, lv, title) in enumerate(heads):
        if dead is not None and lv <= dead:
            dead = None
        if dead is not None:
            continue
        if title.startswith("COMMENT") or re.search(r":noexport:", title):
            dead = lv
            continue
        if lv != level:
            continue
        end = len(lines)
        for j, lv2, _ in heads[k + 1:]:
            if lv2 <= level:
                end = j
                break
        clean = re.sub(r"\s+:[\w:@]+:\s*$", "", title).strip()
        out.append((i, end, clean))
    return out

def block(question, level):
    head = "*" * (level + 1) + " PINGO!"
    head = head.ljust(TAG_COL) + ":B_alertblock:"
    ind = " " * (level + 2)
    return [head + "\n", ind + ":PROPERTIES:\n", ind + ":BEAMER_env: alertblock\n",
            ind + ":END:\n", " ".join(question.split()) + "\n"]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("org")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--frame-level", type=int, default=3)
    a = ap.parse_args()

    spec = json.load(open(a.spec, encoding="utf-8"))
    lines = open(a.org, encoding="utf-8").read().splitlines(keepends=True)
    full = norm("".join(lines))
    fr = frames(lines, a.frame_level)

    plan, errors = [], []
    for q in spec["questions"]:
        if q.get("slide") is None:
            continue
        if norm(q["question"]) in full:
            print(f"skip (already present): {q['question'][:60]}")
            continue
        hits = [f for f in fr if norm(q["slide"]) in norm(f[2])]
        if len(hits) != 1:
            errors.append(f"slide {q['slide']!r}: {len(hits)} matches "
                          + (str([h[2] for h in hits][:5]) if hits else "(no frame with that heading)"))
            continue
        plan.append((hits[0], q["question"]))

    if errors:
        print("ERRORS — nothing written:\n  " + "\n  ".join(errors), file=sys.stderr)
        sys.exit(1)

    for (start, end, title), question in sorted(plan, key=lambda p: p[0][1], reverse=True):
        k = end
        while k > start + 1 and lines[k - 1].strip() == "":
            k -= 1
        ins = [] if lines[k - 1].strip() == r"\pause" else ["\\pause\n"]
        ins += ["\n"] + block(question, a.frame_level)
        if not lines[k - 1].endswith("\n"):
            lines[k - 1] += "\n"
        lines[k:end] = ins  # trailing blank lines of the frame are replaced
        print(f"line {start + 1:5d}  {title[:45]:45s} <- {question[:50]}")

    if a.dry_run or not plan:
        print(f"{'dry run: ' if a.dry_run else ''}{len(plan)} blocks {'would be ' if a.dry_run else ''}inserted")
        return
    shutil.copy(a.org, a.org + ".bak")
    open(a.org, "w", encoding="utf-8").writelines(lines)
    print(f"inserted {len(plan)} blocks into {a.org} (backup: {a.org}.bak)")

if __name__ == "__main__":
    main()
