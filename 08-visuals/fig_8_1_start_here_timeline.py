"""Figure 8.1 - timeline of the top-five start-here actions, as ranked in Section 8.9 Table 8.9b.
Data: 06-engagement/8.9-ranked-start-here.md Table 8.9b (rank, ID, score) parsed at run time; windows and milestones from
Appendix J tables J.1 and J.2. Bushfire season Dec 2026 - Mar 2027 (3.8, 6.11). No new data.
22 Nov 2026: fix round 1 moved SH-06 to fifth and SH-05 to sixth (8.9.4), so the figure now shows the top five by rank
(SH-01 to SH-04 and SH-06); SH-06 keeps its time-critical mark."""
import re, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
from datetime import date as D
from classic_formal import *

START = D(2026, 11, 16)
# Windows and milestones by action (Appendix J; J.1 'by' items run from plan start 16 Nov 2026)
SPANS = {
 "SH-01": ("“Bring a mate” session", [(START, D(2027,1,31), "agree host † and date"), (D(2027,2,1), D(2027,2,28), "first session")], []),
 "SH-02": ("Offer service, not a platform", [(START, D(2026,12,15), "one offer per member")], []),
 "SH-03": ("“How to stand for council” sessions", [(START, D(2027,1,31), "list 2025 uncontested; book room"),
     (D(2027,3,1), D(2027,3,31), "Western"), (D(2027,4,1), D(2027,4,30), "Canning, Armadale"), (D(2027,5,1), D(2027,5,31), "Mundaring, Fremantle")],
     [(D(2027,7,31), "all sessions done\n(target 6 of 10)")]),
 "SH-04": ("Incorporate a local association", [(START, D(2027,2,14), "six voting members"), (D(2027,2,15), D(2027,3,31), "lodge; first association")],
     [(D(2027,6,30), "three associations")]),
 "SH-05": ("Safety walk and sourced note", [(START, D(2026,12,11), "request council safety plans")], []),
 "SH-06": ("LG reform bill briefing", [(START, D(2026,12,4), "draft"), (D(2026,12,5), D(2026,12,18), "send letters")], []),
}
T = open("../06-engagement/8.9-ranked-start-here.md", encoding="utf-8").read().splitlines()
h = next(i for i, l in enumerate(T) if l.startswith("| Rank | ID | Start-here action"))
cols = [c.strip() for c in T[h].strip("|").split("|")]; RANK = []
for l in T[h + 2:]:
    if not l.startswith("|"): break
    c = [x.strip() for x in l.strip("|").split("|")]
    RANK.append((int(c[0]), c[1], int(re.sub(r"\D", "", c[cols.index("Score /35")]))))
TOP = sorted(RANK)[:5]
assert [r[1] for r in TOP] == ["SH-01", "SH-02", "SH-03", "SH-04", "SH-06"], TOP
ROWS = [(f"{rk}  {sid} {SPANS[sid][0]} ({sc})", SPANS[sid][1], SPANS[sid][2]) for rk, sid, sc in TOP]
SIXTH = sorted(RANK)[5]
# Round 3 (21 Nov 2026): drawn at the A4 text width (7.0 in), so font sizes are printed sizes. A span label that is wider
# than its bar goes to the right of the bar's end; SH-03's three session labels alternate above/below, and the
# Canning, Armadale label starts just after the review-1 line instead of straddling it.
W = PRINT_WIDTH_IN
fig, ax = plt.subplots(figsize=(W, 4.9))
X0, X1 = D(2026,11,10), D(2027,10,31)
ax.set_xlim(X0, X1); ax.set_ylim(-1.15, len(ROWS) - 0.05)
fig.canvas.draw()
def width_days(t, fs):  # estimated text width in days on this axis
    bb = ax.get_window_extent(); return len(t) * fs * 0.46 / 72 * fig.dpi / bb.width * (X1 - X0).days
box = dict(boxstyle="square,pad=0.08", fc=BG, ec="none")
FS_L = 6.3
ax.axvspan(D(2026,12,1), D(2027,3,31), color=RULE, alpha=0.45, hatch="..", lw=0, zorder=0)
ax.text(D(2027,1,14), -0.66, "Bushfire season, Dec 2026 – Mar 2027", ha="center", fontsize=6.4, color=CAPTION, style="italic", bbox=box)
for d, lab in [(D(2027,2,14), "90-day review"), (D(2027,3,31), "review 1"), (D(2027,6,30), "review 2"), (D(2027,9,30), "review 3")]:
    ax.axvline(d, color=CAPTION, lw=0.7, ls=(0, (3, 2)), zorder=1); ax.text(d, -1.02, lab, ha="center", fontsize=6.2, color=CAPTION, bbox=box)
