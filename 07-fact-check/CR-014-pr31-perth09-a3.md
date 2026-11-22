# CHECK REPORT CR-014: Re-check of PR #31 (PERTH-09 A3 cleanup, issue #24)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | PERTH-09 PR #31, branch `perth-09/a3-earlier-edition`, commit `478a0a3`. File changed: `09-economic-cultural/v1.2-draft-09-2026-11-15.md` only. |
| **Date** | 22 Nov 2026, 7:51 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | `gh pr diff 31` and `git show origin/perth-09/a3-earlier-edition:<path>`. Changed lines read in context. S-IDs checked against `sources/source-log.csv` (identical on the PR branch and on main). Repo grep for `1,196` and 39-LGA charity counts. `python3 tools/check_study.py 09-economic-cultural/v1.2-draft-09-2026-11-15.md` and `--all --report` run on commit `478a0a3`. No source-log edits were made in this pass. CR-009, CR-012 and CR-013 are on other branches; this report is CR-014. |

## Verdict: **NOT CLEARED** — 2 reader-facing wording fixes required

Every change PERTH-09 described is present and correctly done. `check_study.py` on this file reports **0 errors and 0 warnings**, as claimed. The source log is untouched. All 26 bracketed S-IDs in the draft exist in the log. No `[S020]` or `[S021]` citation remains in the reader-facing text (before `## HANDOFF`). Facts remain labelled and separate from Assessment. KQ tags on the rewritten passages still fit. G7 at Medium is still justified.

The checker does not catch two leftover phrases that still allude to withdrawn earlier-edition counts. They do not match the PAST-ED regex (no "Edition", "Ed4", or "earlier edition" wording), so the 0-error result is technically correct and incomplete for Amendment A3. Both are in reader-facing text. Apply F01 and F02, then re-check the two lines.

Severity count: **Critical 0 · Major 1 · Minor 1**.

---

## 1. Verification of PERTH-09's claims

| Claim | Result |
|---|---|
| Drop S021 from the 8.7 intro and the RSL fact | **Holds.** 8.7 intro (line 18) now states that industry mix and mortgage shares have not been re-derived and "are not available as study-area facts (Section 3.3; Low confidence until re-run)", with no S021 and no inherited figures. The 8.8 clubs fact (line 119) and Table 8.8 RSL row (line 151) no longer cite S021. |
| Remove the 39-LGA charity counts and the 1,196 venue comparison | **Holds in the passages that were edited.** Charity fact (line 28) now says no 29-council extract was processed, so those counts "are not available as study-area figures" [S168]. The "High for the withdrawal" confidence wording is gone (High for the register; Low for thin-board scale). Venue fact (line 103) no longer mentions 1,196 or a 39-LGA total. |
| Leave 1,691 venues and 7.4 per 10,000 [S167][S002] unchanged | **Holds.** The figures, the 4.3 per 10,000 non-pitch rate, and the supporting detail are unchanged. A new sentence states that the figures use the tag definitions in Section 4.1 and cover the 29 councils. |
| Keep S170 and S171; remove only earlier-edition provenance | **Holds.** Line 112 still cites [S170] and [S171] (City of Perth; Public Order in Streets Act 1984 (WA)). "both were carried from Edition 4 and should be re-accessed" is now "both should be re-accessed before publication." Confidence remains Medium (not re-accessed this pass). Open question 13 still flags the re-access. |
| Remove the RSL renewal-messaging claim; G7 stays Medium | **Holds.** The inherited claim is gone from the fact paragraph and from Table 8.8. Confidence is "High for the ADF shares and for the non-partisan rule; Medium for RSL renewal as a gap (G7), because no current public source for RSL renewal messaging was verified this pass." ADF shares (6.5% / 2.8% / 4.0%, Census 2021) [S003] are unchanged. |
| Remove earlier-edition labels from open questions 3 and 11 | **Holds.** OQ 3 is now "Incorporated-associations URL" and keeps the 404 address plus [S221][S222]. OQ 11 drops the Ed4 citation note, records [S232] and [S233] as logged, and still does not quote threshold amounts. |
| 22 Nov HANDOFF addendum at the end of the draft | **Holds.** Lines 207–217. |
| No source-log edits | **Holds.** `sources/source-log.csv` is identical to `origin/main`. |

