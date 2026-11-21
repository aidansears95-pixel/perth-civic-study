"""Base map: six approved sub-regions, 29 LGAs (kick-off brief, approved 15 Nov 2026).
Serpentine-Jarrahdale and Peel are out of scope and shown only as unlabelled grey context."""
import json, geopandas as g, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from classic_formal import *

SUB = {  # number: (name, LGAs)
 1: ("Inner Perth / CBD", ["Perth","Vincent","Subiaco","South Perth","Victoria Park"]),
 2: ("Western suburbs", ["Cambridge","Nedlands","Claremont","Cottesloe","Mosman Park","Peppermint Grove"]),
 3: ("Northern suburbs", ["Stirling","Joondalup","Wanneroo"]),
 4: ("Eastern suburbs and Hills", ["Bayswater","Bassendean","Belmont","Swan","Kalamunda","Mundaring"]),
 5: ("South-eastern suburbs", ["Canning","Gosnells","Armadale"]),
 6: ("Fremantle and southern coast", ["Fremantle","East Fremantle","Melville","Cockburn","Kwinana","Rockingham"]),
}
# Light tints + distinct hatching + number labels: readable in greyscale without colour.
STY = {1: (PRIORITY, 0.55, ""), 2: ("#E8DDD0", 1, "...."), 3: (STRENGTH, 0.45, "//"),
       4: ("#EFE9DF", 1, "xx"), 5: (MEDIUM, 0.55, "||"), 6: ("#FFFFFF", 1, "--")}

d = g.read_file("data/wa_lga_2024_generalised.geojson")
d["name"] = d.lga_name_2024.str.strip(); d["geometry"] = d.geometry.make_valid().buffer(0)
m = {l: k for k, (_, ls) in SUB.items() for l in ls}
assert len(m) == 29
s = d[d.name.isin(m)].copy(); s["sub"] = s.name.map(m)
assert len(s) == 29 and s.name.is_unique, s.name.tolist()
ctx = d[d.name.isin(["Serpentine-Jarrahdale","Mandurah","Murray","Chittering","Gingin","Toodyay","Northam","York","Beverley","Wandering"])]
s[["lga_code_2024","name","sub"]].assign(sub_name=lambda x: x["sub"].map(lambda k: SUB[k][0])).to_csv("data/lga_subregion_lookup.csv", index=False)
s.dissolve("sub", method="coverage" if False else "unary", grid_size=1).to_file("data/subregions_6.geojson", driver="GeoJSON")

# Issue #29 (22 Nov 2026): redrawn at the A4 text width (PRINT_WIDTH_IN = 7.0 in), so every font size is its printed size.
# Tiny coastal LGAs in the detail panel are labelled in the sea with leader lines, so none crowd or clip.
LEADER = {"Claremont": 6462700, "Peppermint Grove": 6460900, "Cottesloe": 6459100, "Mosman Park": 6457300}
LEADER_X = 381000          # right edge of leader labels (metres, in the sea west of the coast)
CIRC_FULL = {3: (0, 13000), 4: (9000, 10000), 6: (0, -9000)}  # full-panel number circles moved clear of LGA labels
LFS = 6.2                  # LGA label size (printed pt)

def draw(ax, bounds, km, label_lgas, detail=False):
    ctx.plot(ax=ax, fc="#ECEAE4", ec="white", lw=0.4)
    for k, gg in s.groupby("sub"):
        fc, a, h = STY[k]
        gg.plot(ax=ax, fc=fc, alpha=a, ec=TEXT, lw=0.3, hatch=h)
    s.dissolve("sub", grid_size=1).boundary.plot(ax=ax, color=TEXT, lw=1.1)
    ax.set_xlim(bounds[0], bounds[2]); ax.set_ylim(bounds[1], bounds[3]); ax.set_axis_off(); ax.set_aspect("equal")
    box = dict(boxstyle="round,pad=0.12", fc=BG, ec="none", alpha=0.9)
    for _, r in s.iterrows():
        p = r.geometry.representative_point()
        if not (bounds[0] < p.x < bounds[2] and bounds[1] < p.y < bounds[3]): continue
        if not label_lgas(r): continue
        if detail and r["name"] in LEADER:
            ax.annotate(r["name"], xy=(p.x, p.y), xytext=(LEADER_X, LEADER[r["name"]]), fontsize=LFS, ha="right", va="center",
                        color=TEXT, bbox=box, arrowprops=dict(arrowstyle="-", color=TEXT, lw=0.5, shrinkA=0, shrinkB=0))
        else:
            dx, dy = NUDGE.get(r["name"], (0, 0)) if detail else FULL_NUDGE.get(r["name"], (0, 0))
            ax.text(p.x + dx, p.y + dy, r["name"], fontsize=LFS, ha="center", va="center", color=TEXT, bbox=box)
    for k, gg in s.dissolve("sub", grid_size=1).iterrows():
        p = gg.geometry.representative_point()
        if bounds[0] < p.x < bounds[2] and bounds[1] < p.y < bounds[3]:
            ox, oy = CIRC_FULL.get(k, (0, 2500)) if not detail else NUM_DETAIL.get(k, (0, 0))
            ax.text(p.x + ox, p.y + oy, str(k), fontsize=9, fontweight="bold", ha="center", va="center",
                    color=BG, bbox=dict(boxstyle="circle,pad=0.22", fc=TEXT, ec=BG, lw=0.8))
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); bx, by = x0 + (x1-x0)*0.05, y0 - (y1-y0)*0.03
    seg = km * 500
    ax.add_patch(Rectangle((bx, by), seg, (y1-y0)*0.008, fc=TEXT, ec=TEXT, clip_on=False))
    ax.add_patch(Rectangle((bx+seg, by), seg, (y1-y0)*0.008, fc="white", ec=TEXT, clip_on=False))
    for xx, t in [(bx, "0"), (bx+seg, f"{km//2}"), (bx+2*seg, f"{km} km")]:
        ax.text(xx, by + (y1-y0)*0.018, t, fontsize=6.4, ha="center", clip_on=False)
    nx = 0.06 if detail else 0.92
    ax.annotate("N", xy=(nx, 0.97), xytext=(nx, 0.89), xycoords="axes fraction", ha="center",
                fontsize=8, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.1))

