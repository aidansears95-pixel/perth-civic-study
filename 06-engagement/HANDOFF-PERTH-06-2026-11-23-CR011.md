# HANDOFF — PERTH-06 Engagement Planner (CR-011 F17 and F18)
**Version 1.2-draft-PERTH-06-2026-11-23** · Monday 23 November 2026 (AWST, UTC+8)

## HANDOFF
- **From:** PERTH-06 Engagement Planner
- **To:** PERTH-07 Fact-Checker; PERTH-01 Editor-in-Chief (PR review; do not merge until the source-log IDs from PR #61 are on main and the checker is clean)
- **Version:** v1.2-draft-06-2026-11-23
- **Status:** ready for fact-check; pull request opened, not merged. **Depends on PR #61** (source log S-264 to S-331).
- **Branch / PR:** `cr011/perth-06` from `origin/main` at e8afca8 (the same tip CR-011 checked). **PR:** https://github.com/aidansears95-pixel/perth-civic-study/pull/64
- **PRs #58 and #55:** both merged (23 November 2026, AWST).

- **F17 (Major) — S-ID swaps.** Every [P02-nn] and [P09-nn] in the 06-engagement study drafts was replaced using CR-011 section 6 (commit 9ad20a7). Counts: **80** tokens in `8.2-lines-of-effort.md`, **21** in `8.9-ranked-start-here.md` (20 by the swap script after F18 had already written S-298 in one string). **101 tokens in total.** No P-IDs remain in 8.1–8.6, 8.9, 8.10, Appendix J, or the Appendix A draft. 8.4 and Appendix J had none. The A2 HANDOFF file was left unchanged (optional in F17).
  - Mapping checks: P02-01 → S-244; P02-02 → S-264; **P02-03 and P09-01 both → S-265** (confirmed in section 6: same JSA 2026 OSL report; not a guess). P02-04 → S-266; P09-02…P09-38 → S-267…S-303 in order; P09-39 → S-225; P09-40…P09-65 → S-304…S-329 in order.
  - After the swap, the professional-services demand cell would have read [S-265][S-012][S-265] (from [P09-01] and [P02-03]). That was collapsed to a single [S-265][S-012].
  - **Doubt, not changed:** 8.2.1 says the 2025–26 LGA business counts are due on 18 December 2026 and (after the swap) cites S-264, which is P02-02 (CABEE Jul 2021–Jun 2025, already released). The series landing page for the forthcoming release is S-274 (P09-09). F17 was applied as a straight swap; PERTH-07 may wish to point that one clause at S-274.

- **F18 (Minor) — 8.9.5 deadline.** The time-critical item and the “top five” companion line now give the official close as **30 November 2026, 5:00pm AEDT (2:00pm AWST)**, with the programme page read 23 November 2026, and cite S-298 (was P09-33).

- **S-244 on SH-01 / Appendix A.** S-244 is already on the main source log. Table 8.9b SH-01 already cited [S-244] next to §5.3 G12 (from merged #55); left as is. The Appendix A draft confidence row cited only §5.3 G12; **[S-244] was added**.

- **Checker:** `python3 tools/check_study.py 06-engagement/*.md --report` — **Errors: 89**, all CIT, because **S-264–S-329 are not yet on `origin/main`** (the log on main ends at S-263). Thirty distinct new IDs are cited: S-264, S-265, S-267, S-269, S-270, S-271, S-272, S-273, S-275, S-276, S-277, S-278, S-283, S-284, S-285, S-286, S-288, S-289, S-290, S-291, S-292, S-293, S-294, S-295, S-298, S-303, S-316, S-318, S-323, S-324. S-225 and S-244 are already on main and did not error. Warnings: 3, pre-existing URL warnings on older HANDOFF files. These CIT errors should clear once PR #61 is merged (or the same log rows are on main). Source log was not edited here.

- **Key Questions covered:** KQ8, KQ9 (A2 intake citations); KQ3 on the G12/S-244 line.
- **Confidence:** High for the section 6 mapping, including the P02-03 / P09-01 overlap on S-265.
- **Legitimate-use test:** passed; no change to any action's scope.
- **Next steps:** Merge or land PR #61's source-log rows first, then re-run the checker on this PR. Do not merge this PR while the CIT errors remain. PERTH-01 can reassemble draft-02 (F19) after F17 is on main.
