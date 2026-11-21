"""Figure 7.1 - left-side connection network (organisation level), under Amendment A1 to Note 1.12
(01-editor/kickoff-brief.md, approved 17 Nov 2026) and Note 1.18.
Data: 05-left-landscape/section-7-left-landscape.md (as updated by merged PR #8): Table 7.10b (link counts and partners),
Table 7.10a (co-hosted events E1-E11) and the 'Structural ties' list in 7.10. Parsed at run time; counts asserted
against Table 7.10b. No new data. Same method, styling and sidebar scale as Figure 6.1 (network_common.py).
Not drawn, as in 7.10: promotion-only links, venue-only links, and the documented divergence (MUA WA / Stop AUKUS WA),
none of which 7.10 counts. Organisations only; no person nodes; no marks, colours or labels that rank any group as a
target, threat or priority. No ongoing-monitoring element (Note 1.18)."""
import re, csv, networkx as nx
from network_common import *

SRC = "../05-left-landscape/section-7-left-landscape.md"
txt = open(SRC, encoding="utf-8").read().splitlines()
i0 = next(i for i, l in enumerate(txt) if l.startswith("**Table 7.10b"))
rows = []
for l in txt[i0 + 1:]:
    if l.startswith("| Organisation") or l.startswith("|---"): continue
    if not l.startswith("|"):
        if rows: break
        continue
    c = [x.strip() for x in l.strip("|").split("|")]
    rows.append(dict(org=c[0], ev=c[1], co=int(c[2]), st=int(c[3]), tot=int(c[4]),
                     partners=[p.strip() for p in c[5].split(";")]))
SHORT = {"Peace networks (MAPW, Reject AUKUS Rockingham, Tender Comrades)": "Peace networks †",
         "Grandparents for Climate Action / Voices for Climate": "Grandparents / Voices for Climate ‡",
         "Boorloo Activist Centre (hub)": "Boorloo Activist Centre (hub)"}
sh = lambda n: SHORT.get(n, n)
LABEL = {frozenset(k): v for k, v in {
    ("Socialist Alliance WA", "Green Left"): "publisher link (CLAIM)",
    ("Socialist Alliance WA", "Boorloo Activist Centre (hub)"): "branch address",
    ("WA Socialists", "Socialist Alternative"): "“-led” (CLAIM)",
    ("HRLC", "SCALES"): "co-counsel",
    ("Community Legal WA", "Circle Green"): "member centre", ("Community Legal WA", "SCALES"): "member centre",
    ("Community Legal WA", "Street Law Centre WA"): "member centre",
    ("Make Renting Fair WA", "Circle Green"): "member", ("Boorloo Aboriginal Alliance", "ALSWA"): "member",
    ("UnionsWA", "WA Labor"): "associated entity"}.items()}
MONEY = {frozenset(("ETU WA", "The Greens (WA)")): ("ETU WA", "$2,500 gift")}
G = nx.Graph()
for r in rows:
    G.add_node(sh(r["org"]))
    for p in r["partners"]:
        s = p.endswith("(S)"); p = p.replace("(S)", "").strip()
        key = frozenset((r["org"], p))
        if key in MONEY: kind, lab, giver = "money", MONEY[key][1], MONEY[key][0]
        elif s: kind, lab, giver = "formal", LABEL.get(key, ""), None
        else: kind, lab, giver = "indirect", "", None
        u, v = sh(r["org"]), sh(p)
        if G.has_edge(u, v): assert G[u][v]["kind"] == kind, (u, v); continue
        G.add_edge(u, v, kind=kind, label=lab, giver=sh(giver) if giver else u)
deg = dict(G.degree())
for r in rows:  # every count must equal Table 7.10b
    assert deg[sh(r["org"])] == r["tot"], (r["org"], deg[sh(r["org"])], r["tot"])
    assert sum(1 for p in r["partners"] if p.endswith("(S)")) == r["st"], r["org"]
for p in ["The Greens (WA)", "Socialist Alliance WA", "WA Labor"]: G.nodes[p]["party"] = True
G.nodes["WA Labor"]["ref"] = True
print(G.number_of_nodes(), "nodes;", G.number_of_edges(), "edges;",
      {k: sum(1 for *_, d in G.edges(data=True) if d["kind"] == k) for k in ["formal", "money", "indirect", "rivalry"]})
with open("data/fig-7-1-edges.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["org_a", "org_b", "tie_type", "label"])
    for u, v, d in sorted(G.edges(data=True)): w.writerow([u, v, d["kind"], d["label"]])

pos = layout(G)
fig = plt.figure(figsize=(13.5, 9.6))
ax = fig.add_axes([0.03, 0.30, 0.64, 0.64]); sb = fig.add_axes([0.70, 0.30, 0.27, 0.64])
draw_network(ax, G, pos)
sidebar(sb, G, "Link count by organisation (Table 7.10b)",
        "Distinct linked organisations per node, exactly as in Table 7.10b (co-hosts plus structural ties). Bar scale is shared "
        "with Figure 6.1 (maximum 14). Counts describe public co-hosting and documented ties only; they are not a measure of "
        "size, influence or importance. One shared event (E7, 6 Oct) links all eight of its co-hosts.")
fig.text(0.03, 0.965, "Documented left-side links are mostly shared public events in Jul–Nov 2026, with separate small clusters "
         "of structural ties", fontsize=11)
legend(fig, {"formal", "money", "indirect"}, y=0.135)
fig.text(0.03, 0.118, "† Peace networks (MAPW, Reject AUKUS Rockingham, Tender Comrades).  ‡ Grandparents for Climate Action / Voices for Climate.  "
         "Not drawn, as in 7.10 (not counted there): promotion-only links (UnionsWA, CPA-WA, Red Flag), venue-only links,\nand the "
         "documented divergence between MUA WA and Stop AUKUS WA. Organisations only; individuals are named only in public roles in the text "
         "and are not nodes. Inclusion is not a label (Section 7 scope note).", fontsize=7.6, color=CAPTION)
caption(fig, "Figure 7.1.", "Left-side connection network, organisation level, as at 15 November 2026 (AWST): co-hosted public events "
        "(Table 7.10a, E1–E11, Jul–Nov 2026) and structural ties listed in Section 7.10; link counts as in Table 7.10b.\nDescriptive only, "
        "from public sources; drawn with the same method, styling and sidebar scale as Figure 6.1. KQ6.",
        "Section 7.10, Tables 7.10a and 7.10b [S035][S081][S049][S109][S042][S075][S034][S116][S033][S099][S032][S043][S113]; "
        "structural ties [S089][S149][S044][S088][S030][S156][S123][S127][S087][S073].", y=0.012)
save_all(fig, "fig-7-1-left-network")
