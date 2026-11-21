"""Figure 3.2 - sub-region at a glance. Data: final draft Section 3.10 sub-region cards (3.10.1-3.10.6) fact rows:
ERP 2025 and growth [S002]; born overseas, Christian, ever ADF (Census 2021, population-weighted by PERTH-02) [S003];
2025 council contests (uncontested) and turnout range [S009]. Area km2 omitted (its source is not named in the 3.10
fact-row note). Values printed exactly as in the cards. No new data."""
import matplotlib; matplotlib.use("Agg")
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
COLS = [("Residents, ERP\n30 Jun 2025", 700000), ("Growth\n2024–25", 5), ("Born overseas\n(2021)", 50), ("Christian\n(2021)", 50),
        ("Ever served ADF\n(2021)", 7), ("2025 council contests\n(uncontested)", 25), ("Council turnout\nrange 2025", 45)]
fig = plt.figure(figsize=(14, 6.6)); W = [0.18] + [0.11] * 7
x0 = 0.02
axs = []
for j, w in enumerate(W):
    axs.append(fig.add_axes([x0, 0.27, w - 0.008, 0.57])); x0 += w
lab = axs[0]; lab.set_xlim(0, 1); lab.set_ylim(5.6, -0.6); lab.set_axis_off()
for i, k in enumerate(D):
    fc, a, h = SUB_STYLE[k]
    lab.add_patch(plt.Rectangle((0.0, i - 0.3), 0.1, 0.6, fc=fc, alpha=a, hatch=h, ec=TEXT, lw=0.7))
    lab.text(0.14, i, f"{k}  {SUBREGIONS[k]}", va="center", fontsize=9.4)
for j, (title, xmax) in enumerate(COLS):
    ax = axs[j + 1]; ax.set_xlim(0, xmax); ax.set_ylim(5.6, -0.6); ax.set_axis_off()
    ax.text(0, -0.75, title, fontsize=8.6, fontweight="bold", va="bottom")
    for i, (k, v) in enumerate(D.items()):
        ax.plot([0, xmax], [i + 0.5, i + 0.5], color=RULE, lw=0.5)
        if j == 0: val, txt = v[0], f"{v[0]:,}"
        elif j == 1: val, txt = v[1], v[2]
        elif j == 2: val, txt = v[3], f"{v[3]:.1f}%"
        elif j == 3: val, txt = v[4], f"{v[4]:.1f}%"
        elif j == 4: val, txt = v[5], v[6]
        if j <= 4:
            ax.barh(i - 0.12, val, height=0.32, color=CAPTION, alpha=0.55, ec=TEXT, lw=0.5)
        elif j == 5:
            ax.barh(i - 0.12, v[7], height=0.32, color=CAPTION, alpha=0.35, ec=TEXT, lw=0.5)
            ax.barh(i - 0.12, v[8], height=0.32, color=TEXT, alpha=0.85, ec=TEXT, lw=0.5)
            txt = v[9]
        else:
            ax.plot([v[10], v[11]], [i - 0.12, i - 0.12], color=TEXT, lw=3, solid_capstyle="butt")
            ax.plot([0, xmax], [i - 0.12, i - 0.12], color=RULE, lw=0.6, zorder=0)
            txt = f"{v[10]}–{v[11]}%"
            if i == 5:
                for t in (0, 20, 40): ax.text(t, 5.62, f"{t}%", fontsize=7, color=CAPTION, ha="center", va="top")
        ax.text(0, i + 0.3, txt, fontsize=7.9, va="center")
fig.text(0.02, 0.955, "Northern suburbs is the largest sub-region; South-eastern has the highest born-overseas share; Western suburbs and South-eastern each had three uncontested council contests in 2025",
         fontsize=11)
fig.text(0.02, 0.2, "Bars are scaled within each column. Contests: grey = contests, black = uncontested. Turnout: black line spans the range given in the card, on a 0–45% scale. "
         "Fill swatches match Figure 2.1. Brackets: the LGA value the card itself highlights.", fontsize=8.2, color=CAPTION)
caption(fig, "Figure 3.2.", "The six sub-regions at a glance: population and growth, Census 2021 shares, and 2025 council contests and turnout, exactly as in the sub-region cards (3.10.1–3.10.6). "
        "Census 2021 figures stand until\nthe June 2027 release. Study area 2,284,706 residents (Table 2.1). Descriptive only. KQ1, KQ2, KQ8.",
        "Section 3.10 cards: ABS ERP 2024–25 [S002]; ABS Census 2021 by LGA, population-weighted by PERTH-02 [S003]; WAEC 2025 local government report, Appendices 2 and 9 [S009].", y=0.012)
save_all(fig, "fig-3-2-subregion-glance")
