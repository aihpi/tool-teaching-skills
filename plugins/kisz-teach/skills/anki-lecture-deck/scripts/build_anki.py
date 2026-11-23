#!/usr/bin/env python3
"""
build_anki.py: compile anki_*.json files into Anki .apkg decks.

Usage:
  uv run --with genanki python build_anki.py --input-dir <dir> [--content-dir <dir>] [--course-name <name>]

  --input-dir    Directory containing anki_*.json files (required)
  --content-dir  Root directory with chapter subdirs; .apkg files are saved
                 inside the matching ch_XX_* subfolder. If omitted, .apkg
                 files are written next to the JSON files in --input-dir.
  --out-dir      Where to write .apkg files that have no matching chapter
                 folder (default: --input-dir)
  --course-name  Top-level Anki deck name (default: "Course")
"""

import argparse
import glob
import hashlib
import html
import json
import os
import sys


import genanki


# ---------------------------------------------------------------------------
# Stable model: same ID across all runs so Anki recognizes existing notes.
MODEL_ID = 0x414E4B495F4C454E   # "ANKILEC" in ASCII hex
CARD_MODEL = genanki.Model(
    MODEL_ID,
    "Lecture Basic",
    fields=[{"name": "Front"}, {"name": "Back"}],
    templates=[{
        "name": "Card 1",
        "qfmt": (
            '<div style="font-family:sans-serif;font-size:16px;'
            'line-height:1.6;">{{Front}}</div>'
        ),
        "afmt": (
            '<div style="font-family:sans-serif;font-size:16px;'
            'line-height:1.6;">{{FrontSide}}'
            '<hr id=answer>{{Back}}</div>'
        ),
    }],
)


def stable_id(seed: str) -> int:
    """Return a 63-bit deterministic integer from a string seed."""
    h = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    return h & 0x7FFF_FFFF_FFFF_FFFF


def to_html(text: str) -> str:
    """Escape HTML special chars, then convert newlines to <br>."""
    return html.escape(text).replace("\n", "<br>")


def find_chapter_dir(content_dir, chapter_id):
    """Find the chapter subfolder matching ch_<id>_* in content_dir."""
    if not content_dir:
        return None
    pattern = os.path.join(content_dir, f"ch_{chapter_id}_*")
    matches = glob.glob(pattern)
    return matches[0] if matches else None


def build_decks(input_dir, content_dir, course_name, out_dir=""):
    json_files = sorted(glob.glob(os.path.join(input_dir, "anki_*.json")))
    if not json_files:
        print(f"No anki_*.json files found in {input_dir}", file=sys.stderr)
        sys.exit(1)

    total_cards = 0
    results = []

    for jpath in json_files:
        with open(jpath, encoding="utf-8") as f:
            data = json.load(f)

        chapter_id = data["chapter"]          # e.g. "01"
        title      = data.get("title", f"Chapter {chapter_id}")
        cards      = data["cards"]

        deck_name = f"{course_name}::Ch{chapter_id}: {title}"
        deck = genanki.Deck(stable_id(f"{course_name}-ch{chapter_id}"), deck_name)

        for card in cards:
            note = genanki.Note(
                model=CARD_MODEL,
                # GUID from course, chapter and question text: re-importing a
                # card with the same front updates it (e.g. a corrected answer)
                guid=genanki.guid_for(course_name, chapter_id, " ".join(card["front"].split())),
                fields=[to_html(card["front"]), to_html(card["back"])],
                tags=[f"{course_name.lower().replace(' ', '-')}-ch{chapter_id}"],
            )
            deck.add_note(note)

        # Determine output path
        chapter_dir = find_chapter_dir(content_dir, chapter_id)
        if chapter_dir:
            out_file = os.path.join(chapter_dir, f"anki_ch{chapter_id}.apkg")
        else:
            out_file = os.path.join(out_dir or input_dir, f"anki_ch{chapter_id}.apkg")

        genanki.Package(deck).write_to_file(out_file)

        n = len(cards)
        total_cards += n
        results.append((chapter_id, title, n, out_file))
        print(f"  ch_{chapter_id} ({n:3d} cards): {os.path.relpath(out_file)}")

    print(f"\nTotal: {total_cards} cards across {len(results)} decks")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir",   required=True,
                        help="Directory with anki_*.json files")
    parser.add_argument("--content-dir", default="",
                        help="Root dir with chapter subfolders (optional)")
    parser.add_argument("--out-dir", default="",
                        help="Where to write .apkg files not placed in a chapter folder "
                             "(default: --input-dir)")
    parser.add_argument("--course-name", default="Course",
                        help="Top-level Anki deck name (default: Course)")
    args = parser.parse_args()

    build_decks(
        input_dir=os.path.expanduser(args.input_dir),
        content_dir=os.path.expanduser(args.content_dir) if args.content_dir else "",
        course_name=args.course_name,
        out_dir=os.path.expanduser(args.out_dir) if args.out_dir else "",
    )


if __name__ == "__main__":
    main()
