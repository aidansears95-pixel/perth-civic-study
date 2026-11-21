"""Figure 8.1 - timeline of the top-five start-here actions (SH-01 to SH-05) plus the time-critical SH-06.
Data: final draft Section 8.9.3 Table 8.9b (rank, score, first-step dates) and Appendix J tables J.1 and J.2
(windows and milestones). Bushfire season Dec 2026 - Mar 2027 (3.8, 6.11). No new data."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
from datetime import date as D
from classic_formal import *

START = D(2026, 11, 16)
# (row label, [(start, end, text)], [(date, marker text)])  -- J.1 'by' items run from plan start 16 Nov 2026
ROWS = [
 ("1  SH-01 “Bring a mate” session (30)", [(START, D(2027,1,31), "agree host † and date"), (D(2027,2,1), D(2027,2,28), "first session")], []),
 ("2  SH-02 Offer service, not a platform (30)", [(START, D(2026,12,15), "one offer per member")], []),
 ("3  SH-03 “How to stand for council” sessions (29)", [(START, D(2027,1,31), "list 2025 uncontested; book room"),
     (D(2027,3,1), D(2027,3,31), "Western"), (D(2027,4,1), D(2027,4,30), "Canning, Armadale"), (D(2027,5,1), D(2027,5,31), "Mundaring, Fremantle")],
     [(D(2027,7,31), "all sessions done (target 6 of 10)")]),
 ("4  SH-04 Incorporate a local association (29)", [(START, D(2027,2,14), "six voting members"), (D(2027,2,15), D(2027,3,31), "lodge; first association")],
     [(D(2027,6,30), "three associations")]),
 ("5  SH-05 Safety walk and sourced note (29)", [(START, D(2026,12,11), "request council safety plans")], []),
 ("6  SH-06 LG reform bill briefing (29)", [(START, D(2026,12,4), "draft"), (D(2026,12,5), D(2026,12,18), "send letters")], []),
]
fig, ax = plt.subplots(figsize=(12.5, 5.9))
ax.axvspan(D(2026,12,1), D(2027,3,31), color=RULE, alpha=0.45, hatch="..", lw=0, zorder=0)
ax.text(D(2027,1,7), -0.62, "Bushfire season, Dec 2026 – Mar 2027", ha="center", fontsize=8.5, color=CAPTION, style="italic")
for d, lab in [(D(2027,2,14), "90-day review"), (D(2027,3,31), "review 1"), (D(2027,6,30), "review 2"), (D(2027,9,30), "review 3")]:
    ax.axvline(d, **LINES["indirect"], zorder=1); ax.text(d, -0.9, lab, ha="center", fontsize=7.8, color=CAPTION)
ax.axvline(D(2027,10,16), color=TEXT, lw=1.4, zorder=1)
ax.text(D(2027,10,14), len(ROWS) - 0.35, "16 Oct 2027\ncouncil elections", ha="right", fontsize=8.5, va="center")
for i, (lab, spans, ms) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    sh06 = "SH-06" in lab
    col = PRIORITY if sh06 else TEXT
    for s, e, t in spans:
        ax.barh(y, (e - s).days, left=s, height=0.5, color=col if sh06 else CAPTION, alpha=0.85 if sh06 else 0.55,
                hatch="" if sh06 else "", edgecolor=TEXT, lw=0.6, zorder=2)
        ax.text(e, y, MARKS["priority"] if sh06 else "◆", color=col, fontsize=9, va="center", ha="center", zorder=3, **SYM)
        below = t.startswith("Canning")  # issue #6: alternate SH-03 labels above/below so they never touch
        ax.text(s + (e - s) / 2, y - 0.4 if below else y + 0.38, t, ha="center", va="top" if below else "baseline", fontsize=7.6, color=TEXT,
                bbox=dict(boxstyle="square,pad=0.1", fc=BG, ec="none"), zorder=4)
    for d, t in ms:
        ax.text(d, y, "◆", color=TEXT, fontsize=10, va="center", ha="center", zorder=3, **SYM)
        ax.text(d + (D(2027,1,9) - D(2027,1,1)), y, t, fontsize=7.8, va="center")
ax.set_yticks(range(len(ROWS)), [r[0] for r in ROWS][::-1], fontsize=9)
for t in ax.get_yticklabels():
    if "SH-06" in t.get_text(): t.set_color(PRIORITY); t.set_fontweight("bold")
ax.set_xlim(D(2026,11,10), D(2027,10,31)); ax.set_ylim(-1.1, len(ROWS) - 0.05)
ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
ax.tick_params(axis="x", labelsize=8.5); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_title("Most top-five first steps fall before the 90-day review; SH-06 must be done by 18 Dec 2026 regardless of rank", loc="left")
fig.text(0.04, 0.155, "◆", fontsize=9, **SYM); fig.text(0.055, 0.155, "deadline or milestone (Table 8.9b; Appendix J)", fontsize=8.6)
fig.text(0.34, 0.155, MARKS["priority"], color=PRIORITY, fontsize=9, **SYM); fig.text(0.355, 0.155, "SH-06, time-critical (burgundy, outside the top five)", fontsize=8.6)
fig.text(0.64, 0.155, "Bars from plan start, 16 Nov 2026, to the stated deadline. Label: rank, ID (score /35).", fontsize=8.6, color=CAPTION)
plt.tight_layout(rect=(0, 0.18, 1, 1))
caption(fig, "Figure 8.1.", "Timeline of the top-five start-here actions (SH-01 to SH-05) and SH-06, as at 16 November 2026 (AWST). Windows and milestones from Appendix J; ranks and scores from Table 8.9b.\nSH-05 has no dated step after the request for safety plans. † service-only host (Section 5.8). Every action is lawful public civic activity; none targets any group.",
        "Section 8.9.3 Table 8.9b; Appendix J (J.1, J.2) [S021][S167][S003][S236][S009][S221][S222][S180][S237][S010][S175]. KQ9, KQ3, KQ4, KQ7.", y=0.012)
save_all(fig, "fig-8-1-start-here-timeline")
