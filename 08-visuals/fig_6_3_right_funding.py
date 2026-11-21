"""Figure 6.3 - right-side funding: (a) party and associated-entity total receipts FY2024-25; (b) Liberal (WA)
itemised receipts by category. Data: final draft Section 6.10 tables (AEC FY2024-25 returns, CSVs downloaded
7 Nov 2026 [S073]). Figures printed exactly as in 6.10. Two values are derived by subtraction and labelled so:
the 'other itemised organisations' balance ($7,483,847 less the listed lines = $854,000) and the unitemised
remainder ($17,805,220 less $7,483,847 = $10,321,373). No new data."""
from matplotlib.patches import Patch
from funding_common import *

A = [  # (label, [(value, seg)], text, national/no WA split)
 ("Liberal Party (W.A. Division) Inc", [(17805220, 0)], "$17,805,220", False),
 ("Advance Australia (third party)", [(13459036, 0)], "$13,459,036 — national; no WA split", True),
 ("Pauline Hanson's One Nation", [(3323609, 0)], "$3,323,609 — national return; no WA split", True),
 ("National Party of Australia (WA) Inc", [(1316449, 0)], "$1,316,449", False),
 ("Libertarian Party", [(765092, 0)], "$765,092 — national; no WA split", True),
 ("Australian Christians", [(618360, 0)], "$618,360 — no state split", True),
 ("Liberal Party of WA Pty Ltd (AE)", [(335794, 0)], "$335,794", False),
 ("The 500 Club Inc. (AE)", [(268109, 0)], "$268,109", False),
 ("Shooters, Fishers and Farmers", [(100687, 0)], "$100,687 — no WA split identified", True),
 ("Sir Charles Court Foundation (AE)", [(94269, 0)], "$94,269", False),
]
LISTED = [3170969, 1400651, 1004855, 261387, 591985, 200000]
BAL = 7483847 - sum(LISTED); UNIT = 17805220 - 7483847
assert BAL == 854000 and UNIT == 10321373
B = [
 ("WAEC public funding", [(3170969, 0)], "$3,170,969", False),
 ("Liberal Federal Secretariat (transfers)", [(1400651, 0)], "$1,400,651", False),
 ("Other official receipts (ATO; Finance)", [(1004855, 0)], "$1,004,855", False),
 ("Individuals and family trusts (aggregated)", [(591985, 0)], "$591,985 (18 lines; not named)", False),
 ("Liberal Party of WA Pty Ltd (AE)", [(261387, 0)], "$261,387", False),
 ("Australian Capital Equity", [(200000, 0)], "$200,000", False),
 ("Other itemised organisations", [(BAL, 1)], "$854,000 (derived balance)", False),
 ("Below threshold or unitemised", [(UNIT, 2)], "$10,321,373 (derived: total less itemised)", False),
]
fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 6.4), gridspec_kw=dict(width_ratios=[1, 1]))
hbars(a, A, 30); a.set_xlabel("Total receipts, FY2024–25 ($ million)")
a.set_title("(a) Party and associated-entity total receipts", loc="left", fontsize=10.5)
hbars(b, B, 17); b.set_xlabel("Receipts, FY2024–25 ($ million)")
b.set_title("(b) Liberal (WA) receipts of $17,805,220: itemised $7,483,847 by category", loc="left", fontsize=10.5)
fig.suptitle("Liberal (WA) is the best-resourced right-of-centre state party on the public record; public funding is its largest itemised source",
             x=0.03, ha="left", fontsize=11)
h = [Patch(fc=TEXT, alpha=0.8, ec=TEXT, label="Amount as stated in 6.10"),
     Patch(fc=CAPTION, alpha=0.45, hatch="////", ec=TEXT, label="Derived balance (6.10 lists it as '(balance)')"),
     Patch(fc=BG, hatch="....", ec=TEXT, label="Derived remainder (total less itemised)"),
     Patch(**NATIONAL, label="National or not WA-split: not a WA or Greater Perth figure")]
fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.03, 0.105), ncol=4, frameon=False, fontsize=8.2)
plt.tight_layout(rect=(0, 0.16, 1, 0.95))
caption(fig, "Figure 6.3.", "Right-side funding, FY2024–25 (AEC returns): (a) total receipts by party or associated entity (AE); (b) Liberal (WA) receipts by itemised category. "
        "For comparison only, ALP (WA Branch)\nreceipts were $15,476,384. Individuals are aggregated and not named. Receipts include public funding and transfers, so they are not all donations. Descriptive only. KQ5.",
        "Section 6.10 tables (AEC annual-return CSVs downloaded 7 November 2026) [S073].", y=0.012)
save_all(fig, "fig-6-3-right-funding")
