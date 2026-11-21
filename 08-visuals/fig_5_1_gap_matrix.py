"""Figure 5.1 - gap matrix: the 19 gaps placed by Depth against Breadth (Section 5.4 scores, assessment).
Data: final draft Section 5.4 scoring table (Depth, Breadth, Total /25, rank); ranks 1-5 = top five (5.5, 5.7),
ranks 6-10 = rest of the ranked top 10 (5.5). No new data."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import defaultdict
from classic_formal import *

# rank, ID, short name, depth, breadth, total  -- Section 5.4 table verbatim
G = [(1,"G1","Uncontested seats",5,4,20),(2,"G16","LG reform bill",3,5,20),(3,"G19","Housing forum",5,5,19),
     (4,"G12","Volunteers 25–34",4,5,19),(5,"G18","Community safety",4,4,19),(6,"G11","Charity boards",4,5,19),
     (7,"G2","Low turnout",4,4,18),(8,"G14","State-land bushfire",4,2,18),(9,"G15","Local news",3,5,18),
     (10,"G3","Electors' meetings",2,4,18),(11,"G13","Fishing voice",4,2,17),(12,"G6","Bushfire brigades",5,3,17),
     (13,"G5","Residents' assocs",3,3,17),(14,"G9","School boards, P&Cs",3,4,17),(15,"G8","Service clubs",2,4,17),
     (16,"G7","RSL sub-branches",3,2,16),(17,"G10","Men's sheds",2,3,16),(18,"G4","Advisory groups",2,3,14),
     (19,"G17","Infrastructure siting",3,2,13)]
cells = defaultdict(list)
for g in G: cells[(g[3], g[4])].append(g)

fig, ax = plt.subplots(figsize=(10, 7.4))
for d in range(2, 6):
    for b in range(2, 6):
        top = d >= 4 and b >= 4
        ax.add_patch(plt.Rectangle((d-0.5, b-0.5), 1, 1, fc="#EFEBE3" if top else BG, ec=RULE, lw=1))
for (d, b), gs in cells.items():
    gs = sorted(gs)
    for n, (rank, gid, name, *_ , tot) in enumerate(gs):
        y = b + 0.22 - n * 0.42 - (0 if len(gs) > 1 else 0.2)
        if rank <= 5:   col, mk, w = PRIORITY, MARKS["priority"], "bold"
        elif rank <= 10: col, mk, w = MEDIUM, MARKS["medium"], "normal"
        else:            col, mk, w = CAPTION, "", "normal"
        if mk: ax.text(d-0.44, y, mk, color=col, fontsize=10, va="center", **SYM)
        ax.text(d-0.33, y, f"{gid} {name}", color=TEXT if rank <= 10 else CAPTION, fontsize=9, va="center", fontweight=w)
        ax.text(d-0.33, y-0.15, f"rank {rank} · total {tot}/25", color=CAPTION, fontsize=8.6, va="center")
ax.set_xlim(1.5, 5.5); ax.set_ylim(1.5, 5.5); ax.set_aspect("auto")
ax.set_xticks(range(2, 6), ["2", "3", "4", "5\nfunction failing"])
ax.set_yticks(range(2, 6), ["2", "3", "4", "5\nwhole\nstudy area"])
ax.set_xlabel("Depth (how deeply felt)"); ax.set_ylabel("Breadth (how widely felt)")
for sp in ("left", "bottom"): ax.spines[sp].set_visible(False)
ax.tick_params(length=0)
ax.text(5.48, 5.52, "deep and wide", ha="right", va="bottom", fontsize=8.8, color=CAPTION, style="italic")
ax.set_title("Four of the top five gaps score 4 or more on both Depth and Breadth; G16 is study-wide but less deep", loc="left")
lx = 0.5
for mk, col, lab in [(MARKS["priority"], PRIORITY, "Top five (ranks 1–5; start-here actions in 5.7)"),
                     (MARKS["medium"], MEDIUM, "Ranks 6–10 (ranked top 10, 5.5)"), ("", CAPTION, "Ranks 11–19 (grey text)")]:
    fig.text(lx/10+0.035, 0.115, mk, color=col, fontsize=10, **SYM)
    fig.text(lx/10+0.055, 0.115, lab, fontsize=8.6)
    lx += 3.4
plt.tight_layout(rect=(0, 0.14, 1, 1))
caption(fig, "Figure 5.1.", "Gap matrix: the 19 gaps by Depth against Breadth (each scored 1–5). Total /25 adds Feasibility, Values fit and inverted Coverage.\nAll scores are the study's assessments; ties ordered by Depth, then confidence, then Values fit. Shaded: both 4 or more. No gap scores 1 on either axis, so 1 is not shown.",
        "Section 5.4 scoring table; evidence for ranked gaps [S009][S010][S237][S175][S012][S013][S021][S180][S236][S014][S015][S184]. KQ1, KQ3, KQ9.", y=0.012)
save_all(fig, "fig-5-1-gap-matrix")
