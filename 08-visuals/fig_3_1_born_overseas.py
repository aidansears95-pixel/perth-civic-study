"""Figure 3.1 - born-overseas share by sub-region (Census 2021, population-weighted by PERTH-02).
Data: final draft Section 3.4 (study-area 36.6%) and the 3.10.1-3.10.6 sub-region cards [S003]. No new data."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *

BORN_OS = {1: 38.3, 2: 30.7, 3: 38.5, 4: 33.0, 5: 43.6, 6: 32.6}   # 3.10 cards, "Born overseas (2021)"
STUDY = 36.6                                                       # Section 3.4
order = sorted(BORN_OS, key=BORN_OS.get)                           # lowest at bottom, highest at top

fig, ax = plt.subplots(figsize=(8.6, 4.9))
for i, k in enumerate(order):
    fc, a, h = SUB_STYLE[k]
    ax.barh(i, BORN_OS[k], color=fc, alpha=a, hatch=h, edgecolor=TEXT, lw=0.8, height=0.62)
    ax.barh(i, BORN_OS[k], color="none", edgecolor=TEXT, lw=0.8, height=0.62)
    ax.text(BORN_OS[k] + 0.6, i, f"{BORN_OS[k]:.1f}%", va="center", fontsize=10)
ax.set_yticks(range(6), [f"{k}  {SUBREGIONS[k]}" for k in order])
ax.axvline(STUDY, **LINES["indirect"])
ax.text(STUDY + 0.3, 5.55, f"29-council study area {STUDY}%", fontsize=8.5, color=CAPTION, va="bottom")
ax.set_xlim(0, 50); ax.set_ylim(-0.6, 6.1)
ax.set_xlabel("Residents born overseas, Census 2021 (% of residents)")
ax.xaxis.grid(True, color=RULE, lw=0.6); ax.set_axisbelow(True)
ax.set_title("Born-overseas share ranges from 30.7% (Western suburbs) to 43.6% (South-eastern suburbs)", loc="left", fontsize=11)
plt.tight_layout(rect=(0, 0.13, 1, 1))
caption(fig, "Figure 3.1.", "Residents born overseas by sub-region, Census 2021, population-weighted from ABS LGA data by PERTH-02.\nDashed line: 29-council study area (36.6%). Bar fills and hatching match Figure 2.1. Census 2021 figures stand until the June 2027 release.",
        "ABS Census 2021 by LGA [S003]; Section 3.4 and sub-region cards 3.10.1–3.10.6. KQ1, KQ6, KQ8.", y=0.015)
save_all(fig, "fig-3-1-born-overseas")
