#!/usr/bin/env python3
"""
insert_pingo_slides.py — add a "PINGO!" question slide after given slides of a
PowerPoint deck (the PowerPoint counterpart of insert_pingo_blocks.py).

Usage:
  python insert_pingo_slides.py spec.json deck.pptx [-o out.pptx] [--layout NAME]
                                [--show-answers] [--dry-run]

Each question in the spec carries
  "slide":        ORIGINAL 1-based number of the slide the question follows
                  (as listed by pptx_extract.py)
  "slide_title":  optional but recommended — (part of) that slide's title;
                  if it doesn't match, nothing is written. This catches
                  numbers that went stale because the deck was edited.

The new slide uses one of the deck's own layouts (default: the most used
layout that has a title and a body placeholder), so it matches the template.
Title "PINGO!", body = question text (plus the answer options with
--show-answers). Speaker notes get the options and the correct answer.

Rules:
  - all anchors are resolved before anything is inserted, so numbers never drift
  - a question already present on a PINGO slide is skipped (safe to re-run)
  - anchors on hidden slides or on existing PINGO slides are rejected
  - the input deck is never modified; output defaults to <deck>-pingo.pptx
"""
import argparse, copy, json, os, sys
from collections import Counter
from pptx import Presentation
from pptx.enum.shapes import PP_PLACEHOLDER

BODY_TYPES = (PP_PLACEHOLDER.BODY, PP_PLACEHOLDER.OBJECT)

def norm(s):
    return " ".join(s.lower().split())

def title_of(slide):
    t = slide.shapes.title
    return " ".join(t.text.split()) if t is not None and t.has_text_frame else ""

def is_pingo(slide):
    return slide._element.cSld.get("name") == "PINGO" or title_of(slide).startswith("PINGO")

def pick_layout(prs, name):
    layouts = [l for m in prs.slide_masters for l in m.slide_layouts]
    if name:
        for l in layouts:
            if l.name == name:
                return l
        sys.exit(f"layout {name!r} not found; available: {[l.name for l in layouts]}")
    def ok(l):
        types = [ph.placeholder_format.type for ph in l.placeholders]
        return any(t in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE) for t in types) \
            and any(t in BODY_TYPES for t in types)
    usage = Counter(s.slide_layout.name for s in prs.slides)
    cands = sorted((l for l in layouts if ok(l)), key=lambda l: -usage[l.name])
    if not cands:
        sys.exit("no layout with title + body placeholder; pass --layout")
    return cands[0]

def body_placeholder(slide):
    for ph in slide.placeholders:
        if ph.placeholder_format.type in BODY_TYPES:
            return ph
    return None

def options_text(q):
    corr = q.get("correct", [])
    corr = [corr] if isinstance(corr, int) else list(corr)
    # no option numbers: the CSV script reorders answers, so numbers here would
    # not match what PINGO shows; mark the correct option(s) instead
    return [f"{'✓ CORRECT:' if i in corr else '–'} {a}" for i, a in enumerate(q.get("answers", []), 1)]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("deck")
    ap.add_argument("-o", "--out"); ap.add_argument("--layout")
    ap.add_argument("--show-answers", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    spec = json.load(open(a.spec, encoding="utf-8"))
    prs = Presentation(a.deck)
    slides = list(prs.slides)
    existing = norm(" ".join(
        sh.text_frame.text for s in slides if is_pingo(s) for sh in s.shapes if sh.has_text_frame))

    plan, errors = [], []
    for q in spec["questions"]:
        if q.get("slide") is None:
            continue
        if norm(q["question"]) in existing:
            print(f"skip (already present): {q['question'][:60]}")
            continue
        n = q["slide"]
        if not 1 <= n <= len(slides):
            errors.append(f"slide {n}: out of range (deck has {len(slides)})"); continue
        s = slides[n - 1]
        if q.get("slide_title") and norm(q["slide_title"]) not in norm(title_of(s)):
            errors.append(f"slide {n}: title is {title_of(s)!r}, spec expects {q['slide_title']!r}"); continue
        if s._element.get("show") == "0":
            errors.append(f"slide {n} ({title_of(s)!r}) is hidden"); continue
        if is_pingo(s):
            errors.append(f"slide {n} is itself a PINGO slide"); continue
        plan.append((n, s, q))
    if errors:
        sys.exit("ERRORS — nothing written:\n  " + "\n  ".join(errors))

    layout = pick_layout(prs, a.layout)
    print(f"layout for PINGO slides: {layout.name!r}")
    sld_ids = prs.slides._sldIdLst
    id_of = {s.slide_id: el for el in sld_ids for s in slides if s.slide_id == int(el.get("id"))}
    last_after = {}  # anchor slide_id -> sldId element to insert after
    for n, s, q in plan:
        print(f"after slide {n:3d}  {title_of(s)[:45]:45s} <- {q['question'][:50]}")
        if a.dry_run:
            continue
        new = prs.slides.add_slide(layout)
        new._element.cSld.set("name", "PINGO")
        new.shapes.title.text = "PINGO!"
        body = body_placeholder(new)
        lines = [" ".join(q["question"].split())]
        if a.show_answers and q.get("answers"):
            lines += list(q["answers"])  # spec order; PINGO may show a different order
        if body is not None:
            tf = body.text_frame
            tf.text = lines[0]
            for extra in lines[1:]:
                p = tf.add_paragraph(); p.text = extra; p.level = 1
        # carry over footer / slide number / date from the anchor slide
        for ph in s.placeholders:
            if ph.placeholder_format.type in (PP_PLACEHOLDER.FOOTER, PP_PLACEHOLDER.SLIDE_NUMBER,
                                              PP_PLACEHOLDER.DATE):
                el_copy = copy.deepcopy(ph._element)
                el_copy.nvSpPr.cNvPr.set("id", str(new.shapes._next_shape_id))  # keep ids unique
                new.shapes._spTree.append(el_copy)
        notes = [f"PINGO ({spec.get('tag', '')}, {q.get('type', 'single')})"] + options_text(q)
        new.notes_slide.notes_text_frame.text = "\n".join(notes)
        el = sld_ids[-1]
        sld_ids.remove(el)
        anchor = last_after.get(s.slide_id, id_of[s.slide_id])
        anchor.addnext(el)
        last_after[s.slide_id] = el

    if a.dry_run:
        print(f"dry run: {len(plan)} slides would be inserted"); return
    if not plan:
        print("nothing to insert"); return
    out = a.out or os.path.splitext(a.deck)[0] + "-pingo.pptx"
    if os.path.abspath(out) == os.path.abspath(a.deck):
        sys.exit("refusing to overwrite the input deck; choose another -o")
    prs.save(out)
    print(f"inserted {len(plan)} PINGO slides -> {out}")

if __name__ == "__main__":
    main()
