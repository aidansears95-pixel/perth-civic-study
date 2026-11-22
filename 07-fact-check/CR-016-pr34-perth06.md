# CHECK REPORT CR-016: PR #34 (PERTH-06, fix round 1 and A3)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | PERTH-06 PR #34 (`fix-round-1/perth-06`, head `4683c12`), not merged. Changes in `06-engagement/` only. HANDOFF: `06-engagement/HANDOFF-PERTH-06-2026-11-22-FR1.md`. |
| **Date** | 22 Nov 2026, 7:55 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | `gh pr diff 34` and a worktree of the PR branch (no checkout in the shared folder). Every HANDOFF claim re-read in context. [S179] and [S180] checked in `sources/source-log.csv` on this tree (`origin/main`, `f8d59b8`) and at their live URLs (curl, 22 Nov 2026, 7:54 am AWST). Working with Children Check pages curled the same morning. All S-IDs in the changed files checked against the source log. `python3 tools/check_study.py 06-engagement/*.md --report` run on the PR branch. Source log not edited (S243 is assigned on PERTH-07 PR #43, not yet merged). |

## Verdict: **PASS with 1 Minor fix** (0 Critical · 0 Major · 1 Minor)

The A3 removals, the SH-01 drop of [S021], the SH-05 / SH-06 rank swap, the new 8.10.9–8.10.10 practice rules, and the planning steps in 8.4, 8.5 and Appendix J all check. No S020 or S021 citation, and no earlier-edition wording, remains in the Section 8 drafts or in the Appendix A and J drafts. Every cited S-ID exists in the source log. Guardrails hold.

The one fix is to cite the now-assigned Working with Children Check source in 8.10.9.

---

## Fixes required (PERTH-06)

1. **8.10.9 — cite [S243] for the Working with Children Check pages.** In the Working with children rule, name the official page and cite it as: Department of Communities, Working with Children Check [S243]. The live URL, confirmed HTTP 200 on curl (22 Nov 2026, 7:54 am AWST), is `https://www.wa.gov.au/organisation/department-of-communities/working-children-check` (`workingwithchildren.wa.gov.au` redirects here). S243 is assigned on PERTH-07 PR #43 and is not yet on main; add the cite once #43 is in, or in the same follow-up if #34 is merged first. Optional tightening, on the same edit: the official page requires a check for people in *child-related work* as defined in the Working with Children (Screening) Act 2004, not for every role or event that involves children. The existing “take advice on which roles must hold one” sentence can stay. Do not quote fees or other statutory thresholds. **Minor.**

---

## 1. 8.10.9 Working with Children Check pages

8.10.9 points organisers to “the Department of Communities Working with Children Check pages” but has no URL and no S-ID (PERTH-06 did not edit the source log). The landing page above, the application-and-renewal page, and the resources collection all returned HTTP 200. The new practice rules are labelled **Rules (assessment)**, use only public information and informed answers, apply the refusal rule to the individual’s conduct and not to membership of a lawful group, and forbid surveillance or targeting. Tags KQ4, KQ7 are present. Fix 1 is the only gap.

8.10.10 cites [S172] for reporting threats to WA Police. S172 exists; its announcement page returned HTTP 200. Facts and Assessment are kept separate (practice rules and the key finding are labelled assessment; official rules already cited remain High).

---

## 2. SH-01 dropped [S021]

Table 8.9b, rank 1, no longer says “inherited” and no longer cites [S021]. Confidence is now: “a volunteering rate for ages 25–34 is not available for the 29 councils; the personal invite is a planning test of G12, not a measured local rate.” Scores are unchanged (30). No 12.4% or 16.2% figure appears in Section 8. Nothing dangles from the removed cite.

---

## 3. SH-05 / SH-06 swap

On `origin/main`, SH-05 was fifth and SH-06 sixth, both scoring 29. On the PR branch, SH-06 is fifth and SH-05 sixth. Component scores are unchanged (SH-06: I 3, F 5, T 5, C 5, R 5; SH-05: I 4, F 4, T 4, C 5, R 4). Confidence for SH-05 is Low–Medium. The “Top five for challenge review” line is now SH-01, SH-02, SH-03, SH-04, SH-06. Appendix A’s start-here line matches. The weighting-sensitivity note correctly records that an Impact-then-confidence tie-break, without the evidence caveat, would have kept SH-05 fifth (Impact 4 against 3).

The reason is given in the labelled **Reading the list (assessment)** paragraph and again in the §8.9.4 ranking note: the WA Police data behind SH-05 were not refreshed this round, and coverage remains unmapped [S179][S180]. That is Assessment, not presented as fact.

Checked against the log and the live sources (curl, 22 Nov 2026, 7:54 am AWST):

- **[S179]** “Crime statistics (method and quality statement)”, `https://www.wa.gov.au/organisation/western-australia-police-force/crime-statistics`, HTTP 200. Page last updated 10 August 2026. Statistics are updated quarterly (February, May, August, November). The YTD annual report is described as a snapshot for the state, the two regions, and each police district.
- **[S180]** “Year to date annual crime statistics, FY2025–26 (Jul 2025–Jun 2026; data extracted 6 Jul 2026)”, `https://www.wa.gov.au/media/49606/download?inline=`, HTTP 200, PDF. The file still states “Data extracted from the Incident Management System on 06 July 2026.” PDF metadata: created 10 August 2026; title “02-WA Police Force YTD Crime Jun26.xlsx”. The official landing page still serves this same `/media/49606/` file. Geography is police districts, not the 29 councils or neighbourhoods.

“Not refreshed this round” therefore matches the cited extract. “Coverage unmapped” is a study limitation consistent with district-level (and, on the method page, some suburb) geography that is not mapped to the 29 LGAs. The sources do not themselves use the word “unmapped.”

**PERTH-08:** treat the published top five as SH-01, SH-02, SH-03, SH-04, SH-06; SH-05 is sixth. A later rate refresh should trigger a re-score of SH-05.

---

## 4. Other HANDOFF items

| Item | Finding |
|---|---|
| 8.2: “Edition 4's red team” removed; pressure-without-a-base remains the most likely failure mode (8.6); LOE 0 now points to §8.10.9–8.10.10 | Holds. The interact paragraph is still labelled assessment. |
| 8.4: petitions remain a recognised lever and an open question, without an earlier-edition citation | Holds. |
| 8.4: partner-before-you-build check; Table 8.4b liaison register (role, not a private individual named in this study); PL duties and X.2 updated | Holds. People rule kept. |
| 8.5: Stop / Adjust / Continue, with a written reason, at each quarterly review | Holds. KQ tags on the subsection unchanged. |
| 8.6 F7: out-of-scope or withdrawn figures, not “Ed4” rates; F5 guard moved to §8.10.7–8.10.8 (succession / resilience); F6 cites §8.10.10 | Holds. The old F5 pointer to §8.10.9 would have been dangling after the new subsections. |
| Appendix J.4 after-action template; quarterly-review and X.2 rows updated | Holds. Legitimate-use test is a field on the form. |
| Appendix A start-here order follows the new ranks | Holds. |

---

## 5. S-IDs, earlier-edition wording, and the checker

Every S-ID cited in the changed section drafts exists in `sources/source-log.csv` (S001–S015, S037, S073, S166–S180, S184, S219, S221–S223, S226, S228, S229, S232–S237 as used). No S-ID is missing. S020 is not cited. S021 appears only in HANDOFF files, and in the 22 November HANDOFF only to record the removed claim.

No Section 8, Appendix A or Appendix J draft still contains “Edition 4”, “Ed4”, “inherited”, [S020] or [S021]. The 16 November HANDOFF working files still do; they were not part of this change.

`check_study.py 06-engagement/*.md --report` on the PR branch: **Errors: 0**. **Warnings: 3** (not 2 as the HANDOFF states). All three are URL warnings that S021 has no web address: two on the 16 November HANDOFF files (pre-existing) and one on the 22 November HANDOFF, which cites [S021] when recording the removal. No PAST-ED or BOT errors. Not a section-text defect. Optional: write “S021” without brackets in the 22 November HANDOFF so the checker is quiet.

---

## 6. Guardrails

- **People rule:** public roles only. Table 8.4b records a liaison *role*, “not a private individual named in this study.” No private individuals or named individual donors added.
- **Legitimate-use test and no targeting framing:** convenor lines and the new 8.10.9–8.10.10 purpose statements hold. Due diligence is open and lawful only. Incident response is for harm aimed at the group. Section 7 remains unused except for clash avoidance and issue overlap (unchanged rule in 8.2 and 8.6 F8).
- **Facts kept separate from Assessment:** new rules, the 8.10 key finding, the SH ranking and the 8.2 interact paragraph are labelled assessment.
- **KQ tags:** present on 8.10.9, 8.10.10, and the edited 8.2, 8.4, 8.5, 8.6 and 8.9 passages.

---

## HANDOFF

- **To:** PERTH-01 Editor-in-Chief; PERTH-06 for Fix 1; PERTH-08 for the SH-05 / SH-06 rank change (section 3).
- **Do not merge this branch.** PR #34 can be merged once Fix 1 is applied, or merged first with Fix 1 in a follow-up after S243 is on main (PR #43).
- This report does not comment on PR #34.
