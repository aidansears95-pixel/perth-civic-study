"""Figure 6.1 - right-side connection network (organisation level), redraw invited in Section 6.6.
Data: final draft Section 6.6 'Documented links re-checked or updated on 15 November 2026' (lines ~1303-1313),
with amounts on money links from Section 6.10 (FY2024-25 AEC returns [S073]). No new data.
Excluded by method (same as Figure 7.1): person nodes. The 6.6 row 'Liberal Party (WA) - Jonathan Huston MLA
(documented rupture)' links a party to a person, so it is footnoted, not drawn."""
import networkx as nx
from network_common import *

G = nx.Graph()
PARTIES = ["Liberal Party (WA)", "Nationals WA", "Shooters, Fishers and Farmers", "One Nation WA",
           "One Nation (national)", "WA Labor"]
def e(u, v, kind, label="", giver=None):
    G.add_edge(u, v, kind=kind, label=label, giver=giver or u)
L = "Liberal Party (WA)"
e(L, "WA Young Liberals", "formal", "youth wing")
for ae in ["The 500 Club Inc.", "Liberal Party of WA Pty Ltd", "Sir Charles Court Foundation"]:
    e(L, ae, "formal", "associated entity")
e("CME WA", L, "money", "$27,500 subscription")
e("AREEA", L, "money", "$60,000")
e("Australian Capital Equity", L, "money", "$200,000")
e("WA Shooting Association", L, "money", "$32,200")
e("WA Shooting Association", "Nationals WA", "money", "$28,500")
e("SSAA (WA)", "Nationals WA", "money", "$55,000")
e("Federation of Hunting Clubs", "Shooters, Fishers and Farmers", "money", "$30,000")
e("Australian Capital Equity", "WA Labor", "money", "$200,000")
e(L, "One Nation WA", "rivalry", "rivalry / competition")
e("One Nation (national)", "One Nation WA", "formal", "national to state")
for p in PARTIES: G.nodes[p]["party"] = True
G.nodes["WA Labor"]["ref"] = True
assert G.number_of_nodes() == 16 and G.number_of_edges() == 14, (G.number_of_nodes(), G.number_of_edges())

pos = layout(G)
OFF = {}
fig = plt.figure(figsize=(13.5, 9.6))
ax = fig.add_axes([0.03, 0.30, 0.64, 0.64]); sb = fig.add_axes([0.70, 0.30, 0.27, 0.64])
draw_network(ax, G, pos, OFF)
sidebar(sb, G, "Link count by organisation",
        "Distinct linked organisations per node, counted from the Section 6.6 link table (all four tie types). "
        "Bar scale is shared with Figure 7.1 (maximum 14). Counts describe documented public ties only; "
        "they are not a measure of size, influence or importance.")
fig.text(0.03, 0.965, "Documented right-side links cluster around the Liberal Party (WA) and its associated entities, "
         "with a smaller shooting-sports money cluster", fontsize=11)
legend(fig, {"formal", "money", "rivalry"}, y=0.135)
fig.text(0.03, 0.118, "Not drawn: the documented rupture between the Liberal Party (WA) and the member for Nedlands "
         "(Independent since 25 June 2026) [S190][S191], because both network figures show organisations only. "
         "CCIWA, UDIA, Property Council, REIWA, Recfishwest, RSL, brigades\nand churches have no documented formal or money "
         "link in the returns reviewed (6.6) and are omitted for that reason only. Bipartisan donors are not part of a command "
         "structure (6.6, 6.10).", fontsize=7.6, color=CAPTION)
caption(fig, "Figure 6.1.", "Right-side connection network, organisation level, as at 15 November 2026 (AWST): documented formal, disclosed-money "
        "and rivalry links from Section 6.6, with FY2024–25 amounts from Section 6.10.\nDescriptive only; a link is drawn only where a public "
        "source records it. Drawn with the same method, styling and sidebar scale as Figure 7.1. KQ5.",
        "Section 6.6 link table; Section 6.10 (AEC FY2024–25 party, associated-entity and donor returns) [S073][S188][S196][S026][S185]; "
        "redraw of Edition 4 Figure 6.1 by PERTH-08.", y=0.012)
save_all(fig, "fig-6-1-right-network")
for n, k in sorted(dict(G.degree()).items(), key=lambda kv: -kv[1]): print(k, n)
