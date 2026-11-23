#!/usr/bin/env python3
"""
pingo_csv.py — turn a question spec (JSON) into a PINGO import CSV.

Usage:
  python pingo_csv.py spec.json out.csv [--no-shuffle] [--seed N] [--header]

PINGO row layout (13 columns, no header by default):
  type, question, a1..a9, correct, tags
  - single : correct = one 1-based index            e.g. 3
  - multi  : correct = ';'-separated 1-based indices e.g. 1;3
  - text   : a1..a9 and correct empty; the LAST column holds the
             maximum number of answers per participant (default 1)

Answers are reordered (seeded, reproducible): for single-choice questions the
correct option goes to the least-used position so far, so correct answers are
spread evenly over positions; distractors are shuffled around it. multi
questions are shuffled. Pass --no-shuffle to keep the order from the spec.
"""
import argparse, csv, json, random, sys
from collections import Counter

MAX_ANSWERS = 9

def build_row(q, tag, rng, shuffle, used):
    qtype = q.get("type", "single")
    text = " ".join(q["question"].split())
    if qtype == "text":
        row = ["text", text] + [""] * MAX_ANSWERS + ["", str(q.get("max_answers", 1))]
        return row, None
    if qtype not in ("single", "multi"):
        raise ValueError(f"unsupported type {qtype!r} (use single, multi or text)")
    answers = [" ".join(a.split()) for a in q["answers"]]
    correct = q["correct"]
    correct = [correct] if isinstance(correct, int) else list(correct)
    if not 2 <= len(answers) <= MAX_ANSWERS:
        raise ValueError(f"need 2..{MAX_ANSWERS} answers, got {len(answers)}: {text[:60]}")
    if any(not 1 <= c <= len(answers) for c in correct):
        raise ValueError(f"correct index out of range: {text[:60]}")
    if qtype == "single" and len(correct) != 1:
        raise ValueError(f"single-choice needs exactly one correct answer: {text[:60]}")
    order = list(range(len(answers)))
    if shuffle:
        rng.shuffle(order)
        if qtype == "single":
            n = len(answers)
            least = min(used[p] for p in range(1, n + 1))
            target = rng.choice([p for p in range(1, n + 1) if used[p] == least])
            c = correct[0] - 1
            order.remove(c)
            order.insert(target - 1, c)
    new_answers = [answers[i] for i in order]
    new_correct = sorted(order.index(c - 1) + 1 for c in correct)
    row = [qtype, text] + new_answers + [""] * (MAX_ANSWERS - len(new_answers))
    row += [";".join(map(str, new_correct)), tag]
    return row, new_correct

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--no-shuffle", action="store_true")
    ap.add_argument("--seed", type=int, default=None, help="default: derived from tag")
    ap.add_argument("--header", action="store_true", help="write a header row")
    a = ap.parse_args()

    spec = json.load(open(a.spec, encoding="utf-8"))
    tag = spec.get("tag", "")
    rng = random.Random(a.seed if a.seed is not None else tag)
    rows, positions = [], Counter()
    for q in spec["questions"]:
        row, corr = build_row(q, tag, rng, not a.no_shuffle, positions)
        assert len(row) == 13, row
        rows.append(row)
        if corr and q.get("type", "single") == "single":
            positions[corr[0]] += 1

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        if a.header:
            w.writerow(["type", "question"] + [f"a{i}" for i in range(1, 10)] + ["correct", "tags"])
        w.writerows(rows)

    print(f"wrote {len(rows)} questions to {a.out}")
    if positions:
        print("correct-answer positions (single):", dict(sorted(positions.items())))
        if len(rows) >= 5 and max(positions.values()) > 0.6 * sum(positions.values()):
            print("WARNING: correct answers cluster in one position", file=sys.stderr)

if __name__ == "__main__":
    main()