FULL_NUDGE = {"Canning": (-2600, 0), "Gosnells": (2600, 0)}  # full-panel label nudges (metres)
NUDGE = {"Bassendean": (500, 1100), "Bayswater": (-900, -900)}  # detail-panel label nudges (metres)
NUM_DETAIL = {2: (-600, -2200)}  # detail panel: keep the 2 clear of the Nedlands / Claremont labels
W = PRINT_WIDTH_IN
fig = plt.figure(figsize=(W, 5.7))
a = fig.add_axes([0.02, 0.185, 0.43, 0.76])
b = fig.add_axes([0.48, 0.42, 0.50, 0.525], anchor="N")
tb = s.total_bounds; pad = 3000
full = (tb[0]-pad, tb[1]-pad, tb[2]+pad, tb[3]+pad)
# Full panel: label only the larger outer LGAs (>= 60 km2); small inner, western and adjoining LGAs
# are labelled in the detail panel instead.
draw(a, full, 20, lambda r: r.geometry.area >= 60e6)
DETAIL = ["Bayswater","Bassendean","Belmont","Melville","Fremantle","East Fremantle"]  # small LGAs adjoining 1 and 2
ib = s[s["sub"].isin([1, 2]) | s.name.isin(DETAIL)].total_bounds; ip = 1200
inset = (ib[0]-6000, ib[1]-ip, ib[2]+ip, ib[3]+ip)   # extra sea to the west for the leader labels
draw(b, inset, 4, lambda r: True, detail=True)
a.add_patch(Rectangle((inset[0], inset[1]), inset[2]-inset[0], inset[3]-inset[1], fill=False, ec=TEXT, lw=0.8, ls="--"))
fig.text(0.02, 0.985, "All six sub-regions (29 LGAs)", fontsize=8.6, va="top")
fig.text(0.48, 0.985, "Inner, western and adjoining LGAs (dashed box at left)", fontsize=8.6, va="top")
hand = [Patch(fc=STY[k][0], alpha=STY[k][1], hatch=STY[k][2], ec=TEXT, lw=0.5, label=f"{k}  {n} ({len(l)} LGAs)") for k, (n, l) in SUB.items()]
hand.append(Patch(fc="#ECEAE4", ec="white", label="Out of scope: context only, not labelled\n(incl. Serpentine-Jarrahdale and Peel)"))
fig.legend(handles=hand, loc="upper left", ncol=1, frameon=False, bbox_to_anchor=(0.48, 0.415), fontsize=7.0,
           handlelength=2.6, handleheight=1.4, labelspacing=0.45)
fig.text(0.02, 0.150, wrap_to("Figure 2.1.  The six approved sub-regions of Greater Perth: 29 local government areas (LGAs), each whole in "
         "one sub-region. Numbers in circles are the sub-region numbers used throughout the study. Small inner, western and adjoining "
         "LGAs are labelled in the detail panel. Map projection MGA2020 Zone 50; boundaries generalised to about 60 m. KQ1, KQ2.",
         7.4, W - 0.3), fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: Australian Bureau of Statistics, Australian Statistical Geography Standard (ASGS) Edition 3, "
         "Local Government Areas 2024 [S242]; sub-region groupings as approved 15 Nov 2026.", 6.4, W - 0.3),
         fontsize=6.4, color=CAPTION, va="bottom")
save_all(fig, "fig-2-1-subregions-base")
print(s.groupby("sub").name.apply(list))
