"""Figure H.1 - KQ coverage audit (Appendix H, compiler methodology): number of numbered subsections in Sections 3-8
that carry each KQ tag. This was Figure 2.2 in round 2; in round 3 Figure 2.2 became a reader's guide
(fig_2_2_kq_guide.py) and this audit view moved to Appendix H. Counted at run time by kq_common.py. No new data.
Drawn at the A4 text width (7.0 in): font sizes are printed sizes."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *
from kq_common import *

M, N, _ = count()
print(dict(zip(SECS, N))); print(M)
share = M / N[:, None]
W = PRINT_WIDTH_IN
fig, ax = plt.subplots(figsize=(W, 4.4))
for r in range(6):
    for c in range(9):
        s = share[r, c]
        ax.add_patch(plt.Rectangle((c, 5 - r), 1, 1, fc=TEXT, alpha=0.08 + 0.72 * s, ec=BG, lw=1.5))
        ax.text(c + 0.5, 5 - r + 0.5, f"{M[r, c]}/{N[r]}" if M[r, c] else "–", ha="center", va="center", fontsize=7,
                color=BG if s >= 0.5 else TEXT, fontweight="bold" if s >= 0.5 else "normal")
tot = (M > 0).sum(0)
for c in range(9):
    ax.text(c + 0.5, -0.35, f"{tot[c]} of 6", ha="center", va="center", fontsize=6.6, color=CAPTION)
ax.text(-0.1, -0.35, "Sections tagging the KQ", ha="right", va="center", fontsize=6.6, color=CAPTION)
ax.set_xlim(0, 9); ax.set_ylim(-0.7, 6); ax.set_xticks(np.arange(9) + 0.5, [f"KQ{k}" for k in range(1, 10)], fontsize=7.2)
ax.xaxis.tick_top(); ax.set_yticks(np.arange(6) + 0.5, [f"{NAMES[s]} ({n})" for s, n in zip(SECS, N)][::-1], fontsize=7.2)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
plt.tight_layout(rect=(0, 0.25, 1, 0.93))
fig.text(0.02, 0.985, "Audit: each Key Question is tagged in five of the six evidence sections; only Section 8 tags all nine",
         fontsize=8.6, va="top")
fig.text(0.02, 0.235, wrap_to("Cell: subsections tagged with the KQ / numbered subsections in the section (in brackets). Darker = larger "
         "share. A tag means the subsection is marked as answering the question; it is not a measure of depth.", 6.4, W - 0.3),
         fontsize=6.4, color=CAPTION, va="top")
fig.text(0.02, 0.15, wrap_to("Figure H.1.  Key Question coverage audit by evidence section, Sections 3–8 (as at 16 November 2026; "
         "Section 7 as updated 16 November 2026, fix round 1). Counted by PERTH-08 from the KQ tags in the text. Key Questions as "
         "approved 15 November 2026 (Section 2.1). For the reader's version see Figure 2.2. KQ1–KQ9.", 7.4, W - 0.3),
         fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: this study: KQ tags in Sections 3–8 of the cleared draft (final/…-2026-11-16.md) and Section 7 "
         "(05-left-landscape, PR #8). No external source.", 6.4, W - 0.3), fontsize=6.4, color=CAPTION, va="bottom")
save_all(fig, "fig-h-1-kq-coverage-audit")
