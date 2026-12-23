"""Render the Section 14.2 KPI dashboard mockup. All values are illustrative."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge

OUT = Path(__file__).resolve().parents[2] / "docs/assets/images/kpi-dashboard.png"
BG, INK, MUTED = "#F7F9FB", "#1F2D3D", "#5B6B7A"
BLUE, GREEN, AMBER, RED, GREY = "#4A6FA5", "#3E8E5E", "#C98A2B", "#B5524A", "#C9D2DB"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK,
                     "axes.edgecolor": GREY, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED})

fig = plt.figure(figsize=(14, 9), facecolor=BG)
fig.text(0.04, 0.95, "Security Metrics: Quarterly View", fontsize=22, weight="bold")
fig.text(0.04, 0.915, "Mockup with illustrative values. Targets from Section 14.", fontsize=12, color=MUTED)

# KPI tiles: (label, value, target text, met?)
tiles = [("Median MTTD (High/Crit)", "16 h", "target < 24 h", True),
         ("Median MTTC (Critical)", "5.5 h", "target < 4 h", False),
         ("Median MTTR", "2.1 days", "target: within RTO", True),
         ("Lessons-learned actions closed", "78%", "target 80% in 90 days", False)]
for i, (lab, val, tgt, ok) in enumerate(tiles):
    ax = fig.add_axes([0.04 + i * 0.235, 0.68, 0.215, 0.19]); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06",
                                transform=ax.transAxes, fc="white", ec=GREY, lw=1.2))
    ax.add_patch(FancyBboxPatch((0, 0), 0.03, 1, boxstyle="square,pad=0", transform=ax.transAxes,
                                fc=GREEN if ok else AMBER, ec="none"))
    ax.text(0.09, 0.78, lab, fontsize=12, color=MUTED, transform=ax.transAxes)
    ax.text(0.09, 0.38, val, fontsize=30, weight="bold", transform=ax.transAxes)
    ax.text(0.09, 0.12, ("On target  |  " if ok else "Off target  |  ") + tgt, fontsize=10.5,
            color=GREEN if ok else AMBER, transform=ax.transAxes)

# Patch SLA compliance
ax = fig.add_axes([0.06, 0.1, 0.27, 0.46], facecolor="white")
cats, vals, tg = ["KEV /\nCritical", "High", "Medium"], [92, 91, 84], [95, 90, None]
bars = ax.bar(cats, vals, color=[AMBER, GREEN, BLUE], width=0.55)
for x, t in enumerate(tg):
    if t is None: continue
    ax.hlines(t, x - 0.35, x + 0.35, colors=INK, linestyles="--", lw=1.5)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v - 6, f"{v}%", ha="center", fontsize=12, color="white", weight="bold")
ax.set_ylim(0, 105); ax.set_title("Patch SLA compliance (dashed = target)\nMedium: tracked, no compliance target", loc="left", fontsize=13, pad=10)
ax.spines[["top", "right"]].set_visible(False)

# Incidents by severity trend
ax = fig.add_axes([0.39, 0.1, 0.3, 0.46], facecolor="white")
q = ["Q1", "Q2", "Q3", "Q4"]
data = {"Low": [14, 11, 13, 9], "Medium": [6, 7, 4, 5], "High": [2, 1, 2, 1], "Critical": [0, 1, 0, 0]}
bottom = [0] * 4
for (k, v), c in zip(data.items(), [GREY, BLUE, AMBER, RED]):
    ax.bar(q, v, bottom=bottom, color=c, label=k, width=0.55)
    bottom = [a + b for a, b in zip(bottom, v)]
ax.set_ylim(0, 25)
ax.set_title("Incidents by severity", loc="left", fontsize=13, pad=10)
ax.legend(frameon=False, fontsize=10, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.07))
ax.spines[["top", "right"]].set_visible(False)

# Exercise coverage gauge
ax = fig.add_axes([0.74, 0.1, 0.22, 0.46]); ax.set_aspect("equal"); ax.axis("off")
pct = 0.65
ax.add_patch(Wedge((0.5, 0.45), 0.42, 0, 180, width=0.12, fc=GREY))
ax.add_patch(Wedge((0.5, 0.45), 0.42, 180 - 180 * pct, 180, width=0.12, fc=BLUE))
ax.text(0.5, 0.5, f"{int(pct*100)}%", ha="center", fontsize=28, weight="bold")
ax.text(0.5, 0.36, "of plays exercised\nin the 2-year cycle", ha="center", fontsize=11, color=MUTED)
ax.text(0.5, 0.12, "Annual plays done: Ransomware, BEC\nPending: Large-Scale Compromise", ha="center", fontsize=10.5)
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.set_title("Playbook exercise coverage", loc="left", fontsize=13)

fig.savefig(OUT, dpi=110, facecolor=BG)
print(f"rendered {OUT}")
