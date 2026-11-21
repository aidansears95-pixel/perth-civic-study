"""Figure 2.2 - reader's guide: where to find the answer to each Key Question (round 3, 21 Nov 2026).
Rows are the nine Key Questions (short forms of the Section 2.1 wording); columns are Sections 3-8. A cell shows how many
of the section's numbered subsections carry the KQ tag; darker = larger share. In each row a ring marks the evidence
section(s), 3-7, with the highest share (any within 0.05 of the top share); Section 8, the plan, is shown apart.
Counted at run time by kq_common.py (the audit view of the same count is Figure H.1). No new data.
Drawn at the A4 text width (7.0 in): font sizes are printed sizes."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from classic_formal import *
from kq_common import *

M, N, _ = count()
share = M / N[:, None]
HEAD = {"3": "3 Area\nprofile", "4": "4 Civil con-\nsiderations", "5": "5 Gap\nanalysis", "6": "6 Right-side\nlandscape",
        "7": "7 Left land-\nscape", "8": "8 Engagement\nplan"}
W = PRINT_WIDTH_IN
fig = plt.figure(figsize=(W, 4.9))
ax = fig.add_axes([0.02, 0.30, 0.96, 0.58]); ax.set_axis_off()
LW, CW, GAP = 3.05, 0.56, 0.18           # label width, cell width, gap before Section 8 (inches, on a 6.72 in axis)
ax.set_xlim(0, 6.72); ax.set_ylim(9.0, -1.15)
xs = [LW + i * CW + (GAP if s == "8" else 0) for i, s in enumerate(SECS)]
for i, s in enumerate(SECS):
    ax.text(xs[i] + CW / 2, -0.25, HEAD[s] + f"\n({N[i]})", ha="center", va="bottom", fontsize=6.4, linespacing=1.05)
ax.text(xs[5] + CW + 0.06, -0.25, "", fontsize=6.4)
rings = 0
for k in range(1, 10):
    y = k - 1
    ax.text(0, y + 0.5, f"KQ{k}", fontsize=7.2, fontweight="bold", va="center")
    ax.text(0.34, y + 0.5, KQ_SHORT[k], fontsize=6.9, va="center")
    ev = share[:5, k - 1]; top = ev.max()
    for i, s in enumerate(SECS):
        sh = share[i, k - 1]; x = xs[i]
        ax.add_patch(Rectangle((x + 0.02, y + 0.06), CW - 0.04, 0.88, fc=TEXT, alpha=0.06 + 0.66 * sh, ec="none"))
        ax.text(x + CW / 2, y + 0.5, f"{M[i, k - 1]}/{N[i]}" if M[i, k - 1] else "–", ha="center", va="center", fontsize=6.6,
                color=BG if sh >= 0.5 else TEXT, fontweight="bold" if sh >= 0.5 else "normal")
        if s != "8" and sh > 0 and sh >= top - 0.05:
            ax.add_patch(FancyBboxPatch((x + 0.045, y + 0.1), CW - 0.09, 0.8, boxstyle="round,pad=0,rounding_size=0.12",
                                        fc="none", ec=TEXT, lw=1.6, zorder=5)); rings += 1
    ax.plot([0, xs[5] + CW], [y + 1, y + 1], color=RULE, lw=0.5)
ax.plot([xs[5] - GAP / 2] * 2, [-0.2, 9], color=CAPTION, lw=0.6, ls=(0, (2, 2)))
print("rings drawn:", rings)
fig.text(0.02, 0.975, "Where to find the answer to each Key Question", fontsize=9.6, va="top")
fig.text(0.02, 0.935, "Ringed: the evidence section where the largest share of subsections answers the question. "
         "Section 8, the plan, responds to every question.", fontsize=6.8, color=CAPTION, va="top")
key = wrap_to("Cell: subsections tagged with the KQ / numbered subsections in the section (bracketed in the header). Darker = larger "
              "share. Ring: highest share among Sections 3–7 (any section within 0.05 of the top share is also ringed). A tag means a "
              "subsection is marked as answering the question; it is not a measure of depth. Section 1.1 answers each question in one "
              "paragraph; Figure H.1 is the audit view of the same count.", 6.3, W - 0.3)
fig.text(0.02, 0.285, key, fontsize=6.3, color=CAPTION, va="top")
fig.text(0.02, 0.165, wrap_to("Figure 2.2.  Where to find the answer to each Key Question, Sections 3–8 (as at 16 November 2026; Section 7 "
         "as updated 16 November 2026, fix round 1). Questions shortened from Section 2.1 (approved 15 November 2026). Counted by "
         "PERTH-08 from the KQ tags in the text. KQ1–KQ9.", 7.4, W - 0.3), fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: this study: KQ tags in Sections 3–8 of the cleared draft (final/…-2026-11-16.md) and Section 7 "
         "(05-left-landscape, PR #8). No external source.", 6.4, W - 0.3), fontsize=6.4, color=CAPTION, va="bottom")
save_all(fig, "fig-2-2-kq-guide")
