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

fig, ax = plt.subplots(figsize=(10.5, 7.6))
for i, (seat, lvl, win, tcp, gap, sub, note) in enumerate(rows):
    m = tcp - 50
    close = m <= BAND
    col, mk = (PRIORITY, MARKS["priority"]) if close else (MEDIUM, MARKS["medium"])
    ax.barh(i, m, color=col, alpha=0.9 if close else 0.75, hatch="" if lvl == "State" else "///",
            edgecolor=TEXT, lw=0.7, height=0.66)
    ax.text(m + 0.08, i, mk, va="center", fontsize=10, color=col, **SYM)
    lab = f"{win} {tcp:.2f}% · {gap} votes · sub-region {sub}" + (f" · {note}" if note else "")
    ax.text(m + 0.33, i, lab, va="center", fontsize=8.6)
ax.set_yticks(range(len(rows)), [f"{r[0]} ({'S' if r[1]=='State' else 'F'})" for r in rows])
ax.axvline(BAND, **LINES["indirect"])
ax.text(BAND + 0.05, len(rows) - 0.35, "3.5-point band", fontsize=8.5, color=CAPTION, va="bottom")
ax.set_xlim(0, 12.5); ax.set_ylim(-0.6, len(rows) + 0.2)
ax.set_xlabel("2CP margin, percentage points (winner's two-candidate-preferred % minus 50)")
ax.xaxis.grid(True, color=RULE, lw=0.6); ax.set_axisbelow(True)
ax.set_title("Eleven of the 15 Appendix B seats sit within 3.5 points; Kalamunda (82 votes) is closest", loc="left")
from matplotlib.patches import Rectangle
LEG = [(PRIORITY, 0.9, "", MARKS["priority"], "within the 3.5-point band"),
       (MEDIUM, 0.75, "", MARKS["medium"], "outside the band"),
       (BG, 1, "", "", "State district (S), 2025; Secret Harbour by-election 2026"),
       (BG, 1, "///", "", "Federal division (F), 2025")]
for n, (fc, a, h, mk, lab) in enumerate(LEG):   # manual legend: symbols in DejaVu Sans, text in serif
    y = 0.42 - n * 0.055
    ax.add_patch(Rectangle((0.66, y), 0.03, 0.03, transform=ax.transAxes, fc=fc, alpha=a, hatch=h, ec=TEXT, lw=0.7))
    if mk: ax.text(0.697, y + 0.015, mk, transform=ax.transAxes, va="center", color=fc, fontsize=10, **SYM)
    ax.text(0.72, y + 0.015, lab, transform=ax.transAxes, va="center", fontsize=8.6)
plt.tight_layout(rect=(0, 0.14, 1, 1))
caption(fig, "Figure B.0.", "The 15 Appendix B seats (ten state districts, five federal divisions) ranked by two-candidate-preferred margin. Seat names (S) state, (F) federal.\nSecret Harbour, Bullwinkel and Canning are only partly in scope; vote counts for Secret Harbour are unverified (percentages verified).\nListed because members have reason to respond, not as targets. Margins computed from rounded 2CP %, so may differ by 0.01 from WAEC (e.g. Fremantle 0.85 v 0.84).",
        "WAEC 2025 State Election results [S004]; WAEC Secret Harbour by-election [S005]; AEC 2025 federal results [S008]; Appendix B Table B.0. KQ2.", y=0.012)
save_all(fig, "fig-b-0-seats-2cp-margin")
