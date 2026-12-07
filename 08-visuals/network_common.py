"""Shared method for Figures 6.1 and 7.1 (organisation-level connection networks).
Both figures MUST be drawn with this module so they compare fairly (Amendment A1 to Note 1.12):
same page size, layout logic, node and edge styling, size scale, label placement and link-count sidebar scale.
Nodes are organisations only (plus, where a section records them, co-hosted public events as small squares).
No person nodes, no person-level centrality.
Neutral node fills on both sides: one tint for registered parties, white for every other organisation.
No priority/strength/medium marks (▲ ● ◐) are placed on any node in either figure.

Round 3 (21 Nov 2026):
- Figures are drawn at the A4 text width (7.0 in), so every font size below is its printed size (6 pt minimum).
- Co-hosting is drawn as organisation-to-event lines (one square per event), not as a line between every pair of
  co-hosts. The link counts are still the distinct partner organisations of Table 7.10b; only the drawing changes.
- The sidebar splits each count by tie type, so a reader can see what a count is made of.
- Labels are placed by one greedy rule (try nearby positions, keep the one that covers the fewest other labels,
  markers and lines)."""
import os, sys
if os.environ.get("PYTHONHASHSEED") != "0":  # string-hash order reaches the layout (Figure 7.1), so fix it for a
    os.execve(sys.executable, [sys.executable] + sys.argv, {**os.environ, "PYTHONHASHSEED": "0"})  # reproducible export
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, networkx as nx, numpy as np
from collections import Counter
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
from classic_formal import *

PARTY_FILL, ORG_FILL, EVENT_FILL = "#E8DDD0", "#FFFFFF", "#D9D4CC"
MAX_LINKS = 14            # shared sidebar scale (largest count in either figure, Table 7.10b)
W = PRINT_WIDTH_IN        # figure width = A4 text width, so sizes below are printed sizes
FS = dict(title=8.8, node=6.4, edge=6.0, event=6.0, side=6.3, side_head=7.6, legend=6.4, note=6.2, cap=7.4)
KINDS = ["formal", "money", "rivalry", "indirect"]
TIE_LABEL = {"formal": "Structural tie (affiliation, membership,\nassociated entity, publisher, co-counsel)",
             "money": "Disclosed money (arrow: giver to\nrecipient; amount as in the text)",
             "indirect": "Co-hosted public event: a line from\neach named host to the event",
             "rivalry": "Documented rivalry or competition\n(as listed in the section's link table)"}
TIE_SHORT = {"formal": "Structural tie", "money": "Disclosed money", "indirect": "Co-hosted public event",
             "rivalry": "Documented rivalry or competition"}
BAR = {"formal": dict(fc=TEXT, hatch=None, hc=None), "money": dict(fc=STRENGTH, hatch="....", hc="#FFFFFF"),
       "rivalry": dict(fc=PRIORITY, hatch="\\\\\\\\", hc="#FFFFFF"), "indirect": dict(fc="#C9C1B5", hatch=None, hc=None)}
BAR_LABEL = {"formal": "structural", "money": "money", "rivalry": "rivalry", "indirect": "co-hosted event"}

def node_size(n):  # same marker-area scale on both figures (points squared)
    return 16 + 13 * n

def breakdown(G):
    """Distinct linked organisations per organisation, split by tie type. Each pair of organisations carries one
    tie type (asserted when the graph is built), so the parts always add up to the total."""
    return {n: Counter(d["kind"] for _, _, d in G.edges(n, data=True)) for n in G}

def relax(p, dmin, iters=400):
    """Push apart any two nodes closer than dmin (overlap removal); same rule for both figures."""
    keys = list(p); xy = np.array([p[k] for k in keys], float)
    for _ in range(iters):
        moved = False
        for i in range(len(keys)):
            d = xy - xy[i]; dist = np.hypot(d[:, 0], d[:, 1]); dist[i] = np.inf
            for j in np.where(dist < dmin)[0]:
                push = (dmin - dist[j]) / 2 * (d[j] / (dist[j] + 1e-9)); xy[j] += push; xy[i] -= push; moved = True
        if not moved: break
    return {k: xy[n] for n, k in enumerate(keys)}

