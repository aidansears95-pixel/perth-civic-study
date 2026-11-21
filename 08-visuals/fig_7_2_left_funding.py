"""Figure 7.2 - left-side funding (disclosed only): (a) WAEC 2024-25 disclosed totals for WA parties and the UnionsWA
associated entity, with the Greens (WA) receipts split as in 7.12; (b) ACNC AIS FY24 revenue of WA legal and advocacy
charities with the government or donation share as stated in 7.12. Data: 05-left-landscape/section-7-left-landscape.md
7.12 (as recorded on the October extracts) [S087][S073][S027][S158]. Figures printed exactly as in 7.12.
Remainders ('other or not split') are derived by subtraction for bar length only and are not printed. No new data.
Same bar style as Figure 6.3 (funding_common.py).
Round 3 (21 Nov 2026): panel (b) split into the two Section 7.11 categories it mixed - 'Legal' (b) and 'Climate' (c) -
each on its own scale and with its own key; headline reworded to match (CARAD's government share is $0.15m of $1.62m,
so it is not "mainly government"); caption notes that WAEC (7.2a) and AEC (6.3) returns are not directly comparable."""
from funding_common import *

M = 1e6
A = [
 ("The Greens (WA)", [(224203.90, "gift_small"), (645252.82, "gift_large"), (830120.28, "other_inc")],
  "$1,699,577: gifts ≤$2,600 $224,203.90; gifts >$2,600 $645,252.82; other income $830,120.28"),
 ("Perth Trades Hall Inc\n(UnionsWA AE)", [(919667.48, "total")], "$919,667.48 (declared as associated with WA Labor)"),
 ("Animal Justice Party (WA)", [(33446.81, "total")], "$33,446.81"),
 ("Socialist Alliance WA", [(8129.22, "total")], "$8,129.22 (no gifts)"),
 ("WA Socialists", [], "$0 in all categories"),
]
assert abs(224203.90 + 645252.82 + 830120.28 - 1699577) < 0.01
LEGAL = [  # Section 7.11 category 'Legal'; government share as stated in 7.12, remainder by subtraction (bar length only)
 ("ALSWA", [(22267458, "gov"), (24149066 - 22267458, "rest")], "$24,149,066 (government $22,267,458)"),
 ("Circle Green", [(5.53 * M, "gov"), (6984707 - 5.53 * M, "rest")], "$6,984,707 (government $5.53m)"),
 ("SCALES", [(2.03 * M, "gov"), (2391068 - 2.03 * M, "rest")], "$2,391,068 (government $2.03m)"),
 ("CARAD", [(0.15 * M, "gov"), (1619521 - 0.15 * M, "rest")], "$1,619,521 (government $0.15m)"),
 ("Street Law Centre WA", [(1.08 * M, "gov"), (1163965 - 1.08 * M, "rest")], "$1,163,965 (government $1.08m)"),
 ("Community Legal WA", [(0.96 * M, "gov"), (1079146 - 0.96 * M, "rest")], "$1,079,146 (government $0.96m)"),
]
CLIMATE = [  # Section 7.11 category 'Climate'
 ("Conservation Council\nof WA", [(1528000, "don"), (2486000 - 1528000, "rest")], "$2,486,000 (donations $1,528,000)"),
 ("Nuclear Free WA", [(142169, "don"), (143258 - 142169, "rest")], "$143,258 (donations $142,169; no government funding)"),
]
gov_led = sum(1 for _, s, _ in LEGAL if s[0][0] > sum(v for v, _ in s) / 2)
assert gov_led == 5 and all(s[0][0] > sum(v for v, _ in s) / 2 for _, s, _ in CLIMATE)
funding_figure("fig-7-2-left-funding",
    "Disclosed left-side party money is small outside the Greens (WA). Five of the six legal-sector charities are funded "
    "mainly by government; the two climate charities mainly by donations",
    [dict(rows=A, xmax=2.0, title="(a) WA parties and one associated entity: disclosed totals, WAEC 2024–25",
          xlabel="$ million", keys=["gift_small", "gift_large", "other_inc", "total"], key_loc=(0.60, 0.04)),
     dict(rows=LEGAL, xmax=25, title="(b) Legal-sector charities (Section 7.11 'Legal'): revenue, ACNC AIS FY24",
          xlabel="$ million", keys=["gov", "rest"], key_loc=(0.42, 0.04)),
     dict(rows=CLIMATE, xmax=2.6, title="(c) Climate charities (Section 7.11 'Climate'): revenue, ACNC AIS FY24",
          xlabel="$ million", keys=["don", "rest"], key_loc=(0.60, 0.0))],
    "Figure 7.2.  Left-side funding, disclosed only, as recorded on the October extracts: (a) WAEC 2024–25 totals; (b) and (c) "
    "ACNC AIS FY24 revenue, grouped by the Section 7.11 categories. Each panel has its own scale. Panel (a) uses WAEC state "
    "disclosure returns and Figure 6.3 uses AEC annual returns: different disclosure schemes with different thresholds and "
    "categories, so the two figures are not directly comparable. National totals (e.g. EDO, HRLC, CFMEU) are not WA figures and "
    "are omitted. Street-level coalitions, socialist groups (other than the two parties), the Boorloo Activist Centre and movement "
    "media: Unknown (no statutory returns), which does not mean no funding. Individual donors are never named. Descriptive only. KQ6.",
    "Source: Section 7.12 (WAEC and AEC 2024–25 returns; ACNC AIS FY24) and Section 7.11 categories [S087][S073][S027].")
