# HANDOFF — PERTH-01 fix round 1 + A3 (issues #7, #26)
- **From:** PERTH-01 Editor-in-Chief
- **To:** PERTH-07 Fact-Checker (CR-012 A3 check); coordinator for merge
- **Version:** Version 1.2-draft-PERTH-01-2026-11-22
- **Branch:** `fix-round-1/perth-01`

## Delivered
- `section-1-executive-summary.md`, `section-2-introduction.md`, `appendix-A.md`, `appendix-F.md`, `appendix-H.md`: A3 cleanup (no earlier editions, no S020/S021, no bot names); Note 1.12 wording updated to Amendment A1; A2 recorded as a method note (later release).
- `appendix-K-glossary.md` (new): issue #7 glossary, plus A2 terms ICN, MIS, AFSL, APRA AMCOS (and ASIC, co-operative).
- Lettering notes: Appendix H.3 (A–K; Appendix I is the open questions register; the source log carries no letter).
- Check: `python3 tools/check_study.py 01-editor/*.md` → 0 errors (was 32 PAST-ED errors in these files).

## Claims re-sourced or removed (for CR-012)
| File | Claim | Action |
|---|---|---|
| F, 2.3, 2.4 | Earlier 39-LGA totals (ERP 2,495,326; 16 of 120 uncontested; 1,196 venues; 4,004 charities, 1,290 / 234 / 39) | Removed. Current 29-council figures kept with their sources [S002][S009][S167]; charity count stated as not available (OQ-16) |
| F | "Unverified (Ed4 only)" items cited to [S021] (source-numbering note) | Removed; replaced by the rule that untraceable figures are removed or stated not available |
| F | Climate 200 gap: Susan Chapman (Forrest) $730,403 and Nathan Barton (Moore) $169,348 gift totals | **Amounts removed** (not re-derived; candidate returns not on disk). Forrest dropped (out of scope). Open item kept: Barton's return itemisation unchecked (OQ-29) |
| F | Values fit "Edition 4 definition" | Stated as the study's own definition |
| F | G11 "only score changed" (pass history) | Restated as the current score and its reason |
| F | AEC note "Edition 4 money figures not quoted" | Restated: only re-derived figures are quoted [S073] |
| H | H.1 edition comparison, [S021] finding-aid line; H.3 "Changes from Edition 4"; standing errata (Kalamunda 82 not 78; Woodside/Chevron cells; One Nation/Nationals 7 of 15; North Coast Post) | Removed. The current facts (Kalamunda 82 votes; Section 6.10 re-derived figures) stand in their own sections. H now: scope, running order (drafting, fact-check, figures, automatic checks, assembly) without naming who did it, A1 and A2 method notes, figure list, H.3 lettering |
| 2.2 | "same standing limit as Edition 4" (manuals) | Restated as a current limit |
| 2.3 | Dawesville / Murray-Wellington "among Edition 4's closest" | Restated: not profiled because no in-scope overlap [S004][S019] |
| 2.4 | "Unverified (Ed4 only)" items [S021] | Removed; rule restated |
| 1.1 KQ3 | G11 "fell out of top three because Edition 4 counts withdrawn" | Restated as current: no 29-council board count (OQ-16) |
| 1.3, App. A | OQ-13 "still a 39-LGA Edition 4 figure" [S021] | Restated: 25–34 rate not yet derived for the 29 councils; no S021 cite. **PERTH-03** must still re-source or remove the 12.4% / 16.2% rate in 5.3/5.4 |

## Amendment A1 wording (Note 1.12)
2.2 table and rationale, 2.4 Section 7 bullet, F (new "Connection mapping, both sides" note with the five conditions and the 6.1/7.1 non-comparability), H.1 method note, 1.1 KQ6 sentence.

## Open questions
1. Section 1 / Appendix A were not changed for the fix round findings beyond A3: no open PR had been cleared at the time of writing (see `final/assembly-notes-draft-02.md`). Re-check the 8.9 top five once PERTH-06's PR clears.
2. K.4 definitions need A2 official-source cites once PERTH-07 assigns S-IDs.
3. Release tag `v1.0` and title "First edition" are applied at assembly (final/ draft-02).

## Legitimate-use test
Passed. Public sources only; people only in public roles; Section 7 descriptive; no action targets left-side groups; no group framed as a node to disrupt, isolate or counter; no group-watching indicators.
