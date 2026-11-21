"""Shared method for Figures 6.1 and 7.1 (organisation-level connection networks).
Both figures MUST be drawn with this module so they compare fairly (Amendment A1 to Note 1.12):
same layout logic, node and edge styling, size scale, and link-count sidebar scale.
Nodes are organisations only. No person nodes, no person-level centrality.
Neutral node fills on both sides: one tint for registered parties, white for every other organisation.
No priority/strength/medium marks (▲ ● ◐) are placed on any node in either figure."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, networkx as nx, numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from classic_formal import *

PARTY_FILL, ORG_FILL = "#E8DDD0", "#FFFFFF"
MAX_LINKS = 14            # shared sidebar scale (largest count in either figure, Table 7.10b)
TIE_LABEL = {"formal": "Formal / structural tie (affiliation, membership, associated entity, publisher, co-counsel)",
             "money": "Disclosed money (arrow: giver to recipient; amount as in the text)",
             "indirect": "Indirect: co-hosted public event (shared host list, not a structural tie)",
             "rivalry": "Documented rivalry or competition (as listed in the section's link table)"}

def node_size(n):  # same area scale on both figures
    return 90 + 55 * n

def relax(p, dmin, iters=400):
    """Push apart any two nodes closer than dmin (label-overlap removal); same rule for both figures."""
    keys = list(p); xy = np.array([p[k] for k in keys], float)
    for _ in range(iters):
        moved = False
        for i in range(len(keys)):
            d = xy - xy[i]; dist = np.hypot(d[:, 0], d[:, 1]); dist[i] = np.inf
            for j in np.where(dist < dmin)[0]:
                push = (dmin - dist[j]) / 2 * (d[j] / (dist[j] + 1e-9)); xy[j] += push; xy[i] -= push; moved = True
        if not moved: break
    return {k: xy[n] for n, k in enumerate(keys)}

def layout(G, seed=7, dmin=0.5):
    """Largest component by a seeded force-directed (Fruchterman-Reingold) layout in the upper area; smaller components in a row beneath."""
    comps = sorted(nx.connected_components(G), key=lambda c: (-len(c), sorted(c)[0]))
    pos = {}
    main = G.subgraph(comps[0])
    p = nx.spring_layout(main, k=2.2 / np.sqrt(main.number_of_nodes()), iterations=800, seed=seed, scale=1.0)
    p = relax(p, dmin)
    xy = np.array(list(p.values())); lo, hi = xy.min(0), xy.max(0)
    for k, v in p.items():  # fit main component to the upper area
        pos[k] = np.array([-1.15 + 2.3 * (v[0] - lo[0]) / (hi[0] - lo[0]), -0.62 + 1.75 * (v[1] - lo[1]) / (hi[1] - lo[1])])
    big = [c for c in comps[1:] if len(c) > 2]; pairs = [c for c in comps[1:] if len(c) == 2]
    # Clusters of 3+ organisations in a row along the bottom-left; two-organisation pairs stacked at bottom-right,
    # with labels set outside each pair so they never collide. Same rule in both figures.
    xr = 0.25 if pairs else 1.15
    if big:
        wts = np.array([len(c) for c in big], float); ws = (xr + 1.15) * wts / wts.sum(); x = -1.15
        for c, w in zip(big, ws):
            cx = x + w / 2; x += w
            q = relax(nx.spring_layout(G.subgraph(c), seed=seed, iterations=500, scale=1.0), dmin)
            xy = np.array(list(q.values())); lo, hi = xy.min(0), xy.max(0); span = np.where(hi - lo == 0, 1, hi - lo)
            for k, v in q.items():
                pos[k] = np.array([cx + ((v[0] - lo[0]) / span[0] - 0.5) * 0.75 * w, -1.1 + ((v[1] - lo[1]) / span[1] - 0.5) * 0.42])
    for r, c in enumerate(pairs):
        a, b = sorted(c); y = -0.9 - r * 0.16; cx = (xr + 1.15) / 2 if big else 0
        pos[a] = np.array([cx - 0.17, y]); pos[b] = np.array([cx + 0.17, y])
        G.nodes[a]["lab"] = "left"; G.nodes[b]["lab"] = "right"
    return pos

def draw_network(ax, G, pos, label_off=None, edge_labels=True):
    label_off = label_off or {}
    links = dict(G.degree())
    for u, v, d in G.edges(data=True):
        st = LINES[d["kind"]]
        (x1, y1), (x2, y2) = pos[u], pos[v]
        if d["kind"] == "money":
            giver, recip = (u, v) if d.get("giver", u) == u else (v, u)
            (x1, y1), (x2, y2) = pos[giver], pos[recip]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1), zorder=2,
                        arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color=st["color"], lw=st["lw"] * 0.75,
                                        shrinkA=7, shrinkB=11))
        else:
            ax.plot([x1, x2], [y1, y2], color=st["color"], lw=st["lw"] * (0.7 if d["kind"] == "indirect" else 1),
                    ls=st["ls"], zorder=1, alpha=0.75 if d["kind"] == "indirect" else 1)
        if edge_labels and d.get("label"):
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mx, my, d["label"], fontsize=6.2, ha="center", va="center", color=TEXT, style="italic", zorder=5,
                    bbox=dict(boxstyle="round,pad=0.12", fc=BG, ec="none", alpha=0.9))
    for n, (x, y) in pos.items():
        party = G.nodes[n].get("party", False); ref = G.nodes[n].get("ref", False)
        ax.scatter([x], [y], s=node_size(links[n]), c=PARTY_FILL if party else ORG_FILL, edgecolors=TEXT,
                   linewidths=1.0, zorder=3, linestyle="--" if ref else "-")
        side = G.nodes[n].get("lab")
        dx, dy = label_off.get(n, {"left": (-0.045, 0), "right": (0.045, 0)}.get(side, (0, -0.075)))
        ax.text(x + dx, y + dy, f"{n} ({links[n]})", fontsize=7.2, ha={"left": "right", "right": "left"}.get(side, "center"), va="center", zorder=6,
                fontweight="bold" if party else "normal",
                bbox=dict(boxstyle="round,pad=0.12", fc=BG, ec="none", alpha=0.85))
    ax.set_axis_off(); ax.margins(0.06)

def sidebar(ax, G, title, note):
    links = sorted(dict(G.degree()).items(), key=lambda kv: (-kv[1], kv[0]))
    n = len(links); ax.set_xlim(0, 1); ax.set_ylim(n + 1.6, -1.2); ax.set_axis_off()
    ax.text(0, -0.6, title, fontsize=9.5, fontweight="bold", va="center")
    fs = 7.6 if n <= 20 else 6.9
    for i, (org, k) in enumerate(links):
        y = i + 0.5
        ax.add_patch(plt.Rectangle((0, y - 0.32), 0.26 * k / MAX_LINKS, 0.64, fc=CAPTION, alpha=0.55, ec=TEXT, lw=0.4))
        ax.text(0.315, y, f"{k:>2}", fontsize=fs, va="center", ha="right")
        ax.text(0.34, y, org, fontsize=fs, va="center", fontweight="bold" if G.nodes[org].get("party") else "normal")
        ax.plot([0, 1], [y + 0.5, y + 0.5], color=RULE, lw=0.4)
    ax.text(0, n + 1.2, note, fontsize=7, color=CAPTION, va="top", wrap=True)

def legend(fig, used, y=0.155):
    h = []
    for k in ["formal", "money", "indirect", "rivalry"]:
        st = LINES[k]
        lab = TIE_LABEL[k] + ("" if k in used else " — none recorded in this section")
        h.append(Line2D([0], [0], color=st["color"], lw=st["lw"] if k != "indirect" else 1.2, ls=st["ls"], label=lab))
    h.append(Patch(fc=PARTY_FILL, ec=TEXT, label="Registered party (WAEC or AEC)"))
    h.append(Patch(fc=ORG_FILL, ec=TEXT, label="Other organisation"))
    h.append(Patch(fc=ORG_FILL, ec=TEXT, ls="--", label="Reference node, context only (WA Labor)"))
    h.append(Line2D([0], [0], marker="o", ls="", mfc=ORG_FILL, mec=TEXT, ms=9, label="Node area and (n) = distinct linked organisations"))
    fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.03, y), ncol=2, frameon=False, fontsize=7.8)
