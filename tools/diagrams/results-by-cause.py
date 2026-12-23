"""Render the Findings & Reporting example chart: scan results grouped by cause. Values are an example."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[2] / "docs/assets/images/results-by-cause.png"
BG, INK, MUTED = "#F7F9FB", "#1F2D3D", "#5B6B7A"
BLUE, GREY = "#4A6FA5", "#C9D2DB"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})

rows = [  # (cause in plain words, result count, time to fix)
    ("One account setting", 27, "one afternoon"),
    ("Software updates", 6, "one week"),
    ("Configuration changes", 3, "one month"),
    ("Upgrade and encryption projects", 3, "two months"),
]
fig, ax = plt.subplots(figsize=(10, 4.2), facecolor=BG)
ax.set_facecolor(BG)
labels = [r[0] for r in rows][::-1]
counts = [r[1] for r in rows][::-1]
colors = [GREY] * (len(rows) - 1) + [BLUE]
bars = ax.barh(labels, counts, color=colors, height=0.6)
for bar, (_, n, t) in zip(bars, rows[::-1]):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
            f"{n} results, {t}", va="center", fontsize=12, color=INK)
ax.set_xlim(0, 40)
ax.tick_params(axis="y", labelsize=12, length=0)
ax.set_xticks([])
for side in ("top", "right", "bottom", "left"):
    ax.spines[side].set_visible(False)
fig.text(0.02, 0.92, "One setting fixes most of the problem", fontsize=17, weight="bold")
fig.text(0.02, 0.85, "Example: 39 scan results on one server, grouped by cause", fontsize=11, color=MUTED)
fig.subplots_adjust(left=0.3, right=0.97, top=0.78, bottom=0.05)
fig.savefig(OUT, dpi=150, facecolor=BG)
print(f"rendered {OUT}")