def crossings(G, p):
    """Number of edge crossings in a drawing (edges sharing a node are not counted)."""
    E = [(u, v) for u, v in G.edges()]; c = 0
    def cr(a, b, q, r):
        d = lambda p1, p2, p3: (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])
        return d(a, b, q) * d(a, b, r) < 0 and d(q, r, a) * d(q, r, b) < 0
    for i in range(len(E)):
        for j in range(i + 1, len(E)):
            if set(E[i]) & set(E[j]): continue
            c += cr(p[E[i][0]], p[E[i][1]], p[E[j][0]], p[E[j][1]])
    return c

def layout(D, seeds=range(1, 31), dmin=0.5, k=2.2):
    """Largest component by a seeded force-directed (Fruchterman-Reingold) layout in the upper area; of seeds 1-30 the
    one with the fewest line crossings is kept (lowest seed on a tie). Smaller components sit in a row beneath
    (clusters of 3+ at left, two-organisation pairs stacked at right). Same rule for both figures."""
    comps = sorted(nx.connected_components(D), key=lambda c: (-len(c), sorted(c)[0]))
    pos = {}
    main = D.subgraph(comps[0])
    best = None
    for sd in seeds:
        q = relax(nx.spring_layout(main, k=k / np.sqrt(main.number_of_nodes()), iterations=800, seed=sd, scale=1.0), dmin)
        c = crossings(main, q)
        if best is None or c < best[0]: best = (c, sd, q)
    seed = best[1]; p = best[2]
    print(f"  layout: seed {seed}, {best[0]} crossing(s) in the main component")
    xy = np.array(list(p.values())); lo, hi = xy.min(0), xy.max(0)
    for n, v in p.items():
        pos[n] = np.array([-1.15 + 2.3 * (v[0] - lo[0]) / (hi[0] - lo[0]), -0.55 + 1.68 * (v[1] - lo[1]) / (hi[1] - lo[1])])
    big = [c for c in comps[1:] if len(c) > 2]; pairs = [c for c in comps[1:] if len(c) == 2]
    xr = 0.3 if pairs else 1.15
    if big:
        wts = np.array([len(c) for c in big], float) ** 1.3; ws = (xr + 1.15) * wts / wts.sum(); x = -1.15
        for c, w in zip(big, ws):
            cx = x + w / 2; x += w
            q = relax(nx.spring_layout(D.subgraph(c), k=1.6 / np.sqrt(len(c)), seed=seed, iterations=500, scale=1.0), dmin)
            xy = np.array(list(q.values())); lo, hi = xy.min(0), xy.max(0); span = np.where(hi - lo == 0, 1, hi - lo)
            for n, v in q.items():
                pos[n] = np.array([cx + ((v[0] - lo[0]) / span[0] - 0.5) * 0.86 * w, -1.13 + ((v[1] - lo[1]) / span[1] - 0.5) * 0.56])
    for r, c in enumerate(pairs):
        a, b = sorted(c); y = -0.86 - r * 0.15; cx = (xr + 1.15) / 2 + 0.05 if big else 0
        pos[a] = np.array([cx - 0.16, y]); pos[b] = np.array([cx + 0.16, y])
        D.nodes[a]["lab"] = "left"; D.nodes[b]["lab"] = "right"
    return pos

# ---------- label placement (same greedy rule for both figures) ----------
def _ov(a, b):
    return max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))

def _clip_len(bb, p, q):
    """Length of segment p-q inside box bb (Liang-Barsky)."""
    (x0, y0), (x1, y1) = p, q; dx, dy = x1 - x0, y1 - y0; t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x0 - bb.x0), (dx, bb.x1 - x0), (-dy, y0 - bb.y0), (dy, bb.y1 - y0)):
        if pp == 0:
            if qq < 0: return 0.0
        else:
            t = qq / pp
            if pp < 0: t0 = max(t0, t)
            else: t1 = min(t1, t)
    return max(0.0, t1 - t0) * np.hypot(dx, dy)

