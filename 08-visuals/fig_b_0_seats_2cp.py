"""Figure B.0 - the 15 Appendix B seats ranked by 2CP margin (winner's 2CP % minus 50).
Data: final draft Appendix B, Table B.0 (2CP winner %, vote gap, sub-regions, scope) and profiles B.1-B.15
[S004] state 2025, [S005] Secret Harbour by-election 2026, [S008] federal 2025. No new data."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from classic_formal import *

# (seat, level, winner, 2CP %, vote gap, sub-region(s), note)  -- Table B.0 verbatim
SEATS = [
 ("Kalamunda", "State", "LIB", 50.15, "82", "4", ""),
 ("Fremantle", "State", "ALP v IND", 50.85, "424", "6", ""),
 ("Churchlands", "State", "LIB", 51.14, "636", "2, 3", ""),
 ("South Perth", "State", "ALP", 51.59, "824", "1", ""),
 ("Nedlands", "State", "LIB", 52.72, "1,531", "2, 1", "member Independent since 25 Jun 2026"),
 ("Bateman", "State", "ALP", 53.30, "1,819", "6", ""),
 ("Kingsley", "State", "ALP", 53.46, "1,914", "3", ""),
 ("Forrestfield", "State", "ALP", 54.10, "2,228", "4", ""),
 ("Riverton", "State", "ALP", 54.23, "2,350", "5, 6", ""),
 ("Secret Harbour", "State", "ON", 57.19, "3,987 (unverified)", "6", "by-election 2026; part in scope"),
 ("Bullwinkel", "Federal", "ALP", 50.51, "1,066", "4 (5)", "part in scope"),
 ("Fremantle", "Federal", "ALP v IND", 50.69, "1,400", "6", ""),
 ("Moore", "Federal", "ALP", 52.89, "6,167", "3", ""),
 ("Curtin", "Federal", "IND", 53.27, "6,888", "2, 1, 3", ""),
 ("Canning", "Federal", "LIB", 56.55, "13,187", "6", "part in scope"),
]
BAND = 3.5  # the 3.5-point band used for the closest seats (Section 2.3; Appendix B)
rows = sorted(SEATS, key=lambda r: r[3])[::-1]   # widest at bottom, closest at top
# Round 3 (21 Nov 2026): neutral greys instead of the burgundy priority tone and the ▲ ◐ marks, so the chart reads as
# closeness of the result only (Appendix B lists seats "because members have reason to respond, not as targets").
# Drawn at the A4 text width (7.0 in): font sizes are printed sizes.
INSIDE, OUTSIDE = "#7A746C", "#D3CCC1"

fig, ax = plt.subplots(figsize=(PRINT_WIDTH_IN, 6.3))
box = dict(boxstyle="round,pad=0.12", fc=BG, ec="none")
for i, (seat, lvl, win, tcp, gap, sub, note) in enumerate(rows):
    m = tcp - 50; close = m <= BAND
    ax.barh(i, m, color=INSIDE if close else OUTSIDE, hatch="" if lvl == "State" else "////",
            edgecolor=TEXT, lw=0.5, height=0.64)
    lab = f"{win} {tcp:.2f}% · {gap} votes · sub-region {sub}"
    ax.text(m + 0.12, i + (0.17 if note else 0), lab, va="center", fontsize=6.6, zorder=4, bbox=box)
    if note: ax.text(m + 0.12, i - 0.24, note, va="center", fontsize=6.2, style="italic", color=CAPTION, zorder=4, bbox=box)
ax.set_yticks(range(len(rows)), [f"{r[0]} ({'S' if r[1]=='State' else 'F'})" for r in rows], fontsize=7.2)
ax.tick_params(axis="x", labelsize=7.2)
ax.axvline(BAND, color=CAPTION, lw=0.8, ls=(0, (3, 2)), zorder=1)   # labels sit on a cream backing above it
ax.text(BAND, len(rows) - 0.25, "3.5-point band", fontsize=6.8, color=CAPTION, va="bottom", ha="center", bbox=box)
ax.set_xlim(0, 12.5); ax.set_ylim(-0.6, len(rows) + 0.3)
ax.set_xlabel("2CP margin, percentage points (winner's two-candidate-preferred % minus 50)", fontsize=7.4)
ax.xaxis.grid(True, color=RULE, lw=0.5); ax.set_axisbelow(True)
ax.set_title("Eleven of the 15 Appendix B seats sit within 3.5 points; Kalamunda (82 votes) is closest",
             loc="left", fontsize=8.8)
from matplotlib.patches import Rectangle
LEG = [(INSIDE, "", "Within the 3.5-point band (darker)"), (OUTSIDE, "", "Outside the band (lighter)"),
       (BG, "", "State district (S), 2025; Secret Harbour by-election 2026"), (BG, "////", "Federal division (F), 2025")]
for n, (fc, h, lab) in enumerate(LEG):
    y = 0.93 - n * 0.055
    ax.add_patch(Rectangle((0.64, y), 0.032, 0.035, transform=ax.transAxes, fc=fc, hatch=h, ec=TEXT, lw=0.5))
    ax.text(0.685, y + 0.017, lab, transform=ax.transAxes, va="center", fontsize=6.8)
plt.tight_layout(rect=(0, 0.13, 1, 1))
cap = wrap_to("Figure B.0.  The 15 Appendix B seats (ten state districts, five federal divisions) ranked by two-candidate-preferred "
              "margin. Seat names (S) state, (F) federal. Secret Harbour, Bullwinkel and Canning are only partly in scope; vote counts "
              "for Secret Harbour are unverified (percentages verified). Listed because members have reason to respond, not as targets. "
              "Shading shows only whether a margin is inside the band. Margins computed from rounded 2CP %, so may differ by 0.01 from "
              "WAEC (e.g. Fremantle 0.85 v 0.84).", 7.4, PRINT_WIDTH_IN - 0.3)
fig.text(0.02, 0.125, cap, fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: WAEC 2025 State Election results [S004]; WAEC Secret Harbour by-election [S005]; AEC 2025 federal "
         "results [S008]; Appendix B Table B.0. KQ2.", 6.6, PRINT_WIDTH_IN - 0.3), fontsize=6.6, color=CAPTION, va="bottom")
save_all(fig, "fig-b-0-seats-2cp-margin")
