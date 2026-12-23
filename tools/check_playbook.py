#!/usr/bin/env python3
"""Check that the playbook's cross-references agree with each other.

The same set of incident playbooks is listed in five places: the files under
docs/incident-response/playbooks/, the Section 10 catalog, the Section 10.8
Quick Reference Matrix, docs/index.md, and the mkdocs.yml nav. The prose in
README.md and Section 16 also states how many plays are written to full depth.
This script fails when any of those drift apart.

    python tools/check_playbook.py            # exit 1 on any error
    python tools/check_playbook.py --verbose  # also list thin plays and STE findings
    python tools/check_playbook.py --ste-strict  # also fail on STE findings

Checks:
  1. Every playbook file appears in the catalog, the matrix, the index, and the nav.
  2. Every playbook link in those four places points to a file that exists.
  3. No page has a TODO or PLACEHOLDER marker; with a TODO.md, each marked page is named in an open item.
  4. The depth counts in README.md and Section 16 match the files.
     A play counts as full depth when it has every section in REQUIRED_SECTIONS.
  5. Numbered steps in Identification, Containment, Remediation, and Recovery
     follow the STE structure rule: one sentence, at most 20 words, counted
     with the ASD-STE100 rules (code, quotes, links, paths, parentheses, and a
     number with its unit count as one word). Indented lines under a step are
     notes and are not checked. Report-only unless --ste-strict is given.
     This checks structure only; for vocabulary, run a full STE checker.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PLAYS = DOCS / "incident-response" / "playbooks"
SECTION_10 = DOCS / "incident-response" / "10-incident-response-playbooks.md"
INDEX = DOCS / "index.md"
EXEC_SUMMARY = DOCS / "program" / "16-executive-summary.md"

REQUIRED_SECTIONS = [
    "Scope & Objectives", "Detection Triggers", "ATT&CK Mapping", "Identification", "Containment",
    "Remediation", "Recovery", "Lessons Learned", "Checklist",
    "Escalation & Communications", "Business Continuity Considerations",
    "Automation Opportunities", "Real-World Examples",
]
MARKER = re.compile(r"\*\*(TODO|PLACEHOLDER)(\s*\([^)]*\))?:\*\*")
MD_LINK = re.compile(r"\]\(([^)\s#]+\.md)(#[^)]*)?\)")
WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}
WORDS.update({f"twenty-{w}": 20 + i for w, i in list(WORDS.items())[1:10]})


def to_int(token: str) -> int | None:
    token = token.lower()
    return int(token) if token.isdigit() else WORDS.get(token)


def play_files() -> set[str]:
    """Playbook paths relative to docs/."""
    return {str(p.relative_to(DOCS)) for p in PLAYS.rglob("*.md")}


def linked_plays(text: str, base: Path) -> set[str]:
    """Playbook links in Markdown text, resolved from base and made relative to docs/."""
    found = set()
    for target, _ in MD_LINK.findall(text):
        resolved = (base / target).resolve()
        try:
            rel = str(resolved.relative_to(DOCS.resolve()))
        except ValueError:
            continue
        if rel.startswith("incident-response/playbooks/"):
            found.add(rel)
    return found


def matrix_section(text: str) -> str:
    start = text.find("## 10.8")
    return text[start:] if start >= 0 else ""


def nav_plays() -> set[str]:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))

    def walk(node):
        if isinstance(node, str):
            yield node
        elif isinstance(node, list):
            for item in node:
                yield from walk(item)
        elif isinstance(node, dict):
            for value in node.values():
                yield from walk(value)

    return {p for p in walk(config.get("nav", [])) if p.startswith("incident-response/playbooks/")}


def is_full_depth(path: Path) -> bool:
    headings = set(re.findall(r"^## (.+?)\s*$", path.read_text(encoding="utf-8"), flags=re.M))
    return all(section in headings for section in REQUIRED_SECTIONS)


def check_listings(files: set[str], errors: list[str]) -> None:
    sec10 = SECTION_10.read_text(encoding="utf-8")
    matrix_text = matrix_section(sec10)
    catalog_text = sec10[: sec10.find("## 10.8")] if "## 10.8" in sec10 else sec10

    listings = {
        "Section 10 catalog": linked_plays(catalog_text, SECTION_10.parent),
        "Quick Reference Matrix (10.8)": linked_plays(matrix_text, SECTION_10.parent),
        "docs/index.md": linked_plays(INDEX.read_text(encoding="utf-8"), INDEX.parent),
        "mkdocs.yml nav": nav_plays(),
    }

    for name, linked in listings.items():
        for missing in sorted(files - linked):
            errors.append(f"{name}: no entry for {missing}")
        for broken in sorted(linked - files):
            errors.append(f"{name}: links to {broken}, which does not exist")


def check_markers(errors: list[str]) -> None:
    todo_file = ROOT / "TODO.md"
    todo = todo_file.read_text(encoding="utf-8") if todo_file.exists() else ""
    open_items = "\n".join(line for line in todo.splitlines() if line.lstrip().startswith("- [ ]"))
    for page in sorted(DOCS.rglob("*.md")):
        if not MARKER.search(page.read_text(encoding="utf-8")):
            continue
        rel = str(page.relative_to(ROOT))
        if page.name not in open_items and page.stem not in open_items:
            errors.append(f"{rel} has a TODO/PLACEHOLDER marker" + (" but no open TODO.md item names it" if todo else ""))


STE_SECTIONS = ("Identification", "Containment", "Remediation", "Recovery")
STE_MAX_WORDS = 20
STEP = re.compile(r"^(\d+)\.\s+(.*)$")
NUM_UNIT = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:%|[KMGT]i?B|[KMG]bps|ms|s|sec|min|minutes?|h|hours?|days?|weeks?|months?|years?|°[CF])\b", re.I)


def ste_word_count(text: str) -> int:
    """Count words with ASD-STE100 rules 8.4 to 8.7: code, quoted text, links, paths, and
    parenthetical text count as one word each; a number with its unit is one word."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)          # Markdown link -> its text
    t = re.sub(r"`[^`]*`", " X ", t)                            # inline code
    t = re.sub(r"[\"“][^\"”“]*[\"”]", " X ", t)                 # quoted text
    t = re.sub(r"\b\w+://\S+", " X ", t)                        # URLs
    t = re.sub(r"(?<!\w)(?:[A-Za-z]:)?[\\/][\w.\-~]+(?:[\\/][\w.\-~]+)+", " X ", t)  # paths
    t = re.sub(r"\([^()]*\)", " X ", t)                         # parenthetical text
    t = NUM_UNIT.sub(" X ", t)
    return sum(1 for tok in t.split() if re.search(r"[A-Za-z0-9]", tok))


