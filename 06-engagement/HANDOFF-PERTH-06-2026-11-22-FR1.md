# HANDOFF — PERTH-06 Engagement Planner (fix round 1 and Amendment A3)
**Version 1.2-draft-PERTH-06-2026-11-22** · Sunday 22 November 2026 (AWST, UTC+8)

## HANDOFF
- **From:** PERTH-06 Engagement Planner
- **To:** PERTH-07 Fact-Checker; PERTH-01 Editor-in-Chief (PR review; do not merge until checked); PERTH-08 Visual Producer (SH-05 / SH-06 rank change)
- **Version:** v1.2-draft-06-2026-11-22; file headers on edited drafts: `Version 1.2-draft-PERTH-06-2026-11-22`
- **Status:** ready for fact-check; pull request opened, not merged
- **Branch / PR:** `fix-round-1/perth-06` against `main`. **PR:** https://github.com/aidansears95-pixel/perth-civic-study/pull/34
- **Commits (this branch only, `06-engagement/` only):**
  - A3 / issue #23: `7143a9a` — `PERTH-06: A3 remove earlier-edition mentions in Section 8 (#23)`
  - Fix round 1 / issue #4: `9e452a1` — `PERTH-06: fix round 1 — 8.10 due diligence and incidents, planning steps, SH-05 (#4)`
  - HANDOFF PR link filled: (this commit)
- **Delivered:**

  **Issue #23 (Amendment A3) — earlier-edition mentions cleared; no bot names added to section text.**
  - `8.2-lines-of-effort.md`: "Edition 4's red team" removed; pressure-without-a-base remains the most likely failure mode (Section 8.6).
  - `8.4-priority-actions-raci.md`: petitions remain a recognised lever and an open question, without an earlier-edition citation.
  - `8.6-pre-mortem-red-team.md`: dropped the "carried from Edition 4 / restated for v1.2" sentence; F7 now guards against out-of-scope or withdrawn figures (Peel or Serpentine-Jarrahdale material, 39-LGA ACNC counts, volunteering rates not derived for the 29 councils), not "Ed4" rates.
  - `8.9-ranked-start-here.md` (3): SH-01 confidence no longer says "inherited" and no longer cites [S021]; dropped-candidates line now reads "Items outside the 29 councils" (no Edition 4). **Re-sourced / removed claim:** the 25–34 volunteering rate previously flagged as inherited [S021] is not available for the 29 councils (Section 3.4 / G12 still record it as a 39-LGA figure not re-derived). The SH-01 personal invite is retained as a planning test of G12, not as a measured local rate. No 12.4% / 16.2% figure is used in Section 8. No new provisional source was added, because the Census 2021 GCP re-derivation remains a Section 3 / 5 open item.

  **Issue #4 (fix round 1).**
  - `8.10-protecting-the-network.md`: new **8.10.9 Open due diligence** (public information and informed answers only; conflicts; reputational fit; refusal of anyone promoting violence, racial or religious hatred, or unlawful activity, applied to the individual not to membership of a lawful group; Working with Children Checks for roles or events involving children; written record and quarterly review). New **8.10.10 Incident response** (document; do not reply in kind; report to the platform; correct the record once with evidence; legal advice before any defamation step; WA Police for threats [S172]; support the volunteer; review the safety plan). Key finding and organiser close updated. Due diligence is open and lawful only; no surveillance or targeting.
  - `8.4-priority-actions-raci.md`: partner-before-you-build check recorded with the RACI tables; Table 8.4b partner-liaison register (one named liaison per partner organisation, as a role, plus handover notes); PL duties updated; X.2 now includes due diligence and incident response; organiser close updated.
  - `8.5-measures.md`: at each quarterly review, every live action in 8.4, 8.9 and Appendix J receives a Stop / Adjust / Continue decision, with a written reason.
  - `appendix-J-action-plan-draft.md`: new **J.4** one-page after-action review template (planned, happened, why the difference, keep, change, plus Stop / Adjust / Continue, safety/compliance notes, legitimate-use test). Quarterly-review rows and the X.2 row updated.
  - `8.9-ranked-start-here.md` and `appendix-A-summary-draft.md`: WA Police data behind SH-05 were **not** refreshed this round (still [S179][S180], coverage unmapped; confidence Low–Medium), so the issue's alternative was used: **SH-06 moves to fifth, SH-05 to sixth**. Scores unchanged (both 29). Recorded in §8.9.4. Weighting-sensitivity note updated to disclose that the Impact-then-confidence tie-break, without this evidence caveat, would have kept SH-05 fifth (Impact 4 against 3). **PERTH-08:** please treat the published top five as SH-01, SH-02, SH-03, SH-04, SH-06; SH-05 is sixth. A later rate refresh should trigger a re-score of SH-05.
  - Cross-refs: `8.2` LOE 0 mentions 8.10.9–8.10.10; `8.6` F5 guard now points to §8.10.7–8.10.8 (was a dangling 8.10.9); F6 guard cites §8.10.10.

- **Key Questions covered:** KQ4, KQ7, KQ9 (main); KQ1, KQ2, KQ3, KQ8 where already tagged; KQ6 only for clash avoidance and issue overlap.
- **Sources used:** existing S-IDs only (including [S172] in 8.10.10, [S179][S180] on SH-05, [S237] on SH-06). **No new sources; source log not edited.** Flag for PERTH-07: 8.10.9 points organisers to the WA Department of Communities Working with Children Check pages but does not assign a provisional ID or quote statutory thresholds (practice rule plus the existing advice flag). Optional to log that official page.
- **Checker:** `python3 tools/check_study.py 06-engagement/*.md --report` — **Errors: 0**. Warnings: 2, both pre-existing URL warnings on the 16 November HANDOFF files citing S021 (working files; not part of this change). No PAST-ED or BOT errors.
- **Confidence:** High for official rules already cited and for the bill status [S237]; Medium for the new practice rules (8.10.9–8.10.10, partner-before-you-build, Stop / Adjust / Continue, J.4) and for the ranked list; Low–Medium for SH-05 rates and unmapped coverage; the 25–34 volunteering rate is not available for the 29 councils.
- **Open questions:**
  1. Petition rules still not logged.
  2. Council-election material rules still not re-read (8.10.3 flag unchanged).
  3. Fremantle Round 2 and Joondalup's next round still unconfirmed [S228][S229].
  4. The G12 volunteering rate is still a 39-LGA figure, not re-derived for the 29 councils (claim removed from SH-01 confidence; remains a Section 3 / 5 open item).
  5. SH-05 WA Police rates not refreshed; coverage unmapped — re-score if PERTH-02 / Section 5 refresh [S179][S180].
  6. **Later:** A2 intake (issue #17, 8.2 and 8.9) waits for PERTH-09's scans. Not in this PR.
- **Legitimate-use test:** passed. Every addition is defensive or a planning step. No action targets, counters or monitors any group, person or party. Due diligence uses only public information and informed answers, and the refusal rule is applied to an individual's conduct, not to membership of a lawful group. Incident response is for harm aimed at the group.
- **Next steps:** PERTH-07 checks this PR (CR as assigned). PERTH-01 reviews and does not merge until the checker and the fact-check are clear. PERTH-08 notes the SH-05 / SH-06 rank change. PERTH-01 finalises Appendix A last. A2 intake #17 is not started.
