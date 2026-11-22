"""Figure 8.8 - cultural venture sequence (Amendment A2): the nine ventures of Table 8.8b (rows, ranked by total) against
the three stages of the venture sequence in 8.8 (0-6 months, 6-18 months, 2-5 years). A cell holds that venture's step
at that stage, as written in the sequence. Data parsed at run time from PERTH-09's newest draft (a2_common.py); totals
asserted. Venture types only; nothing aimed at any group. Drawn at the A4 text width."""
import re, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *
from a2_common import ventures, sequence, SRC

V = ventures(); ST = sequence(); print(len(V), "ventures;", [s[0] for s in ST], "from", SRC)
KEY = [("Outdoor and sporting club", r"walks|outdoor club", "Outdoor and sporting club"),
       ("Local email newsletter", r"newsletter|masthead", "Newsletter → print magazine"),
       ("Yearly anchor event", r"anchor", "Yearly anchor event"),
       ("Podcast", r"speaker events|podcast", "Podcast or video series"),
       ("Lecture series", r"lecture", "Lecture series and papers"),
       ("Publishing", r"essay|anthology|publishing", "Publishing"),
       ("Music night", r"music night|a venue", "Music nights (hired venues)"),
       ("Crafts and trades guild", r"guild", "Crafts and trades guild"),
       ("Arts prize", r"arts prize", "Arts prize or commission")]
def key(v): return next(k for k in KEY if v["name"].startswith(k[0]))
cells = {}
for si, (stage, note, items) in enumerate(ST):
    for it in items:
        hits = [k for k in KEY if re.search(k[1], it, re.I)]
        assert len(hits) == 1, (it, [h[2] for h in hits])
        it = re.sub(r"\s*documented in(\s*\[[^\]]+\])+", "", re.sub(r",? taken on only if", " only if", it))
        it = re.sub(r"\s*\[[^\]]+\]", "", it)                     # citations stay in the table, not the cell
        cells.setdefault((hits[0][0], si), []).append(it[0].upper() + it[1:])
for v in V: assert any((key(v)[0], si) in cells for si in range(3)), v["name"]
W = PRINT_WIDTH_IN; n = len(V)
fig = plt.figure(figsize=(W, 6.4)); ax = fig.add_axes([0.02, 0.215, 0.96, 0.685]); ax.set_axis_off()
LW, GW, CW = 1.75, 0.75, (W - 0.14 - 1.75 - 0.75) / 3
ax.set_xlim(0, W - 0.14); ax.set_ylim(n + 0.05, -1.0)
for si, (stage, note, _) in enumerate(ST):
    x = LW + si * CW
    ax.text(x + 0.05, -0.62, stage, fontsize=7.6, fontweight="bold", va="center")
    ax.text(x + 0.05, -0.28, note, fontsize=6.4, color=CAPTION, va="center")
ax.text(LW + 3 * CW + 0.05, -0.62, "Gaps served", fontsize=7.6, fontweight="bold", va="center")
ax.text(0, -0.62, "Venture (total /25)", fontsize=7.6, fontweight="bold", va="center")
for r, v in enumerate(V):
    y = r; k = key(v)
    ax.text(0, y + 0.5, wrap_to(f"{k[2]} ({v['total']:g})", 7.0, LW - 0.1), fontsize=7.0, va="center", linespacing=1.1)
    for si in range(3):
        x = LW + si * CW
        if (k[0], si) in cells:
            ax.add_patch(plt.Rectangle((x + 0.03, y + 0.08), CW - 0.06, 0.84, fc=CAPTION, alpha=0.10 + 0.12 * si, ec=TEXT, lw=0.5))
            ax.text(x + 0.08, y + 0.5, wrap_to("; ".join(cells[(k[0], si)]), 6.3, CW - 0.16), fontsize=6.3, va="center", linespacing=1.0)
    g = re.sub(r"\s*\(service only\)|†", "", v["gaps"])
    ax.text(LW + 3 * CW + 0.05, y + 0.5, wrap_to(g, 6.3, GW - 0.05), fontsize=6.3, va="center", color=CAPTION, linespacing=1.1)
    ax.plot([0, W - 0.14], [y + 1, y + 1], color=RULE, lw=0.5)
for si in range(1, 3):
    ax.annotate("", xy=(LW + si * CW + 0.02, -0.45), xytext=(LW + si * CW - 0.18, -0.45), arrowprops=dict(arrowstyle="-|>", color=CAPTION, lw=0.7))
fig.text(0.02, 0.975, wrap_to("Most ventures can start in the first six months with volunteers; owned assets (a masthead, an endowed "
         "prize, a venue) come only after two years, and a venue only if hired venues cover their costs", 8.6, W - 0.3), fontsize=8.6, va="top")
fig.text(0.02, 0.2, wrap_to("Rows: the nine ventures of Table 8.8b in rank order (Reach, Ease, Sustainability, Talent pipeline and Platform "
         "ownership, each 1–5; most scores are assessments). Cells: the step each venture takes at that stage, as written in the 8.8 "
         "venture sequence; darker = later stage; blank = no step listed. Gap codes as in Section 5.", 6.3, W - 0.3), fontsize=6.3, color=CAPTION, va="top")
fig.text(0.02, 0.125, wrap_to("Figure 8.8.  Cultural ventures scan and sequence (Amendment A2), as at 22 November 2026 (AWST). Venture types "
         "only; every venture is lawful public cultural activity and none is aimed at any group. KQ8, KQ3, KQ9.", 7.4, W - 0.3),
         fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.06, wrap_to("Source: Section 8.8, Table 8.8b and the venture sequence (sources as cited in the table).", 6.3, W - 0.3),
         fontsize=6.3, color=CAPTION, va="top")
save_all(fig, "fig-8-8-venture-sequence")
