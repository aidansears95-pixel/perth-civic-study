"""Figure 3.2 - sub-region at a glance. Data: final draft Section 3.10 sub-region cards (3.10.1-3.10.6) fact rows:
ERP 2025 and growth [S002]; born overseas, Christian, ever ADF (Census 2021, population-weighted by PERTH-02) [S003];
2025 council contests (uncontested) and turnout range [S009]. Area km2 omitted (its source is not named in the 3.10
fact-row note). Values printed exactly as in the cards. No new data.
Round 3 (21 Nov 2026): two rows added from the cleared text - non-pitch venues per 10,000 residents (Table 4.1, parsed
at run time) [S167][S002] and Liberal Party (WA) coverage band (Section 6.8 assessment, as in Figure 6.2). Layout
turned (measures as rows, sub-regions as columns) and drawn at the A4 text width (7.0 in): font sizes are printed sizes."""
import re, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *

# sub: (ERP, growth %, growth text, born OS, Christian, ADF, ADF text, contests, uncontested, contests text, turnout lo, hi)
D = {1: (190181, 1.7, "1.7%", 38.3, 36.7, 2.2, "2.2%", 15, 2, "15 (2)", 26.7, 32.5),
     2: (92997, 1.8, "1.8%", 30.7, 46.0, 2.9, "2.9%", 9, 3, "9 (3); Nedlands no\nordinary election", 24.2, 38.0),
     3: (677563, 2.1, "2.1% (Wanneroo 3.2%)", 38.5, 44.2, 2.5, "2.5%", 21, 1, "21 (1)", 25.4, 28.9),
     4: (438691, 2.6, "2.6% (Swan 4.0%)", 33.0, 41.2, 2.7, "2.7%", 22, 1, "22 (1)", 27.1, 30.2),
     5: (366506, 2.1, "2.1% (Armadale 3.1%)", 43.6, 38.5, 2.1, "2.1%", 13, 3, "13 (3)", 28.9, 31.7),
     6: (518768, 2.8, "2.8% (Kwinana 4.6%)", 32.6, 42.3, 4.0, "4.0% (Rockingham 6.5%)", 22, 1, "22 (1)", 28.0, 39.8)}
assert sum(v[0] for v in D.values()) == 2284706  # Table 2.1 study-area total
# Table 4.1, last column: total excluding pitches per 10k residents (parsed from the cleared draft)
T = open("../final/perth-civic-study-v1.2-draft-01-2026-11-16.md", encoding="utf-8").read().splitlines()
t0 = next(i for i, l in enumerate(T) if l.startswith("Table 4.1 OSM-mapped community venues"))
VEN = {}
for l in T[t0 + 1:t0 + 14]:
    m = re.match(r"^\| ([1-6]) [^|]+\|.*\| ([\d.]+) \|$", l)
    if m: VEN[int(m.group(1))] = float(m.group(2))
assert VEN == {1: 6.8, 2: 6.8, 3: 2.8, 4: 4.9, 5: 4.3, 6: 4.4}, VEN
# Section 6.8 Coverage assessment for the Liberal Party (WA), as drawn in Figure 6.2 (One Nation's one foothold noted for 6)
LIB = {1: "Thin", 2: "Strong", 3: "Partial", 4: "Partial", 5: "Thin", 6: "Thin"}
LIB_NOTE = {6: "One Nation:"}
STEP = {"Thin": 1, "Partial": 2, "Strong": 3}

ROWS = [  # (row label, value(k), text(k), kind, scale max)
 ("Residents, ERP\n30 Jun 2025", lambda k: D[k][0], lambda k: f"{D[k][0]:,}", "bar", 700000),
 ("Growth 2024–25", lambda k: D[k][1], lambda k: D[k][2].replace(" (", "\n("), "bar", 5),
 ("Born overseas (2021)", lambda k: D[k][3], lambda k: f"{D[k][3]:.1f}%", "bar", 50),
 ("Christian (2021)", lambda k: D[k][4], lambda k: f"{D[k][4]:.1f}%", "bar", 50),
 ("Ever served ADF (2021)", lambda k: D[k][5], lambda k: D[k][6].replace(" (", "\n("), "bar", 7),
 ("Non-pitch venues\nper 10,000 (Table 4.1)", lambda k: VEN[k], lambda k: f"{VEN[k]:.1f}", "bar", 8),
 ("2025 council contests\n(uncontested)", None, lambda k: D[k][9].replace("; ", ";\n"), "contests", 25),
 ("Council turnout\nrange 2025", None, lambda k: f"{D[k][10]}–{D[k][11]}%", "range", 45),
 ("Liberal Party (WA)\npresence (6.8)", lambda k: STEP[LIB[k]], lambda k: LIB[k] + (f"; {LIB_NOTE[k]}\none foothold" if k in LIB_NOTE else ""), "steps", 3),
]
W = PRINT_WIDTH_IN
fig = plt.figure(figsize=(W, 6.9))
LW = 1.35; CW = (W - 0.15 - LW) / 6
ax = fig.add_axes([0.02, 0.23, 0.96, 0.695]); ax.set_axis_off()
ax.set_xlim(0, W - 0.14); ax.set_ylim(len(ROWS), -1.25)
for c, k in enumerate(D):
    x = LW + c * CW; fc, a, h = SUB_STYLE[k]
    ax.add_patch(plt.Rectangle((x + 0.04, -1.12), 0.16, 0.34, fc=fc, alpha=a, hatch=h, ec=TEXT, lw=0.5))
    name = SUBREGIONS[k].replace(" and ", " and\n").replace("South-eastern suburbs", "South-eastern\nsuburbs") \
        .replace("Northern suburbs", "Northern\nsuburbs").replace("Western suburbs", "Western\nsuburbs").replace("Inner Perth / CBD", "Inner Perth /\nCBD")
    ax.text(x + 0.25, -0.95, f"{k}", fontsize=7.2, fontweight="bold", va="center")
    ax.text(x + 0.04, -0.68, name, fontsize=6.6, va="top", fontweight="bold", linespacing=1.05)
