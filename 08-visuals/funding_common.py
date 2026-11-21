"""Shared bar style for Figures 6.3 and 7.2 (funding), so both sides are drawn the same way.
Labels print figures exactly as written in the text (rounding and as-at dates kept); bar lengths use those values.
Neutral fills only: no ▲ ● ◐ marks."""
from classic_formal import *
import matplotlib.pyplot as plt, matplotlib as mpl
mpl.rcParams["text.parse_math"] = False  # '$' amounts are literal text
FILLS = [  # (face, alpha, hatch) for stacked segments; distinct in greyscale through hatching
    (TEXT, 0.80, ""), (CAPTION, 0.45, "////"), (BG, 1, "...."), (RULE, 1, "xx")]
NATIONAL = dict(fc=BG, hatch="\\\\\\\\", ec=TEXT)

def hbars(ax, rows, xmax, unit=1e6, fs=8.2):
    """rows: (label, [(value, segment_index)], text, national?) top to bottom."""
    for i, (lab, segs, txt, nat) in enumerate(rows):
        y = len(rows) - 1 - i; left = 0
        for v, k in segs:
            if nat: ax.barh(y, v / unit, left=left / unit, height=0.62, lw=0.7, **NATIONAL)
            else:
                fc, a, h = FILLS[k]; ax.barh(y, v / unit, left=left / unit, height=0.62, color=fc, alpha=a, hatch=h, ec=TEXT, lw=0.7)
            left += v
        ax.text(left / unit + xmax * 0.012, y, txt, va="center", fontsize=fs)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows][::-1], fontsize=8.6)
    ax.set_xlim(0, xmax); ax.set_ylim(-0.6, len(rows) - 0.4); ax.xaxis.grid(True, color=RULE, lw=0.6); ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
