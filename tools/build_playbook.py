#!/usr/bin/env python3
"""Combine the docs tree back into a single playbook document.

Pages come from the `nav` in mkdocs.yml, then get re-sorted into the original
document order (Sections 1-16, appendices, references). Index pages are
skipped. Output is Markdown by default; DOCX/PDF/HTML are produced with pandoc.

    python tools/build_playbook.py
    python tools/build_playbook.py --format docx --reference-doc styles.docx
    python tools/build_playbook.py --format pdf --version v1.2.0   # needs WeasyPrint

PDF goes through pandoc's HTML writer and WeasyPrint with tools/release/print.css.
pdflatex cannot render characters the docs use (arrows, multiplication signs),
and WeasyPrint handles wide tables and page-numbered contents better.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _display(path: Path) -> str:
    """Show a path relative to the repo when it is inside it, absolute otherwise."""
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


DOCS = ROOT / "docs"
PRINT_CSS = ROOT / "tools" / "release" / "print.css"
AUTHOR = "J.M. Hill"
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")


def flatten(nav):
    for entry in nav:
        if isinstance(entry, str):
            yield entry
            continue
        for value in entry.values():
            if isinstance(value, list):
                yield from flatten(value)
            else:
                yield value


def sort_key(item):
    pos, page = item
    name = Path(page).name
    if page.startswith("incident-response/playbooks/"):
        return (0, 10, pos)
    if page.startswith("appendices/"):
        return (1, 0, pos)
    m = re.match(r"(\d+)-", name)
    if m:
        return (0, int(m.group(1)), pos)
    return (2, 0, pos)


def ordered_pages():
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text())
    pages = [p for p in flatten(config["nav"]) if Path(p).name != "index.md"]
    missing = [p for p in pages if not (DOCS / p).exists()]
    if missing:
        sys.exit(f"mkdocs.yml nav points at missing files: {missing}")
    return [p for _, p in sorted(enumerate(pages), key=sort_key)]


def rewrite(page, text, out_dir, absolute_images=False):
    src_dir = (DOCS / page).parent

    def image(m):
        target = (src_dir / m.group(2)).resolve()
        path = target.as_posix() if absolute_images else Path(os.path.relpath(target, out_dir)).as_posix()
        return f"![{m.group(1)}]({path})"

    def link(m):
        label, href = m.groups()
        if href.startswith(("http://", "https://", "mailto:")):
            return m.group(0)
        # Cross-page links become in-document anchors, or plain text without one.
        return f"[{label}](#{href.split('#', 1)[1]})" if "#" in href else label

    text = IMAGE.sub(image, text)
    text = LINK.sub(link, text)
    if page.startswith("incident-response/playbooks/"):
        # Nest individual playbooks under Section 10.
        text = re.sub(r"^(#{1,5}) ", r"#\1 ", text, flags=re.M)
    return text.strip() + "\n"


def _slug_mkdocs(text):
    """Python-Markdown toc slugify, as MkDocs uses: runs of spaces and hyphens collapse."""
    import unicodedata
    value = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    return re.sub(r"[-\s]+", "-", value)


def _slug_gfm(text):
    """pandoc gfm auto_identifiers: punctuation dropped, each space becomes a hyphen, no collapsing."""
    value = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    return re.sub(r"\s", "-", value.strip())


def fix_anchors(markdown):
    """Docs link to MkDocs-style anchors; pandoc generates gfm-style ids. Map one to the other."""
    mapping = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.M):
        plain = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading)
        md, gfm = _slug_mkdocs(plain), _slug_gfm(plain)
        if md != gfm:
            mapping.setdefault(md, gfm)
    return re.sub(r"\]\(#([^)\s]+)\)", lambda m: f"](#{mapping.get(m.group(1), m.group(1))})", markdown)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--format", choices=["md", "docx", "pdf", "html"], default="md")
    ap.add_argument("--output", type=Path, help="output file (default build/open-defense-playbook.<format>)")
    ap.add_argument("--reference-doc", type=Path, help="DOCX whose styles pandoc should copy")
    ap.add_argument("--version", help="version label for the title page, e.g. v1.2.0")
    ap.add_argument("--date", help="date for the title page (default: today)")
    args = ap.parse_args()

    out = args.output or ROOT / "build" / f"open-defense-playbook.{args.format}"
    out.parent.mkdir(parents=True, exist_ok=True)

    # PDF output may land outside the repo (CI temp dirs); absolute image paths always resolve.
    absolute = args.format == "pdf"
    parts = [rewrite(p, (DOCS / p).read_text(encoding="utf-8"), out.parent, absolute) for p in ordered_pages()]
    combined = fix_anchors("\n".join(parts))
    md_path = out if args.format == "md" else out.with_suffix(".md")
    md_path.write_text(combined, encoding="utf-8")
    print(f"wrote {_display(md_path)} ({len(parts)} pages)")
    if args.format == "md":
        return

    if not shutil.which("pandoc"):
        sys.exit("pandoc not found; install it or use --format md")
    import datetime
    date = args.date or datetime.date.today().isoformat()
    stamp = f"Release {args.version} \u00b7 {date}" if args.version else date
    cmd = ["pandoc", str(md_path), "-f", "gfm", "-o", str(out),
           "--resource-path", str(out.parent), "--toc", "--toc-depth=2",
           "--metadata", "title=Open Defense Playbook",
           "--metadata", "subtitle=Repeatable decision-making over tool-specific procedures.",
           "--metadata", f"author={AUTHOR}", "--metadata", f"date={stamp}"]
    if args.format == "pdf":
        if not shutil.which("weasyprint"):
            sys.exit("weasyprint not found; pip install -r tools/release/requirements.txt")
        cmd += ["-t", "html5", "--standalone", "--embed-resources", "--pdf-engine=weasyprint",
                "--css", str(PRINT_CSS), "--metadata", "lang=en-US"]
    if args.reference_doc:
        cmd += ["--reference-doc", str(args.reference_doc)]
    subprocess.run(cmd, check=True)
    print(f"wrote {_display(out)}")


if __name__ == "__main__":
    main()
