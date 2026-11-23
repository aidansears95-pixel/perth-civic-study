"""Figure 6.3 - right-side funding: (a) party and associated-entity total receipts FY2024-25; (b) Liberal (WA)
itemised receipts by category. Data: cleared text, Section 6.10 tables (AEC FY2024-25 returns, CSVs downloaded
7 Nov 2026 [S073]). Figures printed exactly as in 6.10. Two values are derived by subtraction and labelled so:
the 'other itemised organisations' balance ($7,483,847 less the listed lines = $854,000) and the unitemised
remainder ($17,805,220 less $7,483,847 = $10,321,373). No new data.
Round 3 (21 Nov 2026): page-width stacked panels with their own keys (funding_common.py); caption notes that AEC (6.3)
and WAEC (7.2a) returns are not directly comparable."""
from funding_common import *

A = [  # (label, [(value, style)], text)
 ("Liberal Party (W.A. Division) Inc", [(17805220, "total")], "$17,805,220"),
 ("Advance Australia (third party)", [(13459036, "national")], "$13,459,036 — national; no WA split"),
 ("Pauline Hanson's One Nation", [(3323609, "national")], "$3,323,609 — national return; no WA split"),
 ("National Party of Australia (WA) Inc", [(1316449, "total")], "$1,316,449"),
 ("Libertarian Party", [(765092, "national")], "$765,092 — national; no WA split"),
 ("Australian Christians", [(618360, "national")], "$618,360 — no state split"),
 ("Liberal Party of WA Pty Ltd (AE)", [(335794, "total")], "$335,794"),
 ("The 500 Club Inc. (AE)", [(268109, "total")], "$268,109"),
 ("Shooters, Fishers and Farmers", [(100687, "national")], "$100,687 — no WA split identified"),
 ("Sir Charles Court Foundation (AE)", [(94269, "total")], "$94,269"),
]
LISTED = [3170969, 1400651, 1004855, 261387, 591985, 200000]
BAL = 7483847 - sum(LISTED); UNIT = 17805220 - 7483847
assert BAL == 854000 and UNIT == 10321373
B = [
 ("WAEC public funding", [(3170969, "total")], "$3,170,969"),
 ("Liberal Federal Secretariat (transfers)", [(1400651, "total")], "$1,400,651"),
 ("Other official receipts (ATO; Finance)", [(1004855, "total")], "$1,004,855"),
 ("Individuals and family trusts (aggregated)", [(591985, "total")], "$591,985 (18 lines; not named)"),
 ("Liberal Party of WA Pty Ltd (AE)", [(261387, "total")], "$261,387"),
 ("Australian Capital Equity", [(200000, "total")], "$200,000"),
 ("Other itemised organisations", [(BAL, "balance")], "$854,000 (derived balance)"),
 ("Below threshold or unitemised", [(UNIT, "derived")], "$10,321,373 (derived: total less itemised)"),
]
funding_figure("fig-6-3-right-funding",
    "Liberal (WA) is the best-resourced right-of-centre state party on the public record; public funding is its largest "
    "itemised source",
    [dict(rows=A, xmax=20, title="(a) Party and associated-entity total receipts, AEC FY2024–25",
          xlabel="$ million", keys=["total", "national"], key_loc=(0.36, 0.04)),
     dict(rows=B, xmax=12, title="(b) Liberal (WA) receipts of $17,805,220: itemised $7,483,847 by category",
          xlabel="$ million", keys=["total", "balance", "derived"], key_loc=(0.44, 0.30))],
    "Figure 6.3.  Right-side funding, FY2024–25 (AEC returns): (a) total receipts by party or associated entity (AE); "
    "(b) Liberal (WA) receipts by itemised category. Each panel has its own scale. For comparison only, ALP (WA Branch) receipts "
    "were $15,476,384. Figure 6.3 uses AEC annual returns and Figure 7.2(a) uses WAEC state disclosure returns: different "
    "disclosure schemes with different thresholds and categories, so the two figures are not directly comparable. Individuals "
    "are aggregated and not named. Receipts include public funding and transfers, so they are not all donations. Descriptive only. KQ5.",
    "Source: Section 6.10 tables (AEC annual-return CSVs downloaded 7 November 2026) [S073].")
