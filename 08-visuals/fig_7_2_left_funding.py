"""Figure 7.2 - left-side funding (disclosed only): (a) WAEC 2024-25 disclosed totals for WA parties and the UnionsWA
associated entity, with the Greens (WA) receipts split as in 7.12; (b) ACNC AIS FY24 revenue of WA legal and advocacy
charities with the government or donation share as stated in 7.12. Data: 05-left-landscape/section-7-left-landscape.md
7.12 (as recorded on the October extracts) [S087][S073][S027][S158]. Figures printed exactly as in 7.12.
Remainders ('other or not split') are derived by subtraction for bar length only and are not printed. No new data.
Same bar style as Figure 6.3 (funding_common.py)."""
from matplotlib.patches import Patch
from funding_common import *

A = [
 ("The Greens (WA)", [(224203.90, 1), (645252.82, 0), (830120.28, 3)],
  "$1,699,577\ngifts ≤$2,600 $224,203.90\ngifts >$2,600 $645,252.82\nother income $830,120.28", False),
 ("Perth Trades Hall Inc (UnionsWA AE)", [(919667.48, 0)], "$919,667.48 (declared as associated with WA Labor)", False),
 ("Animal Justice Party (WA)", [(33446.81, 0)], "$33,446.81", False),
 ("Socialist Alliance WA", [(8129.22, 0)], "$8,129.22 (no gifts)", False),
 ("WA Socialists", [], "$0 in all categories", False),
]
assert abs(224203.90 + 645252.82 + 830120.28 - 1699577) < 0.01
M = 1e6
B = [  # (label, segments: government / donations stated (seg 0) then remainder (seg 2)), text
 ("ALSWA", [(22267458, 0), (24149066 - 22267458, 2)], "$24,149,066 (government $22,267,458)", False),
 ("Circle Green", [(5.53 * M, 0), (6984707 - 5.53 * M, 2)], "$6,984,707 (government $5.53m)", False),
 ("Conservation Council of WA", [(1528000, 1), (2486000 - 1528000, 2)], "$2,486,000 (donations $1,528,000)", False),
 ("SCALES", [(2.03 * M, 0), (2391068 - 2.03 * M, 2)], "$2,391,068 (government $2.03m)", False),
 ("CARAD", [(0.15 * M, 0), (1619521 - 0.15 * M, 2)], "$1,619,521 (government $0.15m)", False),
 ("Street Law", [(1.08 * M, 0), (1163965 - 1.08 * M, 2)], "$1,163,965 (government $1.08m)", False),
 ("Community Legal WA", [(0.96 * M, 0), (1079146 - 0.96 * M, 2)], "$1,079,146 (government $0.96m)", False),
 ("Nuclear Free WA", [(142169, 1), (143258 - 142169, 2)], "$143,258 (donations $142,169; no government funding)", False),
]
fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 6.4), gridspec_kw=dict(width_ratios=[1, 1]))
hbars(a, A, 4.2); a.set_xlabel("Disclosed total, WAEC 2024–25 ($ million)")
a.set_title("(a) WA party and associated-entity disclosed totals", loc="left", fontsize=10.5)
hbars(b, B, 52); b.set_xlabel("Revenue, ACNC AIS FY24 ($ million)")
b.set_title("(b) Legal and advocacy charities: revenue and stated share", loc="left", fontsize=10.5)
fig.suptitle("Disclosed left-side money is small outside the Greens (WA); the legal and advocacy sector is funded mainly by government",
             x=0.03, ha="left", fontsize=11)
h = [Patch(fc=TEXT, alpha=0.8, ec=TEXT, label="Gifts >$2,600 (a) / government share as stated (b)"),
     Patch(fc=CAPTION, alpha=0.45, hatch="////", ec=TEXT, label="Gifts ≤$2,600 (a) / donations as stated (b)"),
     Patch(fc=RULE, hatch="xx", ec=TEXT, label="Other income (Greens, a)"),
     Patch(fc=BG, hatch="....", ec=TEXT, label="Remainder, other or not split (b; bar length only)")]
fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.03, 0.105), ncol=4, frameon=False, fontsize=8.2)
plt.tight_layout(rect=(0, 0.16, 1, 0.95))
caption(fig, "Figure 7.2.", "Left-side funding, disclosed only, as recorded on the October extracts: (a) WAEC 2024–25 totals; (b) ACNC AIS FY24 revenue. "
        "National totals (e.g. EDO, HRLC, CFMEU) are not WA figures and are omitted.\nStreet-level coalitions, socialist groups (other than the two parties), the Boorloo "
        "Activist Centre and movement media: Unknown (no statutory returns), which does not mean no funding. Individual donors are never named. Descriptive only. KQ6.",
        "Section 7.12 (WAEC and AEC 2024–25 returns; ACNC AIS FY24) [S087][S073][S027].", y=0.012)
save_all(fig, "fig-7-2-left-funding")
