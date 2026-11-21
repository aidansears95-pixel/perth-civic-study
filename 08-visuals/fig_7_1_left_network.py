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
    assert sum(1 for p in r["partners"] if not p.endswith("(S)")) == r["co"], r["org"]
PARTIES = {"The Greens (WA)", "Socialist Alliance WA", "WA Labor"}
for p in PARTIES: G.nodes[p]["party"] = True
G.nodes["WA Labor"]["ref"] = True
print(G.number_of_nodes(), "organisations;", G.number_of_edges(), "distinct links;",
      {k: sum(1 for *_, d in G.edges(data=True) if d["kind"] == k) for k in ["formal", "money", "indirect", "rivalry"]})
with open("data/fig-7-1-edges.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["org_a", "org_b", "tie_type", "label"])
    for u, v, d in sorted(G.edges(data=True)): w.writerow([u, v, d["kind"], d["label"]])

# ---- Table 7.10a: co-hosted events, drawn as organisation-to-event lines (round 3) ----
j0 = next(i for i, l in enumerate(txt) if l.startswith("**Table 7.10a"))
EV_NAME = {"Greens (WA)": "The Greens (WA)", "IPAN": "IPAN (WA)", "CPA-WA": "CPA – Perth Branch", "XR WA": "Extinction Rebellion WA",
           "Voices for Climate Collective": "Grandparents for Climate Action / Voices for Climate"}
def host(h):
    h = h.strip()
    if h.lower().startswith("peace networks"): return "Peace networks (MAPW, Reject AUKUS Rockingham, Tender Comrades)"
    h = re.sub(r"\s*\((?:teachers'|healthcare) group\)|\s*\(promoted by [^)]*\)", "", h).strip()
    return EV_NAME.get(h, h)
events = []
for l in txt[j0 + 1:]:
    if l.startswith("| #") or l.startswith("|---"): continue
    if not l.startswith("|"):
        if events: break
        continue
    c = [x.strip() for x in l.strip("|").split("|")]
    events.append(dict(id=c[0], date=c[1], hosts=[host(h) for h in c[3].split(";")]))
assert len(events) == 12, len(events)
# the event lists must reproduce every co-host partner set in Table 7.10b
co = {r["org"]: set() for r in rows}
for e in events:
    for a in e["hosts"]:
        assert a in co, ("host not in Table 7.10b", a)
        co[a] |= set(e["hosts"]) - {a}
for r in rows:
    assert co[r["org"]] == {p for p in r["partners"] if not p.endswith("(S)")}, r["org"]
D = nx.Graph()
for n, d in G.nodes(data=True): D.add_node(n, **d)
for u, v, d in G.edges(data=True):
    if d["kind"] != "indirect": D.add_edge(u, v, **d)
for e in events:
    D.add_node(e["id"], kind="event", label=f'{e["id"]} {e["date"]}')
    for h in e["hosts"]: D.add_edge(sh(h), e["id"], kind="indirect", label="")
print(D.number_of_nodes() - len(events), "organisations and", len(events), "events drawn;", D.number_of_edges(), "lines")
with open("data/fig-7-1-event-hosts.csv", "w", newline="") as f:  # what the squares and their lines show
    w = csv.writer(f); w.writerow(["event", "date_2026", "host_organisation"])
    for e in events:
        for h in e["hosts"]: w.writerow([e["id"], e["date"], h])

network_figure(D, G, "fig-7-1-left-network", parties=PARTIES,
    title="Most documented left-side links come from twelve shared public events (Jul–Nov 2026);\n"
          "structural ties form separate small clusters",
    side_title="Link count by organisation, by tie type (Table 7.10b)",
    side_note="Distinct linked organisations per organisation, exactly as in Table 7.10b (co-host partners plus structural ties; "
              "the one structural tie that is a disclosed gift, ETU WA to The Greens (WA), is shown as money). Bar scale is shared "
              "with Figure 6.1 (maximum 14). Counts describe public co-hosting and documented ties only; they are not a measure of "
              "size, influence or importance. One event (E7, 6 Oct) gives each of its eight co-hosts seven co-host partners.",
    used={"formal", "money", "indirect"},
    footnote="† Peace networks (MAPW, Reject AUKUS Rockingham, Tender Comrades).  ‡ Grandparents for Climate Action / Voices for Climate.  "
             "Squares are the co-hosted events in Table 7.10a (E1–E11 and E6b, 2026). Not drawn, as in 7.10 (not counted there): "
             "promotion-only links (UnionsWA, CPA-WA, Red Flag), venue-only links, and the documented divergence between MUA WA and "
             "Stop AUKUS WA. Organisations only; individuals are named only in public roles in the text and are not nodes. "
             "Inclusion is not a label (Section 7 scope note).",
    cap_label="Figure 7.1.",
    cap_text="Left-side connection network, organisation level, as at 15 November 2026 (AWST): co-hosted public events "
             "(Table 7.10a, E1–E11 and E6b, Jul–Nov 2026) and structural ties listed in Section 7.10; link counts as in Table 7.10b. "
             "Section 6 did not record co-hosted events, so link counts are not comparable between Figures 6.1 and 7.1. "
             "Descriptive only, from public sources. Same method, styling and sidebar scale as Figure 6.1. KQ6.",
    cap_source="Section 7.10, Tables 7.10a and 7.10b [S035][S081][S049][S109][S042][S075][S034][S116][S033][S099][S032][S043][S113]; "
               "structural ties [S089][S149][S044][S088][S030][S156][S123][S127][S087][S073].",
    net_h=4.75)
