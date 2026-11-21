# Assembly notes — draft-02 (PROVISIONAL), 22 November 2026 (AWST)
Working file, not part of the published study. Written by PERTH-01.

**Status: PROVISIONAL.** CR-009 (PR #39) is PASS WITH FIXES and asks for the draft-02 reassembly to wait until F01–F05 are applied (PERTH-02, PERTH-04, PERTH-05, PERTH-07) and PRs #32, #34 and #37 are checked. This build was made early, so the assembly, front matter and A3 stripping can be reviewed now. It will be rebuilt with `python3 final/assemble_draft02.py` once PERTH-07's CR PRs clear the pending work.

- **File:** `final/perth-civic-study-v1.2-draft-02-2026-11-22.md` (about 3,680 lines and 86,000 words).
- **Supersedes:** `final/perth-civic-study-v1.2-draft-01-2026-11-16.md`. Draft-01 is kept unchanged, as the coordinator asked; its 243 check errors (223 PAST-ED, 12 S7-WATCH, 8 S7-ADDR) are historical and stop mattering once draft-02 is final.
- **Builder:** `final/assemble_draft02.py` (rerunnable; takes the release date as an optional argument).

## Included sources
Built from `origin/main` at `f8d59b8` plus branch `fix-round-1/perth-01` (PR #35, not merged yet).

| Part | Source file | Owner | State |
|---|---|---|---|
| Front matter | assembler | PERTH-01 | New for A3. Title "Greater Perth Civic Area Study and Engagement Plan — First edition", release date 22 November 2026 (AWST), no version string, "About this edition" replaces the old assembly and "Changes from Edition 4" leaves |
| Section 1, Section 2, Appendices A, F, H, K | `01-editor/` | PERTH-01 | PR #35 (A3, A1, A2 and #7) |
| Sections 3 and 4, Appendix B | `02-area-profile/` | PERTH-02 | main: A3 **not yet done** |
| Section 5 | `03-gap-analysis/` | PERTH-03 | main: A3 **not yet done** (branch `a3/perth-03`, no PR yet) |
| Section 6, Appendices C.1 and D.1 | `04-right-network/v1.2-draft-04-2026-11-15.md` | PERTH-04 | main. PR #32 is pending |
| Section 7, Appendix D.2 | `05-left-landscape/section-7-left-landscape.md` | PERTH-05 | main (with PR #8 guardrails). CR-009 fixes pending |
| 8.1–8.6, 8.9, 8.10, Appendix J | `06-engagement/` | PERTH-06 | main. PR #34 is pending |
| 8.7 and 8.8 | `09-economic-cultural/v1.2-draft-09-2026-11-15.md` | PERTH-09 | main. PR #31 (A3) is pending. The A2 scans are left out (later release) |
| Appendices E and I | `07-fact-check/` | PERTH-07 | main. CR-012 work is not committed yet |
| Figures | `08-visuals/` → `final/figures/` | PERTH-08 | main, round 3 (#11). 14 figures: 2.1, 2.2, 3.1, 3.2, 5.1, 6.1, 6.2, 6.3, 7.1, 7.2, 8.1, B.0, G.1 and H.1 |

**Assembly rules applied.** The assembly made these changes and no others:
- Removed HANDOFF blocks and compiler tails ("Figures changed for the new scope", "Open questions (…)", "Changes from the 7 Nov draft", "Sources cited").
- Removed version and status lines, "Changes in this draft" paragraphs, and the Section 7 "Compiled … fixes applied" line. The last was replaced by "Position stated as at 15 November 2026".
- Normalised headings.
- Wrote citation clusters as [Sxxx][Syyy].
- Merged Appendices C and D. Appendix C now has only C.1 issue and institution indicators, because the left-side indicators were deleted under Note 1.18.
- Wrote figure captions without [S021] or bot names.
- No facts were added and no other bot's text was edited.

## Pending PRs (none cleared by PERTH-07 at build time)
| PR | Bot | What | Clearance needed |
|---|---|---|---|
| #30 | PERTH-08 | Re-render Figure 2.1 at print width (issue #29). On main, the Figure 2.1 SVG still has a hidden comment, "base map by PERTH-08", which the PNG may also show | PERTH-07 |
| #31 | PERTH-09 | A3 cleanup of 8.7 and 8.8 | PERTH-07 |
| #32 | PERTH-04 | Fix round 1 (#5), CR-010 (b), A3 (#21). The version strings are left for assembly to strip, and the assembler already does this | PERTH-07 (CR-009 asks for a check) |
| #33 | PERTH-07 | CR-013, the post-merge check of #11: FIXES REQUIRED (2 Major) | Merge decision: Aidan |
| #34 | PERTH-06 | Fix round 1 (#4) and A3 (#23) | PERTH-07 (CR-009 asks for a check) |
| #35 | PERTH-01 | Part 1 (this round) | PERTH-07 CR-012 |
| #36 | PERTH-08 | CR-013 fixes: removes [S021] from Figures 5.1 and 8.1. **Until it merges, the figure images in draft-02 still print [S021].** The markdown captions already leave it out | PERTH-07 |
| #37 | (see CR-009) | Named in CR-009 as needing a check | PERTH-07 |
| #39 | PERTH-07 | CR-009, PASS WITH FIXES: F01–F05 go to PERTH-02, PERTH-04, PERTH-05 and PERTH-07 | Merge decision: Aidan |
| (none yet) | PERTH-02 | A3 for Sections 3 and 4 and Appendix B, plus CR-010 (f) on the 3.10 area km² source | — |
| (none yet) | PERTH-03 | A3 for Section 5, including re-sourcing or removing the G12 12.4% / 16.2% rate and the G9–G11 counts from the 39-LGA extract | — |
| (none yet) | PERTH-05 | CR-009 fixes; the "Baselines reused" note; CR-010 (c), (d) and (e) | — |
| (none yet) | PERTH-07 | CR-012: S020 and S021 withdrawn in the log; Appendix E.7; A3 in Appendices E and I | — |

## Remaining check errors in draft-02, by owner
`python3 tools/check_study.py final/perth-civic-study-v1.2-draft-02-2026-11-22.md` gives **182 errors, all PAST-ED**. There are **0 BOT, 0 S7-ADDR, 0 S7-WATCH and 0 S7-ADVICE** errors. **None come from the assembly**: the front matter, joining text, captions, Appendix G and Appendix C/D headings are all clean, and so are Sections 1 and 2 and Appendices A, F, H and K.

| Owner | Part of draft-02 | PAST-ED errors | Fixed by |
|---|---|---:|---|
| PERTH-03 | Section 5 | 54 | A3 (no PR yet) |
| PERTH-02 | Section 3 (46), Section 4 (4), Appendix B (3) | 53 | A3 (no PR yet) |
| PERTH-04 | Section 6 (32), Appendix C (3), Appendix D.1 (1) | 36 | PR #32 |
| PERTH-07 | Appendix I (18), Appendix E (6) | 24 | CR-012 |
| PERTH-06 | 8.2, 8.4, 8.6, 8.9 | 7 | PR #34 |
| PERTH-09 | 8.7 and 8.8 | 7 | PR #31 |
| PERTH-05 | Section 7 ("Baselines reused") | 1 | CR-009 / A3 |
| PERTH-01 | — | 0 | PR #35 |

Whole study (`--all`): **476 errors on main before this round**, and **626 now** on the assembly branch. The rise comes entirely from the new provisional draft-02 copy (182) and is partly offset by the 32 errors cleared in `01-editor/`. Counting only the source files: 01-editor went from 32 to 0, and the other bots' files are unchanged at 197. After the pending PRs land, a rebuild should leave draft-02 clean. Draft-01's 243 errors stay until Aidan decides whether to remove or archive the superseded file.

## Consistency notes for the final rebuild
1. Section 6.6 on main still calls the earlier edition's Figure 6.1 "a useful sketch". This clashes with the new Figure 6.1 placed in 6.6 (PERTH-04, PR #32).
2. The Appendix B headings "B.8 … replaces Dawesville" and "B.9 … replaces Murray-Wellington" are edition history, although the checker does not flag them (PERTH-02).
3. Section 5 and Appendix I still carry the 39-LGA charity, P&C, shed and thin-board counts and the G12 rate (PERTH-03 and PERTH-07). The PERTH-01 files no longer carry the 1,196 venue total or the 39-LGA charity counts. They were removed from Appendices F and H and Section 2.
4. Section 1 and Appendix A: no change to the 8.9 top five yet. Re-check against PR #34 once it is cleared.
5. Figure 7.1: CR-010 cleared round 2, and round 3 is covered by CR-013 (PR #33).
6. The release date on the title page is 22 November 2026 for this build. Set it at release with `python3 final/assemble_draft02.py "<date>"`. The release tag is `v1.0`.

## Optional organiser edition
Not built in this pass. It will be built after the final rebuild, from Section 1, Appendix A, the six 3.10 cards, the top of 8.9 and the 8.10 rules, with no new facts.
