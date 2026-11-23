# CHECK REPORT CR-018: PR #51 re-check (PERTH-05, Section 7)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2, First edition v1.0 |
| **Scope** | Re-check of open PR #51 (`perth-05/cr-009`) at head `0b875561cbf626c32223dd5eadb672e29cbfc6df` (“PERTH-05: CR-010 c-e, CR-009 F07, CR-017 F03-F04 — Section 7”), against CR-017 F03 and F04, CR-009 (including F07), and CR-010 items (c), (d) and (e). Review of 7.11 public-evidence column, withdrawal of S157, re-citation of the 47 reach scores, FNDICWC sourced to S259 rather than Wikipedia S146, and 7.14(d)–(e) against the Section 7 descriptive-only rule, the people rule, A1 (organisation-level), and no targeting. Assignment of S261–S263 for P05-02–P05-04. Compared with the previous PR head `de3a8fb8ef2c8cf65188c73462654e4437c57ea7`. Review worktree `/workspace/wt-pr51` (detached at `0b87556`); no checkout in the shared folder. |
| **Date** | 23 Nov 2026, 8:30 pm AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | `git fetch` and inspect `0b87556` and `git diff de3a8fb..0b87556` in `/workspace/wt-pr51`. Read published Section 7 (text before the HANDOFF block) and the 7.11–7.14 extract. `python3 tools/check_study.py` on the two PR files. Curl/DOI checks already completed for P05-02, P05-03, P05-04 and FNDICWC (S259). Source-log append of S261–S263 is on `perth-07/cr-017` (PR #52) in `/workspace/wt-cr017-rel`. Authoring files under `05-left-landscape/` were not edited. Appendix I was not edited. |
| **Checker result** | On PR #51 at `0b87556`, against the source log on that branch (main-line, ending at S243 plus whatever is already there; S259 is not yet merged): **3 errors, 3 warnings.** All three errors are `CIT` for `[S259]` at `section-7-left-landscape.md:149`, `:341`, and `7.11-7.14-for-PERTH-04.md:66`. Those errors are expected until PR #52 merges (S259 is already logged there). The three warnings are existing `UNVERIFIED` wording in the 7.3 / 7.9 “minimal or unverified Perth presence” scale, not a new fail. |

## Verdict: **PASS WITH FIXES**

0 Critical / 0 Major / 1 Minor.

PR #51 at `0b87556` lands CR-017 F03 and F04, confirms CR-009 F07, and lands CR-010 (c), (d) and (e). Published Section 7 no longer cites S157 or Wikipedia S146. FNDICWC in 7.7 and 7.11 row 43 cites `[S259]`. Anna Copeland is kept on the 7.7 SCALES row and cited to `[S030]`. The 7.11 table keeps a public-evidence column and all 47 rows carry a citation. 7.14(d)–(e) remain descriptive, organisation-level, and free of targeting. The only remaining authoring fix is the mechanical swap of the three provisional 7.14(d) IDs now that they have master numbers (F01 below). Do not merge PR #51 until that swap is applied (or apply it immediately after #52 is in). Do not post a GitHub comment from this report.

---

## Fixes

**F01. Minor — PERTH-05 (text).** In 7.14(d) of `05-left-landscape/section-7-left-landscape.md` and in the matching table in `05-left-landscape/7.11-7.14-for-PERTH-04.md`, make these three citation swaps and no other wording changes:

- Union membership rate and tenure: replace `[P05-02]` with `[S261]`.
- Why people join or leave unions: replace `[P05-03]` with `[S262]`.
- Why people volunteer, and why they do not: replace `[P05-04]` with `[S263]`.

Exact current source cells, and the required replacement (section 7 lines 497–499 at `0b87556`; extract lines 146–148 are identical):

- `ABS, *Trade union membership, August 2024* [P05-02]` → `ABS, *Trade union membership, August 2024* [S261]`
- `David Peetz, "Why Join? Why Stay? Instrumentality, Beliefs, Satisfaction and Individual Decisions on Union Membership," *The Economic and Labour Relations Review* 9, no. 1 (1998) [P05-03]` → same citation with `[S262]`
- `ABS, *General Social Survey: Summary Results, Australia, 2025* [P05-04]` → `ABS, *General Social Survey: Summary Results, Australia, 2025* [S263]`

In the extract's source inventory at the end, retitle the P05-02, P05-03 and P05-04 rows as S261, S262 and S263 (they already note “to become S261–S263”). P05-01 should not receive a new S-ID; it is already S259, logged on PR #52. After the swap, update the extract intro so it no longer calls P05-02–P05-04 provisional. The HANDOFF may be shortened once this is done; do not otherwise rewrite it.

S261, S262 and S263 are now in `sources/source-log.csv` on `perth-07/cr-017` (this report). They will be visible to `check_study.py` on the PR #51 branch only after #52 merges, or if that branch is rebased onto main after the merge. Until then, a CIT warning for S261–S263 would be the same class of expected lag already seen for S259.

---

## Findings

### CR-017 F03 — 7.11 public evidence, S157 gone, 47 scores re-cited — **PASS**

Published 7.11 (and the extract, which matches 7.11 line for line, 77 lines) has a public-evidence column. `[S157]` does not appear in published Section 7 or in the extract body. The earlier “carried from Ed. 2” / crowd-count inheritance wording is gone from the score-4 footnote, which now reads only: “Score 4 for FOPWA and Invasion Day Boorloo rests on the public record cited in the evidence column, including the August 2025 FOPWA peak [S110, S111] and the recurring Invasion Day rally [S124, S126].” All 47 table rows carry a source citation. Rows 46 (Red Flag) and 47 (Partisan) still use “(as above)” for the reach figure and cite `[S088]` and `[S079, S102]` respectively; that is consistent with the combined media score already noted in row 45, and is not a fail.

### CR-017 F04 — FNDICWC cites S259, not S146 — **PASS** (CIT lag until #52 merges)

The 7.7 FNDICWC row (section 7 line 149) and 7.11 row 43 (line 341; extract line 66) now cite `[S259]`, not `[S146]` or `[P05-01]`. Wikipedia S146 is not cited in published Section 7. The extract source inventory mentions S146 only as a replaced ID in the S259 row (“replaces S146 / P05-01”), which is not a citation. S259 (`https://www.deathsincustody.org.au/`, HTTP 200) is already logged on PR #52. The organisation-site wording (“no 2025–26 activity found there (23 Nov 2026). Evidence of current public activity is limited.”) remains supportable on the check already recorded: dated media visible on the site were 2020 uploads; 2025–26 activity was not found. The three CIT errors PERTH-05 reports are the same three this check produced, and are expected until #52 merges.

### CR-009 F07 — Copeland kept, cites S030 — **PASS**

The 7.7 SCALES Community Legal Centre row still names Supervising Solicitor Anna Copeland in a public-role capacity and cites `[S030]`: “Co-counsel in the case above. Supervising Solicitor Anna Copeland was quoted in the release [S030]”. That is the permitted people-rule use confirmed in CR-017.

### CR-010 (c) — CPA – Perth Branch; Grandparents for Climate Action / Voices for Climate — **PASS**

Table 7.10b and the 7.10a host column now use the consistent study short forms **CPA – Perth Branch** and **Grandparents for Climate Action / Voices for Climate**. The previous short forms “CPA-WA” and “Voices for Climate Collective” no longer appear as host names. A 7.10a note (line 201) records the source-listing variants, as requested: “Host names use the study's consistent short forms (see Table 7.10b). Event listings sometimes use "CPA-WA" and "Voices for Climate Collective".” Related 7.3 / 7.4 / 7.8 wording was aligned in the same pass (for example, “anti-racism forum with CPA – Perth Branch”; “Socialist Alliance WA and CPA – Perth Branch forum”; Peace Train host named as Grandparents for Climate Action / Voices for Climate).

### CR-010 (d) — Socialist Alternative–Red Flag typed as publisher / outlet, citing S088 — **PASS**

The 7.10 structural-tie list now reads: “Socialist Alternative and Red Flag (publisher / outlet) [S088].”

### CR-010 (e) — KQ6 tag on 7.8 — **PASS**

Section 7.8 now opens: “The table lists publicly visible media, cultural organisations and event hubs. [KQ6]”

### 7.14(d)–(e) descriptive-only, people rule, A1, no targeting — **PASS** (IDs still provisional until F01)

7.14(d) reports national published findings (ABS union membership, Peetz 1998, ABS General Social Survey 2025) and does not infer those findings about any named Perth organisation. 7.14(e) ranks sourced turnout only. People appear only in public roles (Copeland is in 7.7, not in 7.14). There are no recommendations, tactics, targeting, or vulnerability analysis in the published 7.14 text. The claim checks already recorded still hold:

- **P05-02 / S261** (ABS *Trade union membership, August 2024*, released 9 Dec 2024, HTTP 200): 13.1% / 1.6 million; first rise since 2011; WA 11.8% in the state table (lowest; the page headline rounds this to “lowest (12%)”); 66% of members with tenure of five years or more. Grade **A1**. High confidence in the table is appropriate.
- **P05-03 / S262** (Peetz 1998, *ELRR* 9(1), DOI `10.1177/103530469800900106`, HTTP 200 to the Cambridge Core abstract): sympathy as the strongest influence on joining; exit more a function of perceived instrumentality; delegate satisfaction a key influence. Grade **B2** (peer-reviewed journal; abstract verified, full text not re-read on this pass). Medium confidence in the table is appropriate.
- **P05-04 / S263** (ABS *General Social Survey: Summary Results, Australia, 2025*, released 6 May 2026, HTTP 200): 23% unpaid voluntary work through an organisation; 65% “Help others or community”; 63% “Personal satisfaction or to do something worthwhile”; 47% “No time”; 36% “Not interested or no need”. Grade **A1**. High confidence in the table is appropriate.

### Extract sync

The 7.11 body in the extract is identical to the section file. The 7.14 body matches until the section file continues into Appendix D and the extract continues into its source inventory. That is the intended split.

### What this commit changed relative to `de3a8fb`

`0b87556` touches only `05-left-landscape/section-7-left-landscape.md` and `05-left-landscape/7.11-7.14-for-PERTH-04.md` (47 insertions, 39 deletions). Besides the F03/F04 S259 swap and the shortened score-4 footnote, it applies the CR-010 (c)–(e) name, type and KQ-tag edits listed above and records in the HANDOFF that Copeland is kept on `[S030]` and that P05-02–P05-04 should become S261–S263. The source log was correctly left unedited on that branch.

---

## S261–S263 (logged this report)

Appended to `sources/source-log.csv` on `perth-07/cr-017` (PR #52). URLs curl-verified HTTP 200 on 23 Nov 2026, AWST. The log range is now S001–S263. E.7 was not rebuilt: these IDs are not yet cited in draft-02.

| ID | Title | URL | Grade | From |
|---|---|---|---|---|
| S261 | Trade union membership, August 2024 (ABS; published 9 Dec 2024) | https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/trade-union-membership/latest-release | A1 | P05-02 |
| S262 | Why Join? Why Stay? Instrumentality, Beliefs, Satisfaction and Individual Decisions on Union Membership, *The Economic and Labour Relations Review* 9(1) (1998) | https://doi.org/10.1177/103530469800900106 | B2 | P05-03 |
| S263 | General Social Survey: Summary Results, Australia, 2025 (ABS; published 6 May 2026) | https://www.abs.gov.au/statistics/people/people-and-communities/general-social-survey-summary-results-australia/latest-release | A1 | P05-04 |

---

## Out of scope / not done

- Appendix I was not edited.
- PERTH-05's Section 7 files were not edited.
- This branch was not merged. No GitHub comments were posted.
- The three expected `[S259]` CIT errors will clear when PR #52 is merged into main (or when PR #51 is rebased onto a main that includes S259). They are not a reason to reopen F04.

## Addendum (23 Nov 2026, 8:35 pm AWST): F01 re-check

PR #51 head `f3acb3f`: 7.14(d) in `section-7-left-landscape.md` (lines 497–499) and the extract (lines 146–148) now cite [S261], [S262] and [S263]. No P05-0x IDs remain in the published text, and no other wording changed. **#51 CLEARED at f3acb3f.** Merge only after #52, because S259 and S261–S263 are logged there. The remaining CIT errors on main are expected until then. Optional tidy-up, not blocking: the HANDOFF/extract inventory still describes S259 as "not yet logged". It is logged on #52.
