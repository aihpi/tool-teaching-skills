#!/usr/bin/env python3
"""
pptx_extract.py — turn a PowerPoint deck into a text outline Claude can read,
and optionally render slides to PNG so figure-heavy slides can be looked at.

Usage:
  python pptx_extract.py deck.pptx [-o outline.md] [--render DIR] [--dpi 80]

The outline lists every slide with its ORIGINAL slide number (as shown in
PowerPoint's slide sorter), title, layout, body text (with indentation for
bullet levels), table contents and speaker notes, plus flags:
  [hidden]        slide is hidden in the slideshow
  [figure-heavy]  little text but pictures/charts/diagrams: read the PNG
  [PINGO]         a PINGO question slide inserted earlier
A summary at the top lists hidden, figure-heavy and duplicate-title slides.

--render converts the deck with LibreOffice (soffice) and writes
DIR/slide-NNN.png named by original slide number. Hidden slides are not
rendered (LibreOffice skips them), so their numbers have no PNG.
It also writes DIR/figures-NN.png contact sheets: the figure-heavy slides,
four per image with their slide numbers, so they can be reviewed in a few
image reads instead of one per slide.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from collections import Counter
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

FIGURE_TEXT_LIMIT = 250   # less body text than this + pictures => figure-heavy
DIAGRAM_LABELS = 5        # this many short free-floating labels => drawn diagram

# Old decks type Greek letters and arrows in the "Symbol" font, stored as
# private-use code points U+F020..U+F0FF. Map them back to Unicode.
_SYM = dict(zip("abgdezhqiklmnxoprstufcywABGDEZHQIKLMNXOPRSTUFCYWJjv",
                "αβγδεζηθικλμνξοπρστυφχψωΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩϑϕϖ"))
_SYM.update({0xA3: "≤", 0xA5: "∞", 0xAB: "↔", 0xAC: "←", 0xAD: "↑", 0xAE: "→",
             0xAF: "↓", 0xB0: "°", 0xB1: "±", 0xB3: "≥", 0xB4: "×", 0xB7: "•",
             0xB8: "÷", 0xB9: "≠", 0xBA: "≡", 0xBB: "≈", 0xD7: "⋅", 0xDB: "⇔",
             0xDE: "⇒", 0xDC: "⇐", 0xC6: "∅", 0xCE: "∈", 0xD6: "√", 0xE5: "∑"})

def run_text(r):
    t = r.text
    if not any(0xF000 <= ord(c) <= 0xF0FF for c in t):
        return t
    symbol = (r.font.name or "").lower() == "symbol"
    out = []
    for c in t:
        o = ord(c)
        if 0xF000 <= o <= 0xF0FF:
            o -= 0xF000
            m = _SYM.get(chr(o)) or _SYM.get(o)
            out.append(m if (symbol and m) else ("" if not symbol else chr(o)))
        else:
            out.append(c)
    return "".join(out)

def link_text(r):
    # Keep the link target next to its text so readers without pptx access can check it.
    t = run_text(r)
    url = r.hyperlink.address if r.hyperlink is not None else None
    return f"{t} <{url}>" if url else t

def para_text(p, links=True):
    f = link_text if links else run_text
    return " ".join("".join(f(r) for r in p.runs).split())

def walk(shapes):
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)
        else:
            yield sh

def slide_info(n, s):
    title_sh = s.shapes.title
    title = " ".join(" ".join(para_text(p, links=False) for p in title_sh.text_frame.paragraphs).split()) if title_sh is not None and title_sh.has_text_frame else ""
    lines, labels, pics, chars = [], [], 0, 0
    for sh in walk(s.shapes):
        if title_sh is not None and sh.shape_id == title_sh.shape_id:
            continue
        if sh.shape_type in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.CHART,
                             MSO_SHAPE_TYPE.EMBEDDED_OLE_OBJECT, MSO_SHAPE_TYPE.LINKED_PICTURE) \
                or getattr(sh, "has_chart", False):
            pics += 1
        if getattr(sh, "is_placeholder", False) and sh.placeholder_format.type in (13, 15, 16):
            continue  # slide number, footer, date
        if sh.has_text_frame:
            paras = [(p.level, para_text(p)) for p in sh.text_frame.paragraphs]
            paras = [(lv, t) for lv, t in paras if t]
            if not getattr(sh, "is_placeholder", False) and paras and \
                    all(len(t.split()) <= 4 for _, t in paras):
                labels += [t for _, t in paras]   # labels inside a drawn diagram
                continue
            for lv, t in paras:
                lines.append("  " * lv + "- " + t)
                chars += len(t)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                cells = [" ".join(" ".join(para_text(p) for p in c.text_frame.paragraphs).split())
                         for c in row.cells]
                lines.append("  | " + " | ".join(cells) + " |")
                chars += sum(map(len, cells))
    notes = ""
    if s.has_notes_slide:
        notes = " | ".join(t for t in (para_text(p) for p in s.notes_slide.notes_text_frame.paragraphs) if t)
    flags = []
    if s._element.get("show") == "0":
        flags.append("hidden")
    if s._element.cSld.get("name") == "PINGO" or title.startswith("PINGO"):
        flags.append("PINGO")
    elif (pics and chars < FIGURE_TEXT_LIMIT) or len(labels) >= DIAGRAM_LABELS:
        flags.append("figure-heavy")
    if labels:
        seen = list(dict.fromkeys(labels))
        lines.append("diagram labels: " + "; ".join(seen))
    return dict(n=n, title=title, layout=s.slide_layout.name, lines=lines,
                notes=notes, flags=flags, pics=pics, chars=chars)

def render(deck, outdir, infos, dpi):
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, deck],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
        pdf = os.path.join(tmp, os.path.splitext(os.path.basename(deck))[0] + ".pdf")
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", pdf, os.path.join(tmp, "p")], check=True)
        pages = sorted(f for f in os.listdir(tmp) if f.startswith("p") and f.endswith(".png"))
        visible = [i["n"] for i in infos if "hidden" not in i["flags"]]
        if len(pages) != len(visible):
            print(f"warning: {len(pages)} rendered pages vs {len(visible)} visible slides; "
                  "page->slide mapping may be off", file=sys.stderr)
        for page, n in zip(pages, visible):
            shutil.move(os.path.join(tmp, page), os.path.join(outdir, f"slide-{n:03d}.png"))
    print(f"rendered {min(len(pages), len(visible))} slides to {outdir}")
    figs = [i["n"] for i in infos if "figure-heavy" in i["flags"] and "hidden" not in i["flags"]]
    sheets = contact_sheets(outdir, figs)
    if sheets:
        print(f"figure-heavy contact sheets: {', '.join(sheets)}")

def contact_sheets(outdir, numbers, per_row=2, per_sheet=4):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return []
    names = []
    for k in range(0, len(numbers), per_sheet):
        chunk = numbers[k:k + per_sheet]
        imgs = [Image.open(os.path.join(outdir, f"slide-{n:03d}.png")).convert("RGB") for n in chunk]
        w, h = imgs[0].size
        rows = (len(imgs) + per_row - 1) // per_row
        sheet = Image.new("RGB", (per_row * w + (per_row - 1) * 10, rows * (h + 30)), "white")
        d = ImageDraw.Draw(sheet)
        for j, (n, im) in enumerate(zip(chunk, imgs)):
            x, y = (j % per_row) * (w + 10), (j // per_row) * (h + 30)
            d.text((x + 5, y + 5), f"Slide {n}", fill="red")
            sheet.paste(im.resize((w, h)), (x, y + 25))
        name = f"figures-{k // per_sheet + 1:02d}.png"
        sheet.save(os.path.join(outdir, name))
        names.append(name)
    return names

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck"); ap.add_argument("-o", "--out")
    ap.add_argument("--render"); ap.add_argument("--dpi", type=int, default=80)
    a = ap.parse_args()

    prs = Presentation(a.deck)
    infos = [slide_info(n, s) for n, s in enumerate(prs.slides, 1)]
    dup = {t: c for t, c in Counter(i["title"] for i in infos if i["title"] and "PINGO" not in i["flags"]).items() if c > 1}
    by = lambda f: [i["n"] for i in infos if f in i["flags"]]

    out = [f"# {os.path.basename(a.deck)}", "",
           f"slides: {len(infos)}  visible: {len(infos) - len(by('hidden'))}",
           f"hidden: {by('hidden')}", f"figure-heavy: {by('figure-heavy')}",
           f"existing PINGO slides: {by('PINGO')}",
           f"duplicate titles: {dup}", ""]
    for i in infos:
        fl = " ".join(f"[{f}]" for f in i["flags"])
        out.append(f"## Slide {i['n']}: {i['title'] or '(no title)'} {fl}".rstrip())
        out.append(f"layout: {i['layout']}" + (f"; pictures/charts: {i['pics']}" if i["pics"] else ""))
        out += i["lines"]
        if i["notes"]:
            out.append(f"notes: {i['notes']}")
        out.append("")
    text = "\n".join(out)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
        print(f"outline: {a.out} ({len(infos)} slides, {len(by('figure-heavy'))} figure-heavy, "
              f"{len(by('hidden'))} hidden)")
    else:
        print(text)
    if a.render:
        render(a.deck, a.render, infos, a.dpi)

if __name__ == "__main__":
    main()