def _place(fig, ax, items, blocks, segs):
    """items: dicts with text, xy, cands [(dx, dy, ha, va)], kw, own (segment ids not to count).
    Keeps, for each item, the candidate that covers the least of: labels already placed, markers, lines, panel edge."""
    r = fig.canvas.get_renderer(); axbb = ax.get_window_extent(r); placed = list(blocks); worst = []
    for it in items:
        best = None
        for k, (dx, dy, ha, va) in enumerate(it["cands"]):
            t = ax.annotate(it["text"], it["xy"], xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, **it["kw"])
            bb = t.get_window_extent(r).expanded(1.03, 1.08)
            pen = 0.6 * k + sum(_ov(bb, p) for p in placed) * 0.8
            pen += sum(_clip_len(bb, a, b) for a, b, sid in segs if sid not in it.get("own", ())) * 2.0
            pen += (max(0, axbb.x0 - bb.x0) + max(0, bb.x1 - axbb.x1) + max(0, axbb.y0 - bb.y0) + max(0, bb.y1 - axbb.y1)) * 40
            if best is None or pen < best[0]:
                if best: best[1].remove()
                best = (pen, t, bb)
            else:
                t.remove()
        placed.append(best[2])
        if best[0] > 25: worst.append((round(best[0]), it["text"]))
    if worst: print("  label placement, highest residual overlap:", sorted(worst, reverse=True)[:6])

def draw_network(fig, ax, D, pos, counts):
    """D: display graph (organisations, optional event nodes with kind='event'). counts: distinct linked
    organisations per organisation (the sidebar figure), shown as (n) and as node area."""
    xy = np.array(list(pos.values())); lo, hi = xy.min(0), xy.max(0); pad = (hi - lo) * np.array([0.07, 0.07])
    ax.set_xlim(lo[0] - pad[0], hi[0] + pad[0]); ax.set_ylim(lo[1] - pad[1], hi[1] + pad[1]); ax.set_axis_off()
    is_ev = lambda n: D.nodes[n].get("kind") == "event"
    rad = {n: (np.sqrt(36) if is_ev(n) else np.sqrt(node_size(counts[n]))) / 2 for n in D}  # marker radius, points
    for u, v, d in D.edges(data=True):
        st = LINES[d["kind"]]; (x1, y1), (x2, y2) = pos[u], pos[v]
        if d["kind"] == "money":
            g, rc = (u, v) if d.get("giver", u) == u else (v, u); (x1, y1), (x2, y2) = pos[g], pos[rc]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1), zorder=2,
                        arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25", color=st["color"], lw=st["lw"] * 0.6,
                                        shrinkA=rad[g] + 1, shrinkB=rad[rc] + 1.5))
        else:
            ind = d["kind"] == "indirect"
            ax.plot([x1, x2], [y1, y2], color=st["color"], lw=st["lw"] * (0.55 if ind else 0.85), ls=(0, (3, 2)) if st["ls"] == "--" else "-",
                    zorder=1, alpha=0.8 if ind else 1)
    for n, (x, y) in pos.items():
        if is_ev(n):
            ax.scatter([x], [y], s=36, marker="s", c=EVENT_FILL, edgecolors=TEXT, linewidths=0.6, zorder=3)
        else:
            party = D.nodes[n].get("party", False); ref = D.nodes[n].get("ref", False)
            ax.scatter([x], [y], s=node_size(counts[n]), c=PARTY_FILL if party else ORG_FILL, edgecolors=TEXT,
                       linewidths=0.7, zorder=3, linestyle=(0, (2, 1.5)) if ref else "-")
    fig.canvas.draw()
    T = ax.transData; r = fig.canvas.get_renderer(); px = fig.dpi / 72
    blocks = []
    for n in D:  # node markers as boxes
        cx, cy = T.transform(pos[n]); rr = rad[n] * px
        blocks.append(matplotlib.transforms.Bbox([[cx - rr, cy - rr], [cx + rr, cy + rr]]))
    segs = [(T.transform(pos[u]), T.transform(pos[v]), frozenset((u, v))) for u, v in D.edges()]
    box = dict(boxstyle="round,pad=0.10", fc=BG, ec="none", alpha=0.9)
    items = []
    for u, v, d in D.edges(data=True):  # edge labels first: they can only sit on their own line
        if not d.get("label"): continue
        p, q = np.array(pos[u]), np.array(pos[v])
        dv = (T.transform(q) - T.transform(p)) / px; nv = np.array([-dv[1], dv[0]]) / (np.hypot(*dv) + 1e-9)
        if nv[1] < 0: nv = -nv
        cands = [(float((t - 0.5) * dv[0]), float((t - 0.5) * dv[1]), "center", "center") for t in (0.5, 0.4, 0.6, 0.32, 0.68, 0.25, 0.75)]
        cands += [(float(sg * 6 * nv[0]), float(sg * 6 * nv[1]), "center", "bottom" if sg > 0 else "top") for sg in (1, -1)]
        items.append(dict(text=d["label"], xy=tuple(p + 0.5 * (q - p)), own={frozenset((u, v))}, cands=cands,
                          kw=dict(fontsize=FS["edge"], style="italic", color=TEXT, zorder=5, bbox=box)))
    order = sorted(D, key=lambda n: (is_ev(n), -counts.get(n, 0), n))
    for n in order:
        rr = rad[n] + 1.2; dd = rr * 0.72
        C = {"below": (0, -rr, "center", "top"), "above": (0, rr, "center", "bottom"), "right": (rr + 0.8, 0, "left", "center"),
             "left": (-rr - 0.8, 0, "right", "center"), "br": (dd, -dd, "left", "top"), "bl": (-dd, -dd, "right", "top"),
             "ar": (dd, dd, "left", "bottom"), "al": (-dd, dd, "right", "bottom"),
             "below2": (0, -rr - 5, "center", "top"), "above2": (0, rr + 5, "center", "bottom"),
             "right2": (rr + 6, 0, "left", "center"), "left2": (-rr - 6, 0, "right", "center"),
             "br2": (dd + 5, -dd - 5, "left", "top"), "bl2": (-dd - 5, -dd - 5, "right", "top"),
             "ar2": (dd + 5, dd + 5, "left", "bottom"), "al2": (-dd - 5, dd + 5, "right", "bottom")}
        pref = ["below", "above", "right", "left", "br", "bl", "ar", "al", "below2", "above2",
                "right2", "left2", "br2", "bl2", "ar2", "al2"]
        side = D.nodes[n].get("lab")
        if side: pref = [side] + [c for c in pref if c != side]
        own = {s[2] for s in segs if n in s[2]}
        if is_ev(n):
            txt = D.nodes[n]["label"]; kw = dict(fontsize=FS["event"], color=TEXT, zorder=6, bbox=box)
        else:
            party = D.nodes[n].get("party", False)
            txt = f"{n} ({counts[n]})"; kw = dict(fontsize=FS["node"], color=TEXT, zorder=6, fontweight="bold" if party else "normal", bbox=box)
        items.append(dict(text=txt, xy=tuple(pos[n]), cands=[C[c] for c in pref], kw=kw, own=set()))
    _place(fig, ax, items, blocks, segs)

