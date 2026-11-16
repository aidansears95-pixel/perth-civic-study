"""Figure 6.2 - right-side party presence (coverage band) by sub-region. Descriptive only.
Data: final draft Section 6.8 node-evaluation table, 'Coverage across the six sub-regions (assessment)' column,
with 6.9 'Local presence' wording. Liberal Party (WA), Nationals WA and One Nation WA rows only. No new data.
Figure 6.1 is reserved in the draft (6.6) for the right-side network redraw, so this is numbered 6.2."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *

BANDS = {"Strong": (STRENGTH, MARKS["strength"], 0.22), "Partial": (MEDIUM, MARKS["medium"], 0.22),
         "Thin": (PRIORITY, MARKS["priority"], 0.14), "n/a": (BG, "–", 0)}
ROWS = {  # node: {sub-region: (band, note)}  -- 6.8 wording, condensed
 "Liberal Party (WA)": {1: ("Thin", "Labor-held districts"), 2: ("Strong", "Cottesloe;\nChurchlands adjoining"),
     3: ("Partial", "Carine; thin in Wanneroo\nand northern Joondalup"), 4: ("Partial", "Kalamunda; thin in Swan,\nBassendean, Bayswater, Belmont"),
     5: ("Thin", "Canning, Gosnells,\nArmadale"), 6: ("Thin", "most of the\nsub-region")},
 "Nationals WA": {k: ("Thin", "thin to absent;\nno MLA in the 29 LGAs") for k in range(1, 7)},
 "One Nation WA": {**{k: ("n/a", "comparable evidence\nnot assembled") for k in range(1, 6)},
     6: ("Partial", "one foothold: Rockingham\npart of Secret Harbour")},
}
fig, ax = plt.subplots(figsize=(12, 5.6))
nodes = list(ROWS)
for r, node in enumerate(nodes):
    y = len(nodes) - 1 - r
    for k in range(1, 7):
        band, note = ROWS[node][k]
        col, mk, a = BANDS[band]
        ax.add_patch(plt.Rectangle((k-0.5, y-0.5), 1, 1, fc=col, alpha=a, ec="none"))
        ax.add_patch(plt.Rectangle((k-0.5, y-0.5), 1, 1, fill=False, ec=RULE, lw=1.2))
        ax.text(k-0.36, y+0.22, mk, color=col if band != "n/a" else CAPTION, fontsize=13, va="center", **SYM)
        ax.text(k-0.2, y+0.22, band if band != "n/a" else "Not assessed", fontsize=9.5, va="center",
                fontweight="bold" if band != "n/a" else "normal", color=TEXT if band != "n/a" else CAPTION)
        ax.text(k, y-0.15, note, fontsize=7.8, ha="center", va="center", color=CAPTION, linespacing=1.15)
ax.set_xlim(0.5, 6.5); ax.set_ylim(-0.5, len(nodes) - 0.5)
ax.set_xticks(range(1, 7), [f"{k}\n{SUBREGIONS[k]}".replace("Fremantle and southern coast", "Fremantle and\nsouthern coast").replace("Eastern suburbs and Hills", "Eastern suburbs\nand Hills").replace("South-eastern suburbs", "South-eastern\nsuburbs") for k in range(1, 7)], fontsize=9)
ax.xaxis.tick_top()
ax.set_yticks(range(len(nodes)), nodes[::-1], fontsize=10)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
ax.set_title("Documented right-side party presence is strongest in the Western suburbs and thin in the growth corridors", loc="left", pad=44)
x = 0.06
for band, lab in [("Strong", "Strong"), ("Partial", "Partial"), ("Thin", "Thin (or thin to absent)"), ("n/a", "Not assessed: evidence not assembled this pass")]:
    col, mk, _ = BANDS[band]
    fig.text(x, 0.165, mk, color=col if band != "n/a" else CAPTION, fontsize=11, **SYM)
    fig.text(x + 0.018, 0.165, lab, fontsize=9)
    x += 0.13 if band != "Thin" else 0.2
plt.tight_layout(rect=(0, 0.19, 1, 1))
caption(fig, "Figure 6.2.", "Right-side party coverage by sub-region: Liberal Party (WA), Nationals WA and One Nation WA. Bands are the Section 6.8 Coverage assessment (documented seats, branches\nand activity), not a headcount, and are descriptive only. Business, common-interest and service bodies are not shown (statewide or not their role, 6.8–6.9). Nedlands is not counted as Liberal.",
        "Section 6.8 node evaluation and 6.9 network functions (assessment) [S073][S186][S198][S026][S196]. KQ5, KQ3.", y=0.012)
save_all(fig, "fig-6-2-right-presence-by-subregion")
