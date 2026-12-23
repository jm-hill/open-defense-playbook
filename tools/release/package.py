#!/usr/bin/env python3
"""Build a release: the playbook PDF plus a zip of the PDF and every tracked tool and template.

    python tools/release/package.py --version v1.2.0             # writes dist/
    python tools/release/package.py --version v1.2.0 --notes "..."  # extra text for the release notes

Outputs in dist/:
  open-defense-playbook-<version>.pdf      the full playbook, cover stamped with the version
  open-defense-playbook-<version>.zip      open-defense-playbook-<version>/ with the PDF, the combined Markdown,
                                    tools/, templates/, README.md, requirements.txt, and MANIFEST.txt
  SHA256SUMS                        checksums for the PDF and zip
  RELEASE_NOTES.md                  summary used as the GitHub release body

Only files tracked by git go into the zip, so gitignored local files (filled-in audit
configs, STIX downloads, virtualenvs) can never ship in a release.
"""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"
INCLUDE_TREES = ["tools", "templates"]
INCLUDE_FILES = ["README.md", "requirements.txt"]
EXCLUDE = re.compile(r"(^|/)(__pycache__|\.pytest_cache)(/|$)|\.py[cod]$")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def tracked(paths):
    files = [f for f in git("ls-files", "-z", "--", *paths).split("\0") if f]
    return sorted(f for f in files if not EXCLUDE.search(f))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def summary():
    check = subprocess.run([sys.executable, "tools/check_playbook.py"], cwd=ROOT, capture_output=True, text=True)
    first = check.stdout.splitlines()[0] if check.stdout else ""
    cache = json.loads((ROOT / "tools/attack/techniques.json").read_text(encoding="utf-8"))
    return first, cache.get("version", {})


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--version", required=True, help="release tag, e.g. v1.2.0")
    ap.add_argument("--notes", default="", help="extra text for the top of the release notes")
    args = ap.parse_args()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", args.version):
        sys.exit(f"version must look like v1.2.3, got {args.version!r}")

    version, today = args.version, datetime.date.today().isoformat()
    name = f"open-defense-playbook-{version}"
    DIST.mkdir(exist_ok=True)
    for old in DIST.iterdir():
        old.unlink()

    pdf = DIST / f"{name}.pdf"
    subprocess.run([sys.executable, "tools/build_playbook.py", "--format", "pdf", "--version", version,
                    "--date", today, "--output", str(pdf)], cwd=ROOT, check=True)
    combined_md = pdf.with_suffix(".md")

    files = tracked(INCLUDE_TREES + INCLUDE_FILES)
    commit = git("rev-parse", "HEAD").strip()
    manifest = [f"{name}", f"commit {commit}", f"built {today}", ""]
    zip_path = DIST / f"{name}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.write(pdf, f"{name}/{pdf.name}")
        zf.write(combined_md, f"{name}/open-defense-playbook.md")
        manifest += [f"{sha256(pdf)}  {pdf.name}", f"{sha256(combined_md)}  open-defense-playbook.md"]
        for rel in files:
            src = ROOT / rel
            zf.write(src, f"{name}/{rel}")
            manifest.append(f"{sha256(src)}  {rel}")
        zf.writestr(f"{name}/MANIFEST.txt", "\n".join(manifest) + "\n")
    combined_md.unlink()

    (DIST / "SHA256SUMS").write_text(f"{sha256(pdf)}  {pdf.name}\n{sha256(zip_path)}  {zip_path.name}\n", encoding="utf-8")

    counts, attack = summary()
    notes = []
    if args.notes.strip():
        notes += [args.notes.strip(), ""]
    notes += [
        "## Contents",
        "",
        f"- `{pdf.name}`: the full playbook ({counts or 'playbook counts unavailable'}).",
        f"- `{zip_path.name}`: the PDF, the combined Markdown source, `tools/` (self-audit scripts, ATT&CK and "
        f"diagram generators, build and check scripts), `templates/`, and a `MANIFEST.txt` with SHA-256 for every file.",
        f"- ATT&CK mappings: Enterprise v{attack.get('enterprise', '?')}, Mobile v{attack.get('mobile', '?')}.",
        f"- Built from commit `{commit[:12]}` on {today}. Verify downloads with `sha256sum -c SHA256SUMS`.",
        "",
    ]
    (DIST / "RELEASE_NOTES.md").write_text("\n".join(notes), encoding="utf-8")

    for f in sorted(DIST.iterdir()):
        print(f"{f.stat().st_size:>10,}  {f.relative_to(ROOT)}")
    print(f"{len(files)} tracked files packaged")


if __name__ == "__main__":
    main()