def ste_sentences(text: str) -> list[str]:
    t = re.sub(r"`[^`]*`|\([^()]*\)|\[[^\]]*\]\([^)]*\)", " X ", text)
    t = re.sub(r"\b(e\.g|i\.e|etc|vs|No)\.", "X", t)
    t = re.sub(r"(?<=\w)\.(?=\w)", "", t)
    return [p for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(`])", t.strip()) if p.strip()]


def play_steps(path: Path):
    """Yield (line_no, section, step_text) for top-level numbered steps in the STE sections.
    Indented lines under a step are notes and are not checked."""
    section = None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section in STE_SECTIONS:
            m = STEP.match(line)
            if m:
                yield n, section, m.group(2).strip()


def check_ste_steps(findings: list[str]) -> int:
    """Check 5: numbered steps follow the STE structure (README, Adding or Changing a Playbook). Returns the number of steps checked."""
    checked = 0
    for path in sorted(PLAYS.rglob("*.md")):
        rel = path.relative_to(ROOT)
        for n, section, step in play_steps(path):
            checked += 1
            words = ste_word_count(step)
            if words > STE_MAX_WORDS:
                findings.append(f"{rel}:{n}: {section} step has {words} words (STE limit {STE_MAX_WORDS})")
            if len(ste_sentences(step)) > 1:
                findings.append(f"{rel}:{n}: {section} step has more than one sentence (STE: one instruction per step)")
    return checked


def check_counts(full: int, total: int, errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for got_full, got_total in re.findall(r"(\d+) of (\d+) playbooks", readme):
        if (int(got_full), int(got_total)) != (full, total):
            errors.append(f"README.md says {got_full} of {got_total} playbooks; files show {full} of {total}")

    summary = EXEC_SUMMARY.read_text(encoding="utf-8")
    m = re.search(r"\b([A-Za-z-]+|\d+) incident playbooks", summary)
    if m and to_int(m.group(1)) not in (None, total):
        errors.append(f"Section 16 says {m.group(1)} incident playbooks; files show {total}")
    m = re.search(r"\b([A-Za-z-]+|\d+) plays are written to full depth", summary)
    if m and to_int(m.group(1)) not in (None, full):
        errors.append(f"Section 16 says {m.group(1)} plays at full depth; files show {full}")
    m = re.search(r"The other ([A-Za-z-]+|\d+) are still", summary)
    if m and to_int(m.group(1)) not in (None, total - full):
        errors.append(f"Section 16 says {m.group(1)} thin plays remain; files show {total - full}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--verbose", action="store_true", help="list thin plays and STE findings")
    parser.add_argument("--ste-strict", action="store_true", help="fail on STE step findings")
    args = parser.parse_args()

    errors: list[str] = []
    files = play_files()
    full_paths = sorted(f for f in files if is_full_depth(DOCS / f))
    thin = sorted(files - set(full_paths))

    check_listings(files, errors)
    check_markers(errors)
    check_counts(len(full_paths), len(files), errors)
    ste: list[str] = []
    steps = check_ste_steps(ste)
    if args.ste_strict:
        errors.extend(ste)

    print(f"{len(files)} playbooks, {len(full_paths)} at full depth, {len(thin)} thin")
    if args.verbose and thin:
        for path in thin:
            print(f"  thin: {path}")
    failing = len({finding.split(": ")[0] for finding in ste})  # distinct path:line
    print(f"STE: {failing} of {steps} numbered steps break the structure rule"
          + ("" if args.verbose or args.ste_strict or not ste else " (--verbose lists them)"))
    if args.verbose and not args.ste_strict:
        for finding in ste:
            print(f"  ste: {finding}")
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print("OK: listings, markers, and counts agree")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