ax.axvline(D(2027,10,16), color=TEXT, lw=1.0, zorder=1)
ax.text(D(2027,10,13), len(ROWS) - 0.4, "16 Oct 2027\ncouncil\nelections", ha="right", fontsize=6.4, va="center", bbox=box)
SIDE = {"Western": "above", "Canning, Armadale": "below", "Mundaring, Fremantle": "above",
        "list 2025 uncontested; book room": "above_left"}
for i, (lab, spans, ms) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    sh06 = "SH-06" in lab
    col = PRIORITY if sh06 else TEXT
    for s, e, t in spans:
        ax.barh(y, (e - s).days, left=s, height=0.42, color=col if sh06 else CAPTION, alpha=0.85 if sh06 else 0.55,
                edgecolor=TEXT, lw=0.5, zorder=2)
        ax.text(e, y, MARKS["priority"] if sh06 else "◆", color=col, fontsize=6.6, va="center", ha="center", zorder=3, **SYM)
        side = SIDE.get(t) or ("above" if width_days(t, FS_L) <= (e - s).days + 6 else "right")
        if side == "above_left":
            ax.text(s, y + 0.29, t, ha="left", va="bottom", fontsize=FS_L, bbox=box, zorder=4)
        elif side == "right":
            ax.text(e + (D(2027,1,6) - D(2027,1,1)), y, t, ha="left", va="center", fontsize=FS_L, bbox=box, zorder=4)
        elif t.startswith("Canning"):   # issue #6 / round-3 review: start after the review-1 line (31 Mar), below the bar
            ax.text(D(2027,4,3), y - 0.31, t, ha="left", va="top", fontsize=FS_L, bbox=box, zorder=4)
        else:
            below = side == "below"
            ax.text(s + (e - s) / 2, y - 0.31 if below else y + 0.29, t, ha="center", va="top" if below else "bottom",
                    fontsize=FS_L, bbox=box, zorder=4)
    for d, t in ms:
        ax.text(d, y, "◆", color=TEXT, fontsize=7.2, va="center", ha="center", zorder=3, **SYM)
        ax.text(d + (D(2027,1,7) - D(2027,1,1)), y, t, fontsize=FS_L, va="center", bbox=box, zorder=4)
ax.set_yticks(range(len(ROWS)), [r[0] for r in ROWS][::-1], fontsize=6.8)
for t in ax.get_yticklabels():
    if "SH-06" in t.get_text(): t.set_color(PRIORITY); t.set_fontweight("bold")
ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
ax.tick_params(axis="x", labelsize=6.4); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
plt.tight_layout(rect=(0, 0.22, 1, 0.95))
fig.text(0.02, 0.985, "Most top-five first steps fall before the 90-day review; SH-06, ranked fifth, must be sent by 18 Dec 2026",
         fontsize=8.4, va="top")
ly = 0.205
fig.text(0.02, ly, "◆", fontsize=6.8, **SYM); fig.text(0.04, ly, "deadline or milestone (Table 8.9b; Appendix J)", fontsize=6.4)
fig.text(0.37, ly, MARKS["priority"], color=PRIORITY, fontsize=6.8, **SYM)
fig.text(0.39, ly, "SH-06, time-critical (burgundy)", fontsize=6.4)
fig.text(0.02, ly - 0.035, "Bars run from plan start, 16 Nov 2026, to the stated deadline. Row label: rank, ID (score /35).",
         fontsize=6.2, color=CAPTION)
cap = wrap_to("Figure 8.1.  Timeline of the top-five start-here actions in Table 8.9b (SH-01 to SH-04 and SH-06), as at "
              "22 November 2026 (AWST). Windows and milestones from Appendix J; ranks and scores from Table 8.9b. "
              f"{SIXTH[1]} ranks {SIXTH[0]}th (score {SIXTH[2]}) and is not shown. † service-only host (Section 5.8). "
              "Every action is lawful public civic activity; none targets any group.", 7.4, W - 0.3)
fig.text(0.02, 0.13, cap, fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: Section 8.9.3 Table 8.9b; Appendix J (J.1, J.2) [S167][S003][S236][S009][S221][S222]"
         "[S237][S010][S175]. KQ9, KQ3, KQ4, KQ7.", 6.4, W - 0.3), fontsize=6.4, color=CAPTION, va="bottom")
save_all(fig, "fig-8-1-start-here-timeline")