**G7 at Medium.** Still justified. Section 5 records G7 as RSL sub-branches, with ADF shares from [S003] and the renewal claim unverified. This draft correctly stops using the inherited claim and keeps Medium because no current public source was verified. That is conservative and right. The High label stays on the ADF shares only. Competing explanations under G7, G8 and G10 are unchanged and are not re-litigated.

**Facts and Assessment.** The rewritten 8.7 intro still flags **Assessment** after the housing facts. Charity, venue, street-event and RSL passages remain **Fact.** blocks, with Assessment paragraphs separate. Table 8.8 keeps a confidence column.

**Checker.** On the PR branch file: `Files checked: 1 · Errors: **0** · Warnings: 0`. Study-wide `--all --report` on `478a0a3`: 61 files, 467 errors (447 PAST-ED, 12 S7-WATCH, 8 S7-ADDR) and 149 warnings. None of those errors are in this 09 draft. They are pre-existing in other files, mainly the stale assembled draft in `final/` (243) and uncleaned A3 text in Sections 3, 5, 4 and 6. They are not introduced by PR #31.

HANDOFF blocks are exempt from PAST-ED and BOT checks (`tools/check_study.py`, `HANDOFF_START`). S021 and earlier-edition wording that remain in the HANDOFF (including the new addendum, the stale "Sources used" list at line 199, and "withdrawn 39-LGA" at lines 200–201) are working notes, not reader-facing text.

---

## 2. Fixes (apply in PR #31, then re-check the two lines)

| ID | Sev. | Location | Finding | Fix |
|---|---|---|---|---|
| F01 | Major | 8.7 start-here item 6, line 92 | Reader-facing text still says "do not cite the withdrawn 39-LGA board counts [S168][S169]". That is leftover earlier-edition wording. The charity fact was rewritten; this start-here line was not. | Delete the withdrawn-counts clause. Keep the G11 rationale. Leave [S168] on the Charity Register search (the action already points there). Drop [S169] from this sentence unless it is still supporting a remaining claim (advocacy rules belong in start-here 8.8 item 2, not here). |
| F02 | Minor | Table 8.8, Rotary / Lions / sheds / P&Cs row, line 152 | The cell still says "29-council P&C and shed counts are withdrawn." Same residual "withdrawn" language. Confidence "Low (counts)" can stay. | Replace with the same formulation as the line 28 fact: those counts "are not available as study-area figures." Do not use "withdrawn". |

No other dangling totals or KQ tags were found in the changed passages.

---

## 3. Notes (not fixes for PR #31)

**N1. HANDOFF inventory is stale.** Line 199 still lists S021 under "Sources used". Lines 200–201 still say "withdrawn 39-LGA venue and charity counts". Optional tidy when F01 and F02 are applied. Not a PAST-ED fail, because HANDOFF is exempt.

**N2. 1,196 and 39-LGA charity counts still appear elsewhere on this commit** (out of scope for PR #31, which edits only the 09 draft). Reader-facing or appendix hits:

- `02-area-profile/section-4-civil-overlay.md` lines 20 and 95 (Ed4 / Edition 1 Table 4.1; "1,196 OSM venues, 39 LGAs").
- `01-editor/appendix-H.md` line 56 ("not comparable with Edition 4's 1,196"; "Charity counts of 4,004 (39-LGA) are withdrawn").
- The stale assembled draft `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (several hits, including the pre-A3 8.8 venue paragraph).

Work-order and CR files also mention them, which is expected. These are A3 residuals for PERTH-01 / PERTH-02, not for this PR.

**N3.** S020 and S021 remain live rows in the source log (B2 / B3, titles still name Editions 1 and 4). Marking them withdrawn is issue #25 / CR-012, not this PR.

## Re-check, 22 Nov 2026 (PR #31 at 48de454)

- F01: line 92 now reads "the Charity Register is the search tool [S168]". The withdrawn 39-LGA clause is gone, and the G11 rationale is kept. **Closed.**
- F02: the Table 8.8 cell at line 152 now reads "29-council P&C and shed counts are not available as study-area figures." **Closed.**
- S021 has been removed from the HANDOFF "Sources used" list. The diff since 478a0a3 touches 3 lines only.
- Advisory, not blocking: the HANDOFF Confidence line (line 200) still lists "the withdrawn 39-LGA venue and charity counts (Section 4)" under High. This is HANDOFF-only, not reader-facing. The Section 4 residuals are referred to PERTH-01.

**Verdict: PR #31 CLEARED.**
