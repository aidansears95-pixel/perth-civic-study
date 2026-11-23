"""Figure 8.7 - sector opportunity matrix (Amendment A2): Demand against Ease of entry, circle area = Network value,
label = total /25. Data: Table 8.7b in PERTH-09's newest draft, parsed at run time (a2_common.py); totals asserted.
Sectors only; no business or person named. Conditions of the market, not investment advice. Drawn at the A4 text width."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from classic_formal import *
from a2_common import sectors, SRC
from network_common import _place

SHORT = [("Housing trades", "Housing trades"), ("Hospitality, food-led", "Food-led hospitality and catering"),
         ("Defence-adjacent", "Defence-adjacent local services"), ("Professional services", "Professional services"),
         ("Care economy", "Care economy"), ("Security services", "Security services"), ("Clean-energy", "Clean-energy installation"),
         ("Alcohol-led", "Alcohol-led hospitality"), ("Mining and resources", "Mining and resources services"),
         ("Defence and advanced", "Defence supply chain (direct)"), ("Gambling", "Gambling")]
short = lambda n: next((b for a, b in SHORT if n.startswith(a)), n.split(" (")[0][:34])
S = sectors(); print(len(S), "sectors from", SRC)
W = PRINT_WIDTH_IN
fig = plt.figure(figsize=(W, 6.3)); ax = fig.add_axes([0.09, 0.30, 0.86, 0.60])
ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5)
ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6)); ax.tick_params(labelsize=7)
ax.set_xlabel("Ease of entry (5 = cheap and fast to start)", fontsize=7.4); ax.set_ylabel("Demand (5 = WA shortage or growth evidence)", fontsize=7.4)
ax.grid(True, color=RULE, lw=0.5); ax.set_axisbelow(True)
ax.axhline(3, color=CAPTION, lw=0.6, ls=(0, (3, 2))); ax.axvline(3, color=CAPTION, lw=0.6, ls=(0, (3, 2)))
# separate coincident points slightly, same rule for all
seen = {}; pos = {}
for s in S:
    k = (s["Ease"][0], s["Demand"][0]); n = seen.get(k, 0); seen[k] = n + 1
    pos[s["name"]] = (k[0] + 0.14 * n, k[1] - 0.10 * n)
fig.canvas.draw(); T = ax.transData; px = fig.dpi / 72; blocks = []; items = []
for s in S:
    x, y = pos[s["name"]]; area = 40 + 42 * s["Network"][0]
    assessed = s["Demand"][1] or s["Ease"][1]
    ax.scatter([x], [y], s=area, c=CAPTION, alpha=0.35 if assessed else 0.6, edgecolors=TEXT, linewidths=0.7,
               linestyle=(0, (2, 1.5)) if assessed else "-", zorder=3)
    cx, cy = T.transform((x, y)); r = np.sqrt(area) / 2 * px
    blocks.append(matplotlib.transforms.Bbox([[cx - r, cy - r], [cx + r, cy + r]]))
    rr = np.sqrt(area) / 2 + 1.5
    cands = [(rr + 1, 0, "left", "center"), (-rr - 1, 0, "right", "center"), (0, rr, "center", "bottom"), (0, -rr, "center", "top"),
             (rr, rr, "left", "bottom"), (-rr, rr, "right", "bottom"), (rr, -rr, "left", "top"), (-rr, -rr, "right", "top")]
    items.append(dict(text=f"{short(s['name'])} ({s['total']:g})", xy=(x, y), cands=cands,
                      kw=dict(fontsize=6.5, color=TEXT, zorder=6, bbox=dict(boxstyle="round,pad=0.1", fc=BG, ec="none", alpha=0.9))))
_place(fig, ax, items, blocks, [])
for t, (xx, yy, ha) in {"higher demand, easier entry": (5.42, 5.42, "right"), "higher demand, harder entry": (0.58, 5.42, "left"),
                        "lower demand, easier entry": (5.42, 0.58, "right"), "lower demand, harder entry": (0.58, 0.58, "left")}.items():
    ax.text(xx, yy, t, fontsize=6.3, color=CAPTION, style="italic", ha=ha, va="top" if yy > 3 else "bottom")
fig.text(0.02, 0.975, wrap_to("Housing trades, food-led hospitality and defence-adjacent services combine strong demand with "
         "moderate entry costs; the direct defence supply chain and clean-energy installation have strong demand but harder entry", 8.6, W - 0.3), fontsize=8.6, va="top")
fig.text(0.02, 0.205, wrap_to("Circle area = Network value (contact with households, councils and other businesses). Label = total of the five "
         "Table 8.7b criteria (Demand, Ease, Network, Durability, Policy resilience), out of 25. Dashed circle = Demand or Ease is an "
         "assessment (no direct public source; Low confidence for that score). Points with identical scores are offset slightly. "
         "Best sub-region for each sector is in Table 8.7b, read from Tables 3.3b and 3.3c (industry divisions are proxies for the sectors).", 6.3, W - 0.3), fontsize=6.3, color=CAPTION, va="top")
fig.text(0.02, 0.115, wrap_to("Figure 8.7.  Sector opportunity scan (Amendment A2), re-scored 23 November 2026 (AWST) against the 29-council industry and "
         "business-count tables: sector types only, scored on the published rubric. Conditions of the market, not investment, legal or "
         "tax advice. KQ8, KQ3, KQ9.", 7.4, W - 0.3), fontsize=7.4, style="italic", color=CAPTION, va="top")
fig.text(0.02, 0.012, wrap_to("Source: Section 8.7, Table 8.7b (Jobs and Skills Australia 2026 shortage list; WA Workforce Strategy 2026–2030; "
         "Henderson Defence Precinct; Small Business Development Corporation; Census 2021 industry of employment and ABS business counts, "
         "Tables 3.3b and 3.3c; sources as cited in the table).", 6.3, W - 0.3),
         fontsize=6.3, color=CAPTION, va="bottom")
save_all(fig, "fig-8-7-sector-matrix")