def sidebar(ax, G, parties, title, note):
    """Link count per organisation in two columns, each bar split by tie type, on the shared scale (MAX_LINKS)."""
    parts = breakdown(G); counts = {n: sum(c.values()) for n, c in parts.items()}
    orgs = sorted(counts, key=lambda n: (-counts[n], n)); rows = -(-len(orgs) // 2)
    ax.set_xlim(0, 2.08); ax.set_ylim(rows + 0.2, -2.2); ax.set_axis_off()
    ax.text(0, -1.55, title, fontsize=FS["side_head"], fontweight="bold", va="center")
    used = [k for k in KINDS if any(parts[n][k] for n in orgs)]
    x = 0
    for k in used:  # inline key
        b = BAR[k]
        ax.add_patch(Rectangle((x, -0.85), 0.05, 0.6, fc=b["fc"], ec=TEXT, lw=0.3, hatch=b["hatch"], hatchcolor=b["hc"] or TEXT))
        x += 0.065; t = ax.text(x, -0.55, BAR_LABEL[k], fontsize=FS["side"], va="center"); x += 0.03 + 0.0105 * len(BAR_LABEL[k]) + 0.06
    BW = 0.36  # bar width for MAX_LINKS
    for i, org in enumerate(orgs):
        col, row = divmod(i, rows); x0 = col * 1.06; y = row + 0.5
        xs = x0
        for k in KINDS:
            n = parts[org][k]
            if not n: continue
            w = BW * n / MAX_LINKS; b = BAR[k]
            ax.add_patch(Rectangle((xs, y - 0.34), w, 0.68, fc=b["fc"], ec=TEXT, lw=0.3, hatch=b["hatch"], hatchcolor=b["hc"] or TEXT))
            xs += w
        ax.text(x0 + BW + 0.055, y, f"{counts[org]}", fontsize=FS["side"], va="center", ha="right")
        ax.text(x0 + BW + 0.075, y, org, fontsize=FS["side"], va="center", fontweight="bold" if org in parties else "normal")
        ax.plot([x0, x0 + 1.0], [y + 0.5, y + 0.5], color=RULE, lw=0.35)
    return note

def legend(fig, used, y, has_events):
    h = []
    for k in KINDS:
        st = LINES[k]
        lab = TIE_LABEL[k] if k in used else TIE_SHORT[k] + "\n— none recorded in this section"
        if k == "money":
            h.append(Line2D([0], [0], color=st["color"], lw=st["lw"] * 0.6, ls="-", marker=">", markevery=[1], ms=3.5, label=lab))
        else:
            h.append(Line2D([0], [0], color=st["color"], lw=st["lw"] * (0.55 if k == "indirect" else 0.85), ls=(0, (3, 2)) if st["ls"] == "--" else "-", label=lab))
    if has_events:
        h.append(Line2D([0], [0], marker="s", ls="", mfc=EVENT_FILL, mec=TEXT, ms=5,
                        label="Co-hosted public event (number and date\nas in the section's event table)"))
    h.append(Patch(fc=PARTY_FILL, ec=TEXT, lw=0.6, label="Registered party (WAEC or AEC)"))
    h.append(Patch(fc=ORG_FILL, ec=TEXT, lw=0.6, label="Other organisation"))
    h.append(Patch(fc=ORG_FILL, ec=TEXT, lw=0.6, ls=(0, (2, 1.5)), label="Reference node, context only (WA Labor)"))
    h.append(Line2D([0], [0], marker="o", ls="", mfc=ORG_FILL, mec=TEXT, ms=6, label="Circle area and (n) = distinct linked organisations"))
    fig.legend(handles=h, loc="upper left", bbox_to_anchor=(0.02, y), ncol=3, frameon=False, fontsize=FS["legend"],
               handlelength=2.2, handletextpad=0.5, columnspacing=1.0, labelspacing=0.7, borderaxespad=0)

def network_figure(D, G, stem, *, parties, title, side_title, side_note, used, footnote, cap_label, cap_text, cap_source,
                   net_h=4.6, dmin=0.5, k=2.2):
    """One page-width figure: network, two-column sidebar, legend, notes. Same for 6.1 and 7.1.
    CR-019 F11: no in-chart headline (title kept in the call for reference only) and no caption or source block;
    caption() records them for the assembler, which sets them as text under the image (Appendix G)."""
    counts = dict(G.degree()); rows = -(-G.number_of_nodes() // 2); RH = 0.112
    has_events = any(D.nodes[n].get("kind") == "event" for n in D)
    tw = W - 0.25
    snote = wrap_to(side_note, FS["note"], tw); foot = wrap_to(footnote, FS["note"], tw)
    lh = lambda t, fs: (t.count("\n") + 1) * fs * 1.22 / 72 + 0.08
    blocks = [("top", 0.10), ("net", net_h), ("gap", 0.06), ("side", 0.34 + rows * RH),
              ("snote", lh(snote, FS["note"])), ("legend", 0.80), ("foot", lh(foot, FS["note"]))]
    H = sum(h for _, h in blocks); fig = plt.figure(figsize=(W, H)); y = H; at = {}
    for name, h in blocks: y -= h; at[name] = (y / H, h / H)
    top = lambda b: at[b][0] + at[b][1] - 0.03 / H
    ax = fig.add_axes([0.01, at["net"][0], 0.98, at["net"][1]])
    pos = layout(D, dmin=dmin, k=k)
    draw_network(fig, ax, D, pos, counts)
    sb = fig.add_axes([0.02, at["side"][0], 0.96, at["side"][1]])
    sidebar(sb, G, parties, side_title, side_note)
    fig.text(0.02, top("snote"), snote, fontsize=FS["note"], color=CAPTION, va="top")
    legend(fig, used, top("legend"), has_events)
    fig.text(0.02, top("foot"), foot, fontsize=FS["note"], color=CAPTION, va="top")
    caption(fig, cap_label, cap_text, cap_source)
    save_all(fig, stem)
    return fig, pos
