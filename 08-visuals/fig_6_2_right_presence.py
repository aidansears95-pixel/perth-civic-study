"""Figure 6.2 - right-side party presence (coverage band) by sub-region. Descriptive only.
Data: final draft Section 6.8 node-evaluation table, 'Coverage across the six sub-regions (assessment)' column,
with 6.9 'Local presence' wording. Liberal Party (WA), Nationals WA and One Nation WA rows only. No new data.
Figure 6.1 is reserved in the draft (6.6) for the right-side network redraw, so this is numbered 6.2.
Round 3 (21 Nov 2026): redrawn at the A4 text width (7.0 in) so font sizes are printed sizes; content unchanged."""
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
W = PRINT_WIDTH_IN
fig, ax = plt.subplots(figsize=(W, 4.3))
nodes = list(ROWS)
for r, node in enumerate(nodes):
    y = len(nodes) - 1 - r
    for k in range(1, 7):
        band, note = ROWS[node][k]
        col, mk, a = BANDS[band]
        ax.add_patch(plt.Rectangle((k-0.5, y-0.5), 1, 1, fc=col, alpha=a, ec="none"))
        ax.add_patch(plt.Rectangle((k-0.5, y-0.5), 1, 1, fill=False, ec=RULE, lw=0.9))
        ax.text(k-0.4, y+0.27, mk, color=col if band != "n/a" else CAPTION, fontsize=8.5, va="center", **SYM)
        ax.text(k-0.24, y+0.27, band if band != "n/a" else "Not assessed", fontsize=7.0, va="center",
                fontweight="bold" if band != "n/a" else "normal", color=TEXT if band != "n/a" else CAPTION)
        ax.text(k, y-0.12, wrap_to(note.replace("\n", " "), 6.2, 0.95), fontsize=6.2, ha="center", va="center", color=CAPTION, linespacing=1.1)
ax.set_xlim(0.5, 6.5); ax.set_ylim(-0.5, len(nodes) - 0.5)
ax.set_xticks(range(1, 7), [f"{k}\n{SUBREGIONS[k]}".replace("Fremantle and southern coast", "Fremantle and\nsouthern coast").replace("Eastern suburbs and Hills", "Eastern suburbs\nand Hills").replace("South-eastern suburbs", "South-eastern\nsuburbs").replace("Inner Perth / CBD", "Inner Perth /\nCBD").replace("Western suburbs", "Western\nsuburbs").replace("Northern suburbs", "Northern\nsuburbs") for k in range(1, 7)], fontsize=6.6)
ax.xaxis.tick_top()
ax.set_yticks(range(len(nodes)), [n.replace(" (WA)", "\n(WA)") for n in nodes[::-1]], fontsize=7.2)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
plt.tight_layout(rect=(0, 0.25, 1, 0.92))
fig.text(0.02, 0.985, "Documented right-side party presence is strongest in the Western suburbs and thin in the growth corridors",
         fontsize=8.6, va="top")
x = 0.02
for band, lab in [("Strong", "Strong"), ("Partial", "Partial"), ("Thin", "Thin (or thin to absent)"), ("n/a", "Not assessed: evidence not assembled this pass")]:
    col, mk, _ = BANDS[band]
    fig.text(x, 0.235, mk, color=col if band != "n/a" else CAPTION, fontsize=7.6, va="center", **SYM)
    fig.text(x + 0.022, 0.235, lab, fontsize=6.6, va="center")
    x += {"Strong": 0.1, "Partial": 0.1, "Thin": 0.22}.get(band, 0)
fig.text(0.02, 0.19, wrap_to("Figure 6.2.  Right-side party coverage by sub-region: Liberal Party (WA), Nationals WA and One Nation WA. Bands are "
         "the Section 6.8 Coverage assessment (documented seats, branches and activity), not a headcount, and are descriptive only. "
         "Business, common-interest and service bodies are not shown (statewide or not their role, 6.8–6.9). Nedlands is not counted "
         "as Liberal.", 7.4, W - 0.3), fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: Section 6.8 node evaluation and 6.9 network functions (assessment) [S073][S186][S198][S026][S196]. "
         "KQ5, KQ3.", 6.4, W - 0.3), fontsize=6.4, color=CAPTION, va="bottom")
save_all(fig, "fig-6-2-right-presence-by-subregion")
