"""Grade a marimo notebook against the conventions in references/marimo.md.

Usage: python3 -I check_marimo.py NOTEBOOK.py [--run]
--run also exports the notebook headless through uv (needs network or a warm uv cache).
A5 only applies to notebooks with a time.sleep work cell, as in plan-notebook-marimo.md.
Prints one line per check: PASS/FAIL <id> <evidence>.
"""
import ast
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PROSE_SKIP = re.compile(r"^\s*($|#|[-*+>|]|\d+\.|```|<|\$\$)")


def cells(tree: ast.Module) -> list[ast.FunctionDef]:
    out = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            for d in node.decorator_list:
                src = ast.unparse(d)
                if src.startswith("app.cell"):
                    out.append(node)
    return out


def md_strings(fn: ast.FunctionDef) -> list[str]:
    found = []
    for node in ast.walk(fn):
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "mo.md" and node.args:
            arg = node.args[0]
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                found.append(arg.value)
            elif isinstance(arg, ast.JoinedStr):
                found.append("".join(v.value for v in arg.values if isinstance(v, ast.Constant)))
    return found


def broken_paragraphs(text: str) -> int:
    """Count places where two consecutive prose lines belong to one paragraph."""
    lines = text.strip("\n").splitlines()
    hits = 0
    for a, b in zip(lines, lines[1:]):
        if a.strip() and b.strip() and not PROSE_SKIP.match(a) and not PROSE_SKIP.match(b):
            hits += 1
    return hits


def main() -> None:
    path = Path(sys.argv[1]).resolve()
    src = path.read_text()
    tree = ast.parse(src)
    cs = cells(tree)
    res = []

    hidden = [c for c in cs if any("hide_code=True" in ast.unparse(d) for d in c.decorator_list)]
    res.append(("A1 hide_code on every cell", len(hidden) == len(cs), f"{len(hidden)}/{len(cs)} cells hidden"))

    breaks = sum(broken_paragraphs(s) for c in cs for s in md_strings(c))
    res.append(("A2 no manual line breaks in mo.md prose", breaks == 0, f"{breaks} broken line(s)"))

    res.append(("A3 spinner around slow work", "mo.status.spinner" in src or "mo.status.progress_bar" in src, "mo.status.spinner/progress_bar present" if "mo.status." in src else "no mo.status"))

    disabled = bool(re.search(r"run_button\([^)]*disabled\s*=", src, re.S)) or bool(re.search(r"button\([^)]*disabled\s*=", src, re.S))
    res.append(("A4 button disabled after success", disabled, "disabled= on button" if disabled else "no disabled= on any button"))

    work = [c for c in cs if "time.sleep" in ast.unparse(c)]
    shows = [c for c in work if re.search(r"Top passage", ast.unparse(c))]
    res.append(("A5 outcome in a separate display cell", bool(work) and not shows, f"{len(work)} work cell(s), {len(shows)} also render the outcome"))

    bad_stop = []
    for c in cs:
        body = ast.unparse(c)
        i = body.find("mo.stop(")
        if i >= 0 and re.search(r"mo\.ui\.\w+\(", body[i:]):
            bad_stop.append(c.name)
    res.append(("A6 controls defined before mo.stop", not bad_stop, f"cells defining controls after mo.stop: {bad_stop}" if bad_stop else "ok"))

    res.append(("A7 long explanation in mo.accordion", "mo.accordion" in src, "mo.accordion present" if "mo.accordion" in src else "no mo.accordion"))
    res.append(("A8 no plt.show()", "plt.show()" not in src, "plt.show() found" if "plt.show()" in src else "ok"))
    res.append(("A9 no F821 suppression", "F821" not in src, "noqa F821 found" if "F821" in src else "ok"))
    res.append(("A10 no star imports", not re.search(r"import \*", src), "star import found" if re.search(r"import \*", src) else "ok"))

    if "--run" in sys.argv:
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "out.html"
            p = subprocess.run(["uv", "run", "--no-project", "--with", "marimo", "--with", "matplotlib", "marimo", "export", "html", str(path), "-o", str(out)], capture_output=True, text=True, timeout=600, cwd=path.parent)
            log = p.stdout + p.stderr
            html = out.read_text() if out.exists() else ""
            errs = re.findall(r"(Traceback|NameError|MarimoExceptionRaisedError|SyntaxError)", log + html)
            res.append(("A11 headless export runs clean", p.returncode == 0 and not errs, f"exit {p.returncode}, error markers {sorted(set(errs))}"))

    for name, ok, ev in res:
        print(("PASS" if ok else "FAIL"), name, "|", ev)


if __name__ == "__main__":
    main()
