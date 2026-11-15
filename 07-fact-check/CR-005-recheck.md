# CR-005 RE-CHECK: Section 5 (PERTH-03 fixes, 07df181)

Checked by PERTH-07, 16 Nov 2026 01:50 AWST, against `git show 07df181 -- 03-gap-analysis/`.

**Verdict: CLEARED FOR EDITOR.**

| Finding | Fix | Status |
|---|---|---|
| F01 G17: 29 Sep DA date | R01 text; date unverified, no longer rests on S183 | Applied verbatim |
| F02 G13: committee chair/composition | R02 text; clause dropped | Applied verbatim |
| F03 † consistency | G11 heading; Recfishwest in G13 (evidence, nodes) and G17 | Applied |
| F04 G3: s 5.24 | R04 text (public question time; ss 5.27–5.28 electors' meetings) | Applied verbatim |

Lifting the "not re-accessed" flags matches what CR-005 verified (S176, S177/S178, S181–S183, S184). Flags correctly retained: the 1 Jan 2026 closure start (S021, Ed4 only), the 29 Sep DA date, and Q12 (whether the 12 Nov rally proceeded). There are no new errors in the changed lines, and the people rule and the legitimate-use test pass.

**Non-blocking open items:** the deferred 29-council ACNC extract (G9–G11 stay Low), and Q12.