for r, (lab, val, txt, kind, xmax) in enumerate(ROWS):
    ax.text(0, r + 0.5, lab, fontsize=6.8, va="center", linespacing=1.1)
    ax.plot([0, W - 0.14], [r + 1, r + 1], color=RULE, lw=0.5)
    for c, k in enumerate(D):
        x = LW + c * CW + 0.04; bw = CW - 0.14
        ax.text(x, r + 0.1, txt(k), fontsize=6.3, va="top", linespacing=1.05)
        yb = r + 0.78
        if kind == "bar":
            ax.add_patch(plt.Rectangle((x, yb - 0.09), bw * val(k) / xmax, 0.18, fc=CAPTION, alpha=0.55, ec=TEXT, lw=0.4))
        elif kind == "contests":
            ax.add_patch(plt.Rectangle((x, yb - 0.09), bw * D[k][7] / xmax, 0.18, fc=CAPTION, alpha=0.35, ec=TEXT, lw=0.4))
            ax.add_patch(plt.Rectangle((x, yb - 0.09), bw * D[k][8] / xmax, 0.18, fc=TEXT, alpha=0.85, ec=TEXT, lw=0.4))
        elif kind == "range":
            ax.plot([x, x + bw], [yb, yb], color=RULE, lw=0.6)
            ax.plot([x + bw * D[k][10] / xmax, x + bw * D[k][11] / xmax], [yb, yb], color=TEXT, lw=2.4, solid_capstyle="butt")
        elif kind == "steps":
            for j in range(3):
                ax.add_patch(plt.Rectangle((x + j * 0.13, yb - 0.09), 0.11, 0.18, fc=CAPTION if j < val(k) else BG, alpha=0.75 if j < val(k) else 1,
                                           ec=TEXT, lw=0.4))
fig.text(0.02, 0.985, wrap_to("Northern suburbs is the largest sub-region but has the fewest non-pitch venues per resident; "
         "the Western suburbs are the only sub-region where documented Liberal presence is strong", 8.8, W - 0.3), fontsize=8.8, va="top")
fig.text(0.02, 0.215, wrap_to("Bars are scaled within each row. Contests: grey = contests, black = uncontested. Turnout: black line spans the "
         "range in the card, on a 0–45% scale. Liberal presence: one to three boxes for Thin, Partial or Strong (Section 6.8 coverage "
         "assessment of documented seats, branches and activity, not a headcount; Nationals WA thin to absent in all six). Venues: "
         "OpenStreetMap features excluding AFL and cricket pitches, a lower bound, not an inventory. Swatches match Figure 2.1. "
         "Brackets: the LGA value the card itself highlights.", 6.2, W - 0.3), fontsize=6.2, color=CAPTION, va="top")
fig.text(0.02, 0.125, wrap_to("Figure 3.2.  The six sub-regions at a glance: population and growth, Census 2021 shares, venues, 2025 council "
         "contests and turnout, and documented Liberal presence, exactly as in the sub-region cards (3.10.1–3.10.6), Table 4.1 and "
         "Section 6.8. Census 2021 figures stand until the June 2027 release. Study area 2,284,706 residents (Table 2.1). "
         "Descriptive only. KQ1, KQ2, KQ5, KQ8.", 7.4, W - 0.3), fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.01, wrap_to("Source: Section 3.10 cards: ABS ERP 2024–25 [S002]; ABS Census 2021 by LGA, population-weighted by PERTH-02 [S003]; "
         "WAEC 2025 local government report, Appendices 2 and 9 [S009]; Table 4.1 OpenStreetMap extract 15 Nov 2026 [S167]; "
         "Section 6.8 [S073][S186][S198][S026][S196].", 6.3, W - 0.3), fontsize=6.3, color=CAPTION, va="bottom")
save_all(fig, "fig-3-2-subregion-glance")
