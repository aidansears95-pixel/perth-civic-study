"""Shared bar style for Figures 6.3 and 7.2 (funding), so both sides are drawn the same way.
Labels print figures exactly as written in the text (rounding and as-at dates kept); bar lengths use those values.
Neutral fills only: no ▲ ● ◐ marks.

Round 3 (21 Nov 2026): drawn at the A4 text width (7.0 in) so font sizes are printed sizes; panels stacked; the
amount label sits above each bar (so long bars never push it off the panel); every fill has one meaning, and each
panel carries its own key listing only the fills it uses."""
from classic_formal import *
import matplotlib.pyplot as plt, matplotlib as mpl
from matplotlib.patches import Patch
mpl.rcParams["text.parse_math"] = False  # '$' amounts are literal text

STYLE = {  # key: (face, hatch, key label); distinct in greyscale by lightness and hatching
    "total":      ("#A39C92", None,   "Amount as stated (not split)"),
    "gov":        (TEXT,      None,   "Government share, as stated"),
    "don":        ("#C9C1B5", "////", "Donations, as stated"),
    "rest":       (BG,        "....", "Remainder, other or not split (not printed)"),
    "gift_small": ("#C9C1B5", "////", "Gifts of $2,600 or less"),
    "gift_large": (TEXT,      None,   "Gifts over $2,600"),
    "other_inc":  (RULE,      "xx",   "Other income"),
    "balance":    ("#C9C1B5", "////", "Derived balance (6.10 lists it as '(balance)')"),
    "derived":    (BG,        "....", "Derived remainder (total less itemised)"),
    "national":   (BG,        "\\\\\\\\", "National or not WA-split: not a WA or Greater Perth figure"),
}
FS = dict(title=8.8, panel=7.8, row=7.0, amount=6.4, tick=6.8, key=6.4, note=6.2, cap=7.4)
ROW_IN = 0.30  # height of one bar row, inches

def panel(ax, rows, xmax, title, xlabel, keys, unit=1e6, key_loc=(0.62, 0.05)):
    """rows: (label, [(value, style key)], amount text) top to bottom. The amount text sits above its bar."""
    n = len(rows)
    for i, (lab, segs, txt) in enumerate(rows):
        y = n - 1 - i; left = 0
        for v, k in segs:
            fc, h, _ = STYLE[k]
            ax.barh(y - 0.14, v / unit, left=left / unit, height=0.42, color=fc, hatch=h, ec=TEXT, lw=0.5)
            left += v
        ax.text(0, y + 0.13, txt, va="bottom", ha="left", fontsize=FS["amount"])
    ax.set_yticks([y - 0.14 for y in range(n)][::-1], [r[0] for r in rows], fontsize=FS["row"])
    ax.set_xlim(0, xmax); ax.set_ylim(-0.6, n - 0.25)
    ax.xaxis.grid(True, color=RULE, lw=0.5); ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", labelsize=FS["tick"]); ax.spines["left"].set_visible(False)
    ax.set_xlabel(xlabel, fontsize=FS["tick"]); ax.set_title(title, loc="left", fontsize=FS["panel"], pad=4)
    if keys:
        ax.legend(handles=[Patch(fc=STYLE[k][0], hatch=STYLE[k][1], ec=TEXT, lw=0.5, label=STYLE[k][2]) for k in keys],
                  loc="lower left", bbox_to_anchor=key_loc, frameon=True, framealpha=0.92, facecolor=BG, edgecolor=RULE,
                  fontsize=FS["key"], handlelength=1.6, borderpad=0.5, labelspacing=0.4)

def funding_figure(stem, title, panels, cap, src):
    """panels: list of dicts for panel(); stacked top to bottom, heights in proportion to their rows."""
    tw = PRINT_WIDTH_IN - 0.25
    cap = wrap_to(cap, FS["cap"], tw); src = wrap_to(src, FS["note"], tw); title = wrap_to(title, FS["title"], tw)
    lh = lambda t, fs: (t.count("\n") + 1) * fs * 1.22 / 72
    hs = [len(p["rows"]) * ROW_IN + 0.15 for p in panels]
    top_h = lh(title, FS["title"]) + 0.2; gap = 0.62; bot = lh(cap, FS["cap"]) + lh(src, FS["note"]) + 0.22
    H = top_h + sum(hs) + gap * len(panels) + bot
    fig = plt.figure(figsize=(PRINT_WIDTH_IN, H))
    fig.text(0.02, 1 - 0.08 / H, title, fontsize=FS["title"], va="top")
    y = H - top_h; axes = []
    for p, h in zip(panels, hs):
        y -= h + 0.08
        ax = fig.add_axes([0.30, y / H, 0.66, h / H]); axes.append(ax)
        panel(ax, **p); y -= gap - 0.08
    fig.text(0.02, (bot - 0.08) / H, cap, fontsize=FS["cap"], style="italic", color=CAPTION, va="top")
    fig.text(0.02, 0.06 / H, src, fontsize=FS["note"], color=CAPTION, va="bottom")
    save_all(fig, stem)
    return fig, axes
