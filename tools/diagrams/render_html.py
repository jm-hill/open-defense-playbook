#!/usr/bin/env python3
"""Render the HTML/SVG diagram sources in this directory to docs/assets/images/<name>.png.

The sources follow the diagram-design conventions (one self-contained HTML file with an
inline SVG, no external requests). Their font stacks name IBM Plex Sans and IBM Plex Mono;
this script injects @font-face rules for the copies in tools/release/fonts at render time,
so the PNGs use the same faces as the PDF without the sources loading any file.

Needs Playwright with Chromium:
    pip install playwright && python -m playwright install chromium
Usage: python3 render_html.py [file.html ...]   (default: every *.html here)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "release" / "fonts"
OUT = HERE.parent.parent / "docs" / "assets" / "images"
FACES = [
    ("IBM Plex Sans", 400, "normal", "IBMPlexSans-Regular.woff2"),
    ("IBM Plex Sans", 400, "italic", "IBMPlexSans-Italic.woff2"),
    ("IBM Plex Sans", 600, "normal", "IBMPlexSans-SemiBold.woff2"),
    ("IBM Plex Mono", 400, "normal", "IBMPlexMono-Regular.woff2"),
    ("IBM Plex Mono", 500, "normal", "IBMPlexMono-Medium.woff2"),
]
FONT_CSS = "\n".join(
    f"@font-face {{ font-family: '{fam}'; font-weight: {w}; font-style: {st}; "
    f"src: url('{(FONTS / f).as_uri()}') format('woff2'); }}"
    for fam, w, st, f in FACES
)


def render(page, src: Path) -> Path:
    page.goto(src.as_uri(), wait_until="load")
    page.add_style_tag(content=FONT_CSS)
    page.evaluate("document.fonts.ready")
    page.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
    svg = page.locator("svg").first
    # draw at the viewBox size: 1 SVG unit = 1 CSS px, 2 device px in the PNG
    svg.evaluate("s => { const w = s.viewBox.baseVal.width; s.style.width = w + 'px'; s.style.minWidth = w + 'px'; }")
    out = OUT / (src.stem + ".png")
    svg.screenshot(path=str(out))
    return out


def main() -> int:
    files = [Path(a).resolve() for a in sys.argv[1:]] or sorted(HERE.glob("*.html"))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(device_scale_factor=2, viewport={"width": 2400, "height": 1600})
        for f in files:
            print("rendered", render(page, f).relative_to(HERE.parent.parent))
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
