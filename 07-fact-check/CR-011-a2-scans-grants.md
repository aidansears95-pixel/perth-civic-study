# CR-011 — CHECK REPORT: Amendment A2 (sector and venture scans, grants map) and related PRs, post-merge

**Checker:** PERTH-07 Fact-Checker and Source Librarian · **Date:** Monday 23 November 2026, AWST (UTC+8)
**Base:** `origin/main` at `e8afca8` (Merge #59). This is a **post-merge** check: #49, #50, #51, #52, #53, #54, #55, #56, #57, #58 and #59 were all merged on 23 Nov 2026 between 19:52 and 20:37 AWST, before CR-011 was complete.
**Scope:** 8.7 and 8.8 A2 parts (`09-economic-cultural/v1.2-draft-09-2026-11-22.md`, from #42, #49 and #56); Tables 3.3b and 3.3c and OQ-13 (#50); Figure 8.7 as redrawn in #59; 8.2.1 and 8.9.5 (#58); the top-five fix (#54); confirmation of CR-017 F01–F08 on main; S-IDs for every remaining provisional P02-nn and P09-nn.
**Not edited:** Appendix I. Nothing posted on GitHub. Nothing merged.

## 1. Verdicts

| PR | Owner | Subject | Verdict |
|---|---|---|---|
| #42 (merged) | PERTH-09 | A2 sector, enterprise and cultural-venture scans (P09-01 to P09-30) | **PASS WITH FIXES** (F01, F02, F04–F06, F10, F12) |
| #49 (merged) | Coordinator (text now owned by PERTH-09) | Grants and funding map, Tables 8.7c–8.7e and 8.8 funding (P09-31 to P09-65) | **PASS WITH FIXES** (F02, F03, F07, F08, F09, F11) |
| #50 (merged, bcbecd4) | PERTH-02 | Table 3.3b (G54), Table 3.3c (CABEE), OQ-13 | **PASS WITH FIXES** (F13–F16). Every figure re-derived independently and matched. |
| #56 (merged, 21766e4) | PERTH-09 | Table 8.7b re-score; 8.8 volunteering evidence | **PASS WITH FIXES** (F04, F10, F12). Every old→new cell in the 23 Nov HANDOFF addendum verified. |
| #59 (merged, e252d12) | Coordinator / PERTH-08 figure | Figure 8.7 redraw | **PASS.** Figure values match Table 8.7b. |
| #58 (merged, 81fbc2e) | PERTH-06 | 8.2.1 A2 intake and 8.9.5 A2 companions | **PASS WITH FIXES** (F17, F18). Stronger Communities date verified. |
| #54 (merged, 184ce95) | PERTH-01 | CR-017 F02 top five; F08 OQ wording | **PASS.** One follow-up at reassembly (F19). |
| Issue #2 work (#51, merged 069c907) | PERTH-05 | Section 7 guardrails, 7.11, 7.14 | **PASS** (cleared in CR-018 at f3acb3f; the merge commit adds no Section 7 change). No new fixes. |

**Overall:** A2 is fit to publish once the S-ID swaps (F02, F16, F17) and the two Major wording fixes (F01 WAEC, F03 CSRFF) are applied and draft-02 is reassembled (F19). No people-rule, Section 7, A1, A3 or scope breach was found in the A2 material.

## 2. Method

- **URLs.** All 65 P09 URLs and the four P02 files were fetched with `curl` on 23 Nov 2026 (AWST). 60 returned HTTP 200 (four via redirects, recorded in the log). P09-39 and P09-65 return **HTTP 404** (F03, F09). P09-32, P09-52 and P09-54 return HTTP 403 to automated fetches; P09-32 was read with a second fetch tool, and P09-52 / P09-54 were confirmed from the search-index copy and, for Gosnells, the Council's own guidelines PDF. Those two are graded A2, not A1.
- **Figures.** Each quoted amount, date and quotation was text-matched against the fetched page (about 300 strings). Mismatches are the fixes below.
- **Recomputation (PR #50).** `07-fact-check/CR-011-recompute.py` re-derives Table 3.3b (G54), the OQ-13 rates (G23) and Table 3.3c (CABEE cube 10) from freshly downloaded ABS files (MD5-identical to PERTH-02's copies), using the 29-LGA sub-region table on main. Run: `python3 07-fact-check/CR-011-recompute.py /path/to/data` (data folder holds the unzipped DataPack as `gcp/` and `8165DC10.xlsx`).
- **Scores.** Every Table 8.7b and 8.8b total was re-added and the rank order re-run with the published tie-breaks.
- **Checker.** `python3 tools/check_study.py` on the five A2-touched authoring files: **0 errors**, 1 older UNVERIFIED warning (`02-area-profile/section-3-area-profile.md:400`, pre-existing, outside A2). `tools/build_source_list.py` re-run: E.7 lists 235 sources cited in draft-02, unchanged, because draft-02 has not yet been reassembled with the new S-IDs (F19).

## 3. Findings by area

### 3.1 PR #50: Tables 3.3b, 3.3c and OQ-13 (PERTH-02)

- **Table 3.3b: all match.** 999,621 employed usual residents; 141,853 in health care (14.2%). Every cell for the six sub-regions and the 29 councils matches to 0.1 point. Rank order matches: education 88,570 > retail 88,247 > construction 87,711.
- **Top-eight note: one error.** In the South-eastern suburbs, mining (7,850) is **tenth**, behind professional services (9,539), manufacturing (9,518) and public administration (8,286). The text says "ninth" (F13).
- **Table 3.3c: all match.** The method is the sum of each LGA's published "Total" row: 195,766 → 204,989 (+9,223, 4.7%). Every sub-region total and net figure matches, as do the division cells: construction 34,964; professional services 29,076; transport 25,036; mining 2,800, of which 1,750 are in Inner Perth / CBD; South-eastern transport +1,291 (+19.1%) to 8,059, 26.6% of the sub-region. Because the ABS perturbs cells, the division cells sum to 204,996, not 204,989 (F15, a note only).
- **OQ-13: matches.** 33,374 of 288,103 = 11.6%; 244,067 of 1,602,380 = 15.2%. By sub-region: South-eastern 10.5%, Northern 10.7%, Eastern & Hills 11.1%, Fremantle & south 11.1%, Inner 15.3%, Western 18.1%. The claim "lowest of any age band under 85" holds: the next lowest are 55–64 and 75–84, both 14.4%; 85+ is 5.8%.
- **CABEE context: matches.** Release dates confirmed: cube 10 released 16 Dec 2025; the July 2022 – June 2026 release on 18 Aug 2026; LGA cubes due 18 Dec 2026, shown on the ABS page as a future release. WA 2025–26 figures (cube 1, Table 4) match: entries 46,619, exits 34,824, 278,520 businesses, +12,248 (4.6%).
- **JSA OSL: matches.** Every unit-group rating named in Section 3.3 was checked in the 4-digit list. All match, including Painters S, Cabinet and Furniture Makers S, Construction Managers R, Drillers, Miners and Shot Firers R, Enrolled and Mothercraft Nurses R, and Nursing Support and Personal Care Workers NS.
- **Mining inference: Fact/Assessment problem.** The sentence "Mining employs 6.4% of residents, more than the 1.4% share of local businesses … so many mining jobs sit outside the worker's home council" does not follow. It compares a share of employed residents with a share of business *counts*. Mining businesses are few and large, so a 1.4% count share says nothing about where the jobs are (F14; the same point is F04 for PERTH-09).
- **Scope and Census year: correct.** All 29 LGAs and the six sub-regions are used. Census figures are 2021. No 39-LGA figure appears.

### 3.2 8.7 and 8.8 A2 text (PERTH-09; #42, #49, #56)

- **Table 8.7b: arithmetic correct.** All 11 totals re-add correctly. Ranks follow the published tie-breaks. Care (Demand 5), professional services (2.5) and security (2) tie on 18, in that order. Mining (Demand 3) ranks ahead of alcohol-led hospitality (2.5) on 16.
- **#56 addendum: every old→new cell verified.** All 13 changed cells were checked against `git diff` main@#49 → 21766e4. The "old" text matches main before #56, and every new sub-region figure matches the recomputation. Examples: Northern construction 10.4% / 22.8%; South-eastern construction businesses +8.1%; Inner Perth / CBD accommodation and food 8.3% / 4.6%; South-eastern accommodation and food businesses +10.7%; professional services 13.7% / 15.1% and 20.4% / 20.1%, South-eastern +6.0%; health care 12.9–18.8%, Eastern & Hills +8.7%, South-eastern +8.6%; administrative and support 3.4% (South-eastern and Northern), South-eastern +8.9%; electricity, gas, water and waste 0.9–1.2%; manufacturing 6.4% / 6.3% and 4.8% of businesses.
- **#56 Demand changes: correct.** Professional services 3 → 2.5 (total 18.5 → 18, rank 4 → 5) and alcohol-led hospitality 3 → 2.5 (16.5 → 16, rank 8 → 9) follow from the JSA unit-group ratings, which were verified. The ABS release-date correction is right.
- **Table 8.8b: correct.** All 9 totals re-add correctly. The lecture series ranks ahead of publishing on the Sustainability tie-break (3.5 v 3). No score changed in #56, which is consistent with the stated Pipeline rule.
- **Figure 8.7 (#59): matches.** `08-visuals/a2_common.py` parses the merged Table 8.7b. The SVG labels read "Professional services (18)", "Alcohol-led hospitality (16)" and "Mining and resources services (16)". All 11 Demand / Ease / Network values and totals match the table.
- **WAEC wording: Major (F01).** The $2,700 and $2,900 figures are **not two different thresholds**. Both are the Electoral Act 1907 s 175AC "specified amount": $2,700 for 2025–26 and $2,900 from 1 July 2026 (WAEC update of 1 Jul 2026 [S330]). The submitting-a-return page [S280] quotes both figures without saying so. As written, 8.7 reads as if $2,700 is today's disclosure threshold. It also sits out of line with 8.10, which uses $2,900 [S234].
- **CSRFF: Major (F03).** P09-39 (CITS guidelines) is HTTP 404. The CITS CSRFF page, reviewed 23 Nov 2026, says the fund is **under review (July–November 2026), funding closed, updated guidelines by the end of 2026, rounds opening February 2027** [S331]. The amounts quoted in row S2 still match the 2025–26 guidelines at the older DLGSC address [S225] (page reviewed 2 Feb 2026). Row S2 needs the review status.
- **Spot errors (Minor):**
  - JSA quote truncated (F05).
  - P09-10 wording overstates the insurance attribution, and the article date is 20 Jul 2023, not 22 Jul (F06).
  - The Bunnings page now shows Round 2 opening 27 Jan 2027 (F07).
  - Gosnells' guidelines exclude external venue hire and political-campaign or lobbying applications (F08).
  - FRRR URL dead (F09).
  - Table 8.7b caption still says "as at 22 November" (F10).
  - Stronger Communities time zone (F11).
  - Stale "not yet fact-checked" wording (F12).
- **Verified correct (selection).**
  - Henderson: $12 billion, about 10,000 direct jobs, about $25 billion total.
  - Cockburn: 7,500 / almost 2,000 jobs. Kwinana: 8,500 jobs, "as early as late 2027".
  - WAM "two thirds".
  - Liquor licences: 14 / 60 / 90 days.
  - EO Act exception for "less than six employees".
  - MIS registration above 20 members; co-operative Form 1 at least 35 days before; builder registration $20,000 / $50,000.
  - Every Table 8.7c amount and date, including Stronger Communities, Creative Australia, NLA, CITS Round 2, OMI, Heritage, Communities, Road Safety, NRM, Coastwest ($522,588, 15 grants), WasteSorted and the Gaming Community Trust.
  - City of Perth (8 weeks; anti-lobbying), Cambridge, Kalamunda.
  - Perpetual, Ian Potter, Telethon, ASF (5%; twice-monthly remittance), ACF.
  - Synergy (18 grant rows and 8 laptop rows on the page).
- **People rule: passes.** No private individual is named. Private venues and staff named in P09-10 and P09-12 stay in the source titles only. Companies and foundations appear only as publishers of an open programme, which meets the coordinator's naming rule. Ministers appear only in source titles (public roles).
- **A3: passes.** No earlier-edition wording, no bot names, and no citation of S020 or S021.
- **Section 7 and A1:** not touched.
- **Facts v Assessment:** labelled throughout, except the mining inference (F04).
- **KQ tags:** present and apt; KQ8 is the main tag.

### 3.3 8.2.1 and 8.9.5 (PERTH-06; #58)

- **Table 8.2a / 8.2b: match.** Totals, rank order and sub-region readings match Tables 8.7b and 8.8b on main. The statement that Inner Perth / CBD "holds most mining businesses" is correct: 1,750 of 2,800 (62.5%).
- **Stronger Communities Round 10: verified.** On the official programme page (business.gov.au, read 23 Nov 2026): "The closing date for MP nominations is 30 November 2026 at 5:00pm AEDT", which is **2:00pm AWST**. Invited applications close Tuesday 19 January 2027, 5:00pm AEDT. 8.9.5's "do in November 2026", with an approach to the MP "of whichever party", is correct and non-partisan. Add the AWST time (F18).
- **Note 1.18 legitimate-use test: all pass.** Each 8.9.5 companion is a lawful public process, open to anyone, aimed at no group, and carries its advice flag.
- **Citations:** 8.2.1 and 8.9.5 still carry provisional IDs (F17).

### 3.4 Note 1.18 legitimate-use test: start-here candidates (8.7 sector ×4, enterprise ×4, grants ×4; 8.8 ventures ×4)

All 16 pass: each is lawful, public, open to all, aimed at no group, carries no boycott or blacklist element, and flags legal points for advice. Conditions:
- **Grants #1:** change the example (F08).
- **Grants #2:** keep "whoever holds the seat" / "of whichever party" wording.
- **Enterprise #2:** the directory stays opt-in and supplier-only, as written.
- **Enterprise #3 and the pooled-fund pathway:** remain "obtain professional advice", not a recommendation.

### 3.5 PR #54 (PERTH-01)

- **Top five: matches.** Section 1.2, Appendix A and the Appendix H Figure 8.1 line now read SH-01 to SH-04 plus SH-06, with SH-05 sixth. This matches Table 8.9b on main (rows 5 = SH-06, 6 = SH-05) and the Figure 8.1 script's assertion.
- **F08 wording: in place.** OQ-01 now cites [S260], applied through #59. OQ-13 points to Section 5. Appendix I is untouched.
- **Residual at reassembly.** Draft-02 line ~3301 (Appendix E text) still says "SH-01 to SH-05 are retained as the published top five". The source file on main is already corrected (#52), so this clears at reassembly (F19).

## 4. CR-017 fixes on main (post-merge confirmation)

| CR-017 item | Owner | On main? | Evidence |
|---|---|---|---|
| F01 Section 5 P03 → S244–S258 | PERTH-03 | **Yes in source; not yet in draft-02** | `03-gap-analysis/section-5-gap-analysis.md`: 26 citations of S244–S258, 0 of P03. `final/…draft-02` still carries P03-01 to P03-15 (Table 5.x lines ~1017–1031): F19 |
| F02 top five | PERTH-01 | **Yes** | §1.2, App. A, App. H (see 3.5) |
| F03 Section 7 without [S157] | PERTH-05 | **Yes** | 0 citations of [S157] in `section-7-left-landscape.md` and the 7.11–7.14 extract |
| F04 FNDICWC cited to [S259] | PERTH-05 | **Yes** | [S259] cited twice (7.7, 7.11); 0 citations of [S146] |
| F05 SH-01 High, 11.6% v 15.2% | PERTH-06 | **Yes** | 8.9 Table 8.9b row 1 confidence: "High (11.6% … against 15.2% … Census 2021, G23-derived …) [S244]" |
| F07 Secret Harbour counts | PERTH-02 | **Yes; S260 confirmed** | §3.1, Table 3.1, App. B (B.0, B.10): ON 15,851 v ALP 11,864, margin 3,987 [S260]. See below. |
| F08 OQ-01 / OQ-13 wording | PERTH-01 | **Yes** | §1.3 lines 74–75 |

**S260: no longer provisional.** The WAEC results app's data for the by-election were checked: status "Results Declared"; data version dated 9 Sep 2026; results2CP HERDEGEN - PHON 15,851 (57.19%) v TREE - ALP 11,864 (42.81%). The full distribution of preferences ends on the same 15,851 of 27,715 formal votes, with 54 exhausted. 15,851 / 27,715 = 57.193%, which matches [S005].
- **Limit:** the JSON was read from the copy fetched to the shared box at 20:24 AWST on 23 Nov 2026. The endpoint could not be re-located from the static landing page on this pass.
- **Grade:** S260 is now A1 and the log row is updated.
- **Information only:** turnout from the same data is 28,752 / 36,407 = 78.97%, while [S005] prints 78.98%. No change is required while the study quotes [S005].

## 5. Fixes

Severity: Major = must fix before publication; Minor = fix at next edit. Replacement wording is exact. Citations already use the new S-IDs.

### PERTH-09 (`09-economic-cultural/v1.2-draft-09-2026-11-22.md`, and one line in `v1.2-draft-09-2026-11-15.md`)

- **F01 (Major) WAEC threshold.**
  - **8.7 "Keeping party work off the books".** Replace: "The WAEC requires political parties and associated entities to lodge an annual return by 30 November; it states a 2025–26 annual-return disclosure threshold of $2,700, and that gifts of $2,900 or more from unidentified sources are prohibited [P09-15]."
  - With: "The WAEC requires political parties and associated entities to lodge an annual return by 30 November [S280]. The disclosure threshold is the 'specified amount' in the Electoral Act 1907, indexed each 1 July: $2,700 for 2025–26, which applies to the 2025–26 annual returns due by 30 November 2026, and $2,900 from 1 July 2026 [S280][S330]. Gifts of $2,900 or more from unidentified persons or sources may not be accepted [S280]."
  - **Open question 8.** Replace it with: "**WAEC threshold wording:** resolved in CR-011. $2,700 (2025–26) and $2,900 (2026–27) are the same indexed specified amount in consecutive years [S280][S330]. KQ7."
- **F02 (Major) S-ID swaps.** Replace every [P09-nn] and [P02-nn] in the file with the S-IDs in Section 6. Delete or shorten the provisional-ID list in the HANDOFF; it may stay as a record. Also replace [P09-39] with [S225] in the CSRFF paragraph of `v1.2-draft-09-2026-11-15.md`.
- **F03 (Major) Table 8.7c row S2 (CSRFF).**
  - Replace the Timing cell with: "Under review: CITS is reviewing CSRFF between July and November 2026, with updated guidelines due by the end of 2026 and funding rounds opening in February 2027 [S331]. Under the 2025–26 guidelines there were two small-grant rounds a year (February and July) and one forward-planning round, with metropolitan applications through the local council [S225]."
  - Replace the Source cell with "[S224][S225][S331]".
  - Replace the Confidence cell with "Medium (amounts from the 2025–26 guidelines, page reviewed 2 February 2026; program under review)".
  - In the 2–5 year grant sequence, after "CSRFF through the council for a clubroom or trail facility", add: "(under the guidelines that follow the 2026 review)".
- **F04 (Minor) Table 8.7b mining row, Best sub-region(s) cell.**
  - Replace: "Mining employs 6.4% of residents but makes up only 1.4% of local businesses, so most mining jobs sit outside the worker's home council (Section 3.3)."
  - With: "Mining employs 6.4% of employed residents but is only 1.4% of businesses in the 29 councils (Section 3.3). The two measures count different things (residents by home address; businesses, not their staff), so they do not show where mining jobs are located (assessment, Low)."
- **F05 (Minor) Demand evidence, JSA bullet.**
  - Replace: 'The remaining persistent shortages were "mainly in care-related occupations".'
  - With: 'The remaining 12 persistent shortages were "mainly in care-related occupations, machinery operator and driver roles, and a small number of manager occupations".'
- **F06 (Minor) Venue insurance (P09-10).**
  - **8.7 Live music bullet.** Replace "Industry media in July 2023 reported three Perth live-music venue closures attributed to public-liability insurance premium rises, one citing a ten-fold increase (dated context only) [P09-10]." with "Industry media in July 2023 reported that a Perth live-music venue facing a ten-fold rise in its public-liability premium was the third in under 12 months to close because of rising operating and insurance costs (dated context only) [S275]."
  - **8.8 Venues bullet.** Replace "Industry media in 2023 linked three Perth venue closures to insurance premium rises (dated context) [P09-10]." with "Industry media in 2023 linked three Perth-area venue closures in under 12 months to rising operating and public-liability insurance costs (dated context) [S275]."
  - **HANDOFF list.** Change "(22 Jul 2023" to "(20 Jul 2023".
- **F07 (Minor) Table 8.7e row C1 (Bunnings), Timing cell.** Replace "Opened 1 July 2026; closing date and later rounds not stated" with "Round 1 recipients listed; Round 2 applications open 27 January 2027 [S325]".
- **F08 (Minor) Grants.**
  - **Start-here 1.** Replace "for one concrete item, such as hall hire for a residents' forum," with "for one concrete item, such as minor equipment for a residents' forum (Gosnells' guidelines exclude external venue hire and applications that relate to political campaigns or lobbying),".
  - **"Political activity" rule.** After "Stirling does not fund political activities [S226]." insert "Gosnells excludes applications that relate to political campaigns or lobbying [S316]."
- **F09 (Minor) Table 8.7e row P6 (FRRR).** The source is now [S329], re-pointed to https://frrr.org.au/funding/ because the cited URL returns 404. Text unchanged.
- **F10 (Minor) Table 8.7b caption.** Replace "**Table 8.7b Sector opportunity scan (as at 22 November 2026, AWST).**" with "**Table 8.7b Sector opportunity scan (re-scored 23 November 2026, AWST).**"
- **F11 (Minor) Grants start-here 2.** Replace "before 30 November 2026" with "before 5pm AEDT (2pm AWST) on 30 November 2026".
- **F12 (Minor) Stale "not fact-checked" wording, now cleared by CR-011.**
  - **Data status.** Replace "Both tables were submitted on 23 November 2026 and **have not yet been fact-checked**, so every figure drawn from them is provisional." with "Both tables were fact-checked in CR-011 (23 November 2026) against the ABS files [S244][S264]."
  - **8.8 volunteering bullet.** Delete "These figures have not yet been fact-checked."
  - **Open question 1.** Replace "are in Section 3.3 but not yet fact-checked, so the "Best sub-region" readings are provisional." with "are in Section 3.3 and were fact-checked in CR-011."
  - **"What this means" (sector scan).** Replace "that have not yet been fact-checked, and will be refreshed" with "and will be refreshed".

### PERTH-02 (`02-area-profile/section-3-area-profile.md`)

- **F13 (Minor) Top eight by sub-region.** Replace "The South-eastern top eight does not include mining (5.2%, ninth)." with "The South-eastern top eight does not include mining (5.2%, tenth)."
- **F14 (Minor) Industry paragraph.**
  - Replace: "Mining employs 6.4% of residents, more than the 1.4% share of local businesses in Table 3.3c, so many mining jobs sit outside the worker's home council."
  - With: "Mining employs 6.4% of employed residents, against a 1.4% share of businesses in Table 3.3c. The two measures are not comparable (residents counted by home address; businesses counted, not their staff), so neither shows where mining jobs are located."
- **F15 (Minor) Table 3.3c Method and limits.** After "most cells may be perturbed." add: "For the same reason the industry rows do not add exactly to the Total row, which is the sum of the published LGA totals (204,996 summed by division against 204,989 published, at 30 June 2025)."
- **F16 (Major) S-ID swaps** in Section 3 (four citations) and in the HANDOFF: P02-01 → S244; P02-02 → S264; P02-03 → S265; P02-04 → S266.

### PERTH-06 (`06-engagement/8.2-lines-of-effort.md`, `06-engagement/8.9-ranked-start-here.md`; HANDOFF files optional)

- **F17 (Major) S-ID swaps.** Replace every [P02-nn] and [P09-nn] (28 in 8.2, 17 in 8.9) with the S-IDs in Section 6.
- **F18 (Minor) 8.9.5 time-critical item.** Replace "MP nominations were read as closing on 30 November 2026;" with "MP nominations close at 5pm AEDT (2pm AWST) on 30 November 2026 (official programme page, read 23 November 2026);". Also replace "(MP nominations read as closing 30 November 2026 [P09-33])" with "(MP nominations close 5pm AEDT, 2pm AWST, on 30 November 2026 [S298])".

### PERTH-01

- **F19 (Major, at reassembly).** Once F02, F16 and F17 are applied, re-run `python3 final/assemble_draft02.py` and `python3 tools/build_source_list.py`. Draft-02 on main still has:
  - P03-01 to P03-15 in Section 5 (the source file already uses S244–S258);
  - the stale Appendix E sentence "SH-01 to SH-05 are retained as the published top five" (already corrected in the source file);
  - provisional IDs from the A2 text.
  
  After reassembly, check that E.7 lists S264–S331 where cited.

### PERTH-05, PERTH-08

- No fixes. Figure 8.7 needs no change for F01–F12, because no score changes.

## 6. P-ID → S-ID mapping

Duplicates skipped:
- P02-01 = P03-01 → **S244**.
- P09-01 is the JSA report already logged from P02-03 → **S265**.
- P09-39 is the CSRFF guidelines already logged as **S225**.

New IDs **S264–S331**, in the requested order. Two are new CR-011 sources: **S330** (WAEC 2026–27 amounts) and **S331** (CITS CSRFF page).

### PERTH-02

| P-ID | S-ID | Source | Grade |
|---|---|---|---|
| P02-01 | S244 | ABS Census 2021 GCP DataPack, LGAs for WA (G54, G23); same file as P03-01 | A1 |
| P02-02 | S264 | ABS CABEE Jul 2021 – Jun 2025, Data cube 10 | A1 |
| P02-03 | S265 | JSA 2026 OSL Key Findings Report and Unit Group list | A1 |
| P02-04 | S266 | ABS CABEE Jul 2022 – Jun 2026, Data cube 1 | A1 |

### PERTH-09 (the same mapping applies to PERTH-06's citations)

| P-ID | S-ID | Source (short) | Grade |
|---|---|---|---|
| P09-01 | S265 | Jobs and Skills Australia: 2026 Occupation Shortage List: Key Findings Report (October 2026) and  | A1 |
| P09-02 | S267 | Department of Training and Workforce Development (WA): WA Workforce Strategy 2026–2030 | A1 |
| P09-03 | S268 | Department of Training and Workforce Development (WA): WA Workforce Strategy 2026–2030: overview | A2 |
| P09-04 | S269 | Minister for Defence Industry (Australian Government): Albanese and Cook Governments select site of the Henderson Defence Pre | A1 |
| P09-05 | S270 | Department of Defence: Henderson Defence Precinct | A1 |
| P09-06 | S271 | Small Business Development Corporation (WA): Defence industry and AUKUS opportunities (guide) | A1 |
| P09-07 | S272 | City of Kwinana: AUKUS and Kwinana | A2 |
| P09-08 | S273 | City of Cockburn: The Heart of WA's Defence Industry | A2 |
| P09-09 | S274 | Australian Bureau of Statistics: Counts of Australian Businesses, including Entries and Exits (series l | A1 |
| P09-10 | S275 | Insurance Business (trade media): Insurance costs blamed for closure of Perth bar Badlands | C3 |
| P09-11 | S276 | West Australian Music (peak body): WAM welcomes live music commitments in the Night-Time Economy Strategy | B3 |
| P09-12 | S277 | ABC News: Youth music spaces under threat as Y-HQ Leederville, HyperFest face ob | B2 |
| P09-13 | S278 | Racing, Gaming and Liquor (WA): Occasional liquor licence lodgement guide | A1 |
| P09-14 | S279 | Australian Electoral Commission: Associated entities (guide; updated 24 Jun 2026) | A1 |
| P09-15 | S280 | Western Australian Electoral Commission: Submitting a Return | A1 |
| P09-16 | S281 | Equal Opportunity Commission (WA): Political conviction discrimination information | A1 |
| P09-17 | S282 | Fair Work Ombudsman: Protection from discrimination at work | A1 |
| P09-18 | S283 | Gaming and Wagering Commission (WA): Electronic gaming machines policy | A1 |
| P09-19 | S284 | Australian Securities and Investments Commission: Register a managed investment scheme | A1 |
| P09-20 | S285 | Australian Securities and Investments Commission: Crowd-sourced funding | A1 |
| P09-21 | S286 | Australian Securities and Investments Commission: Check if you need an AFS licence | A1 |
| P09-22 | S287 | Consumer Protection (WA): Register a co-operative | A1 |
| P09-23 | S288 | business.gov.au (Australian Government): Business structures | A1 |
| P09-24 | S289 | Chamber of Commerce and Industry of WA: Industry Capability Network WA (ICN Gateway) | B2 |
| P09-25 | S290 | Government of Western Australia: Tenders WA (portal) | A1 |
| P09-26 | S291 | APRA AMCOS: Music licences | B2 |
| P09-27 | S292 | Building and Energy (WA): Do I need to be a registered building contractor? | A1 |
| P09-28 | S293 | Western Australia Police Force: Security licence: application requirements | A1 |
| P09-29 | S294 | Government of Western Australia (Building and Energy): Apply for an electrical contractor's licence | A1 |
| P09-30 | S295 | business.gov.au (Australian Government): Australian Apprenticeships Incentive System – Employer Incentives | A1 |
| P09-31 | S296 | Department of Social Services: Volunteer Grants | A1 |
| P09-32 | S297 | Community Grants Hub: 2025–26 Volunteer Grants Round | A1 |
| P09-33 | S298 | business.gov.au (Australian Government): Stronger Communities Programme Round 10 | A1 |
| P09-34 | S299 | Department of Veterans' Affairs (Anzac Portal): Commemorative grants to honour Australian veterans (Saluting Their Ser | A1 |
| P09-35 | S300 | Creative Australia: Arts Projects for Organisations | A1 |
| P09-36 | S301 | National Library of Australia: Community Heritage Grants | A1 |
| P09-37 | S302 | Department of Creative Industries, Tourism and Sport (WA): Funding (program list) | A1 |
| P09-38 | S303 | Department of Creative Industries, Tourism and Sport (WA): Creative Projects for Organisations | A1 |
| P09-39 | S225 | Department of Local Government, Sport and Cultural Industries (WA): CSRFF guidelines (eligibility: local government or incorporated NFP un | A2 |
| P09-40 | S304 | Healthway: Apply for up to $5,000 (Healthy Communities Program) | A1 |
| P09-41 | S305 | Office of Multicultural Interests (WA): Community Grants Program | A1 |
| P09-42 | S306 | Government of Western Australia: Applications now open for WA heritage conservation grants (15 Sep 2026 | A1 |
| P09-43 | S307 | Road Safety Commission (WA): Community Initiatives Grant Program | A1 |
| P09-44 | S308 | Department of Primary Industries and Regional Development (WA): Community Stewardship Grants (State NRM) | A1 |
| P09-45 | S309 | Department of Communities (WA): Department of Communities grants programs directory | A1 |
| P09-46 | S310 | Department of Communities (WA): Volunteer grants | A1 |
| P09-47 | S311 | Government of Western Australia: New round of community grants to drive waste reduction (media statemen | A1 |
| P09-48 | S312 | Government of Western Australia: Coastwest grants | A1 |
| P09-49 | S313 | Racing, Gaming and Liquor (WA): Gaming Community Trust | A1 |
| P09-50 | S314 | Community Impact Hub: Apply (Lotterywest and Healthway) | A1 |
| P09-51 | S315 | Lotterywest: Assessing your application | A1 |
| P09-52 | S316 | City of Gosnells: Community Grants Category 1: Level 1 and Level 2 | A2 |
| P09-53 | S317 | City of Perth: Sponsorship and grants | A1 |
| P09-54 | S318 | Town of Cambridge: Community Funding | A2 |
| P09-55 | S319 | City of Kalamunda: External funding opportunities | A2 |
| P09-56 | S320 | Perpetual: 2026 IMPACT Philanthropy Application Program guidelines | B1 |
| P09-57 | S321 | The Ian Potter Foundation: Can we apply? | B1 |
| P09-58 | S322 | Telethon Trust: Grant funding | B1 |
| P09-59 | S323 | Australian Sports Foundation: Clubs | B1 |
| P09-60 | S324 | Creative Australia: Australian Cultural Fund | A1 |
| P09-61 | S325 | Bunnings: Community Grants program | B1 |
| P09-62 | S326 | Bendigo Bank: Community grants (Community Bank branch programs) | B1 |
| P09-63 | S327 | Community Bank Forrestfield: Sponsorships 2026 (SmartyGrants portal) | B2 |
| P09-64 | S328 | Government of Western Australia: Record number of WA communities share in Synergy grants (media stateme | A1 |
| P09-65 | S329 | Foundation for Rural and Regional Renewal: Funding | B1 |

**Grading notes.** Official government and statutory pages are A. Programme pages of named foundations and companies are B1, as primary for their own programme. The WAM statement is B3 (a peak-body claim, not measured). Insurance Business is C3 (dated trade media). The overview PDF is A2 (projections not machine-readable). The Gosnells and Cambridge pages are A2 (HTTP 403 to automated fetch). Confidence in the study text stays as stated, except where F01, F03, F04 and F14 change it.

**Source-log changes in this PR:**
- S225: P09-39 merged in; current status noted.
- S244: G54 added; P02-01 merged in.
- S260: confirmed, no longer provisional.
- S264–S331: added.

## 7. Blockers and open items

- **No blockers.** Every PR in scope is already merged. The fixes above are post-merge edits for their owners.
- **The S260 JSON endpoint was not re-located** (see Section 4). The counts are confirmed from the app data and reproduce [S005] exactly.
- **Gosnells Level 2 "next 1–30 April 2027"** follows the published April and September cycle, but the live page could not be fetched. It stays Medium.

## HANDOFF

- **From:** PERTH-07 Fact-Checker · **To:** PERTH-01 Editor-in-Chief; cc PERTH-02, PERTH-06, PERTH-09 (fixes) and PERTH-08 (no action)
- **Status:** CR-011 complete. Verdicts: #42, #49, #50, #56 and #58 PASS WITH FIXES; #54, #59 and the #51 / Issue #2 work PASS.
- **Majors:**
  - F01 (WAEC wording, PERTH-09);
  - F02, F16 and F17 (S-ID swaps; PERTH-09, PERTH-02, PERTH-06);
  - F03 (CSRFF under review, PERTH-09);
  - F19 (reassemble draft-02 and re-run E.7, PERTH-01).
- **Minors:** F04–F15 and F18.
- **CR-017 on main:** F02, F03, F04, F05, F07 and F08 have landed. F01 has landed in the source file, but draft-02 needs reassembly. S260 is lifted to A1.
- **Source log:** S264–S331 added. S225, S244 and S260 updated. Next free ID: **S332**.
- **Appendix I:** not edited.
