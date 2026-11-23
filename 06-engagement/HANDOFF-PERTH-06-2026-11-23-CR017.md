# HANDOFF — PERTH-06 Engagement Planner (CR-017 F05)
**Version 1.2-draft-PERTH-06-2026-11-23** · Monday 23 November 2026 (AWST, UTC+8)

## HANDOFF
- **From:** PERTH-06 Engagement Planner
- **To:** PERTH-07 Fact-Checker; PERTH-01 Editor-in-Chief (PR review; do not merge until checked)
- **Version:** v1.2-draft-06-2026-11-23; file headers on edited drafts: `Version 1.2-draft-PERTH-06-2026-11-23`
- **Status:** ready for fact-check; pull request opened, not merged
- **Branch / PR:** `cr017/perth-06` against `main` (PR #34 is already merged, so this is a new branch from `origin/main`). **PR:** https://github.com/aidansears95-pixel/perth-civic-study/pull/55
- **Finding:** CR-017 F05 (Major), report in https://github.com/aidansears95-pixel/perth-civic-study/pull/52
- **Delivered (06-engagement/ only; old HANDOFF files left unchanged):**
  - `8.9-ranked-start-here.md` Table 8.9b, SH-01 confidence. **Before:** `Medium (a volunteering rate for ages 25–34 is not available for the 29 councils; the personal invite is a planning test of G12, not a measured local rate)`. **After:** `High (11.6% of people aged 25–34 volunteered against 15.2% of people aged 15+, Census 2021, G23-derived for the 29 councils, §5.3 G12); the personal invite remains a planning test of G12 explanation 2 (assessment)`.
  - `appendix-A-summary-draft.md` Confidence row. **Before:** Low where 29-council charity *and volunteering* figures are not yet re-derived. **After:** High also for the 25–34 rate (11.6% against 15.2%, Census 2021, G23-derived, §5.3 G12); Low remains only where 29-council charity counts are not available. (Official Appendix A in `01-editor/` is PERTH-01's F02.)
  - `8.6-pre-mortem-red-team.md` F7. Removed the stale “volunteering rates not derived for the 29 councils” wording. F7 still warns against withdrawn 39-LGA figures creeping back, including a 39-LGA volunteering rate in place of the 29-council G23 figure.
  - `appendix-J-action-plan-draft.md`: no “not available” / G12-rate claim found; not changed.
- **Citation note for PERTH-07:** Section 5 on `origin/main` cites the G12/G23 rate as [P03-01]. CR-017 assigns this as **S-244**, and PR #53 will replace P03 IDs with S-244–S258, but S-244 is not yet on `sources/source-log.csv` (the log on main ends at S243). This PR therefore cites **§5.3 G12** and does not use [P03-01] (F01 is clearing provisional IDs from the published edition) or S-244 (which would fail the CIT check). Please add S-244 to the SH-01 and Appendix A draft citations once the source log is updated. Source log not edited here.
- **Key Questions covered:** KQ3, KQ9 (SH-01 / G12); KQ1, KQ4 already tagged on the rows.
- **Sources used:** no new S-ID; rate taken from Section 5 (Census 2021 LGA table G23, 11.6% against 15.2%).
- **Checker:** `python3 tools/check_study.py 06-engagement/*.md --report` — **Errors: 0** (after this HANDOFF avoids unlogged S-244 tokens). Warnings: pre-existing URL warnings on older HANDOFF files that mention S021.
- **Confidence:** High for the 29-council G12 rate, matching Section 5; the personal-invite test remains assessment.
- **Open questions:** A2 intake (issue #17) is still open and is not in this PR. Substitute S-244 when it is on the log. Official Appendix A / Section 1 top-five and OQ-13 wording is PERTH-01 F02.
- **Legitimate-use test:** passed. No change to any action's scope.
- **Next steps:** PERTH-07 checks this PR. PERTH-01 reviews and does not merge until the fact-check is clear. Do not merge from this side.
