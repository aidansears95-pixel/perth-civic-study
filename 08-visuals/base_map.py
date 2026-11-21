"""Base map: six approved sub-regions, 29 LGAs (kick-off brief, approved 15 Nov 2026).
Serpentine-Jarrahdale and Peel are out of scope and shown only as unlabelled grey context."""
import json, geopandas as g, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from PIL import Image, ImageOps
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

OFF = {"Peppermint Grove": (1800, 0)}  # detail-panel label nudges (metres)
CIRC_FULL = {3: (0, 13000), 4: (9000, 10000), 6: (0, -9000)}  # full-panel number circles moved clear of LGA labels

def draw(ax, bounds, km, label_lgas):
    ctx.plot(ax=ax, fc="#ECEAE4", ec="white", lw=0.4)
    for k, gg in s.groupby("sub"):
        fc, a, h = STY[k]
        gg.plot(ax=ax, fc=fc, alpha=a, ec=TEXT, lw=0.35, hatch=h)
    s.dissolve("sub", grid_size=1).boundary.plot(ax=ax, color=TEXT, lw=1.3)
    ax.set_xlim(bounds[0], bounds[2]); ax.set_ylim(bounds[1], bounds[3]); ax.set_axis_off(); ax.set_aspect("equal")
    for _, r in s.iterrows():
        p = r.geometry.representative_point()
        if not (bounds[0] < p.x < bounds[2] and bounds[1] < p.y < bounds[3]): continue
        if label_lgas(r):
            dx, dy = OFF.get(r["name"], (0, 0)) if km < 20 else (0, 0)
            ax.text(p.x + dx, p.y + dy, r["name"], fontsize=6.3, ha="center", va="center", color=TEXT,
                    bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.85))
    for k, gg in s.dissolve("sub", grid_size=1).iterrows():
        p = gg.geometry.representative_point()
        if bounds[0] < p.x < bounds[2] and bounds[1] < p.y < bounds[3]:
            ox, oy = CIRC_FULL.get(k, (0, 2500)) if km >= 20 else (0, 0)
            ax.text(p.x + ox, p.y + oy, str(k), fontsize=13, fontweight="bold", ha="center", va="center",
                    color=BG, bbox=dict(boxstyle="circle,pad=0.25", fc=TEXT, ec=BG, lw=1))
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); bx, by = x0 + (x1-x0)*0.05, y0 + (y1-y0)*0.04
    if km < 20:  # issue #6: detail-panel scale bar sits below the map frame, clear of the Fremantle label
        by = y0 - (y1-y0)*0.045
    seg = km * 500
    ax.add_patch(Rectangle((bx, by), seg, (y1-y0)*0.008, fc=TEXT, ec=TEXT, clip_on=False))
    ax.add_patch(Rectangle((bx+seg, by), seg, (y1-y0)*0.008, fc="white", ec=TEXT, clip_on=False))
    for xx, t in [(bx, "0"), (bx+seg, f"{km//2}"), (bx+2*seg, f"{km} km")]:
        ax.text(xx, by + (y1-y0)*0.02, t, fontsize=7, ha="center", clip_on=False)
    ax.annotate("N", xy=(0.93, 0.96), xytext=(0.93, 0.86), xycoords="axes fraction", ha="center",
                fontsize=10, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.5))

fig, (a, b) = plt.subplots(1, 2, figsize=(11, 8.2), gridspec_kw=dict(width_ratios=[1, 1.15]))
tb = s.total_bounds; pad = 4000
full = (tb[0]-pad, tb[1]-pad, tb[2]+pad, tb[3]+pad)
# Full panel: label only the larger outer LGAs (>= 60 km2); small inner, western and adjoining LGAs
# are labelled in the detail panel instead, so nothing crowds or clips (e.g. Bassendean).
draw(a, full, 20, lambda r: r.geometry.area >= 60e6)
a.set_title("All six sub-regions (29 LGAs)", loc="left")
DETAIL = ["Bayswater","Bassendean","Belmont","Melville","Fremantle","East Fremantle"]  # small LGAs adjoining 1 and 2
ib = s[s["sub"].isin([1, 2]) | s.name.isin(DETAIL)].total_bounds; ip = 1500
inset = (ib[0]-ip, ib[1]-ip, ib[2]+ip, ib[3]+ip)
draw(b, inset, 4, lambda r: True)
b.set_title("Inner, western and adjoining LGAs (dashed box at left)", loc="left")
a.add_patch(Rectangle((inset[0], inset[1]), inset[2]-inset[0], inset[3]-inset[1], fill=False, ec=TEXT, lw=1, ls="--"))
hand = [Patch(fc=STY[k][0], alpha=STY[k][1], hatch=STY[k][2], ec=TEXT, label=f"{k}  {n} ({len(l)})") for k, (n, l) in SUB.items()]
hand.append(Patch(fc="#ECEAE4", ec="white", label="Out of scope (context only, incl. Serpentine-Jarrahdale and Peel)"))
fig.legend(handles=hand, loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.075))
plt.tight_layout(rect=(0, 0.15, 1, 1))
caption(fig, "Figure 2.1.", "The six approved sub-regions of Greater Perth (29 LGAs, each whole in one sub-region). Small inner, western and adjoining LGAs are labelled in the detail panel. MGA2020 Zone 50; generalised to about 60 m.",
        "ABS, ASGS Edition 3 Local Government Areas 2024 [S242]; sub-regions as approved 15 Nov 2026; base map by PERTH-08.")
fig.savefig("fig-2-1-subregions-base.png"); fig.savefig("fig-2-1-subregions-base.svg")
ImageOps.grayscale(Image.open("fig-2-1-subregions-base.png")).save("fig-2-1-subregions-base-greyscale.png")
print(s.groupby("sub").name.apply(list))
