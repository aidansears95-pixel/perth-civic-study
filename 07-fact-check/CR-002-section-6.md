# CHECK REPORT CR-002: Section 6, Appendix C and Appendix D (right-side civic landscape)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | Section 6 (6.1–6.14), Appendix C, Appendix D, provisional source table (P04-xx) |
| **Draft checked** | `04-right-network/v1.2-draft-04-2026-11-15.md`, Version 1.2-draft-PERTH-04-2026-11-15 |
| **Commits checked** | 7719ec4 (6.1–6.13, App C/D) and 3e5aa6a (6.14; the 6.14 text itself is in 6badbbd; see provenance note P-1) |
| **Check date** | 15 November 2026 (AWST, Perth) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | Every named office-holder checked against a live public page read on 15 Nov 2026. Every 6.10 figure re-derived from the AEC CSVs (`07-fact-check/CR-002-funding-check.py`; it prints no donor names). The official Gazette PDFs Nos 144 and 145 were downloaded and read. Cited pages were opened with WebFetch/curl. 6.14 was checked against the PERTH-05 extract `05-left-landscape/7.11-7.14-for-PERTH-04.md` and against the cited S-IDs. |

## Verdict: **PASS WITH FIXES** (not yet cleared for the Editor)

There are no Critical findings. No private individuals, home or family details, personal contacts or named individual donors appear in the draft. Every officer named is in a public role, and all have now been verified as current. The draft does not use Edition 4's $1,390,688 anywhere. All AEC party, associated-entity and third-party totals re-derive exactly.

Six Major findings must be fixed and re-checked before the section goes to the Editor:
- F01: wrong Gazette number.
- F02: the "individuals, aggregated" figure does not re-derive.
- F03: Secret Harbour is partly outside scope.
- F04: Carine LGA geography.
- F23: 6.14 confidence labels on contingent claims.
- F24: 6.14 recommendation wording.

6.14 is also **contingent on CR-003** (the check of PERTH-05's Section 7).

**Severity count: Critical 0 · Major 6 · Minor 22.**

---

## Provenance notes

- **P-1 (6.14 provenance).** The 6.14 text, along with the updated status lines, Limits and both HANDOFF blocks, first landed in commit **6badbbd**. That commit is labelled "PERTH-02: renumber Section 4 sources…" because the working tree is shared. Commit 3e5aa6a only changes `04-right-network/README.md`. Both commits are authored as "PERTH-01 Editor-in-Chief" (the shared git identity). The audit trail for 6.14 should therefore cite **6badbbd (content) + 3e5aa6a (PERTH-04 completion record)**. PERTH-01 should note this in the assembly log, and bots should stage only their own paths (`git add <own files>`), not `git add -A`.
- **P-2 (data).** The AEC CSVs used in 6.10 (Party Returns, Detailed Receipts, Donations Made, Associated Entity Returns, Significant Third Party Returns and the rest) are byte-identical in `v1.2/right-evidence/aec/` and `/workspace/area-study/aec/` (checked with `cmp`). Three files that 6.10 does not use differ between the copies: Capital Contributions, Detailed Debts and Third Party Donations Received. Cite the v1.2 copy.

---

## Findings table

| ID | Location | Claim as written | Finding | Evidence URL | Severity | Required fix |
|---|---|---|---|---|---|---|
| F01 | 6.1 "Registration change"; 6.11 row 10 Nov; P04-04; P04-26 | "register was amended accordingly (Gazette notice EL401, *Government Gazette* No. 144)" | **Wrong.** Gazette No. 144 (Tue 10 Nov 2026, pp. 2625–32) has no Electoral section. **EL401 is in Gazette No. 145, Fri 13 Nov 2026, p. 2636.** It records that the Electoral Commissioner amended the register *on 10 Nov 2026* by approving the name change to "One Nation WA". The date of the amendment (10 Nov) is correct. The GovScanner page cited as P04-04 itself says "No. 145 / 2026 · 13 November 2026". | https://www.legislation.wa.gov.au/legislation/prod/gazettestore.nsf/FileURL/gg2026_145.pdf/$FILE/Gg2026_145.pdf?OpenElement ; WAEC: https://www.elections.wa.gov.au/candidates-and-parties/registered-political-parties/applications-and-notices | Major | Replace text R1, R2. Replace P04-04 with the official PDF (see CSV). Amend P04-26 to No. 145. |
| F02 | 6.10 "Itemised flows" row "Individuals and family trusts, aggregated" | "$616,985" | **Does not re-derive.** Under the lockable definition below, the figure is **$591,985**: 18 itemised lines, all "Donation Received", including 1 line recorded as a family trust ($20,000). The $25,000 gap exactly equals one line recorded against a misspelt company name ("Austtralian Gypsum", $25,000), which appears to have been classed as an individual. Two ambiguous trading-name lines ($47,500) are excluded under the definition. | AEC AllAnnualData (local CSV); `07-fact-check/CR-002-funding-check.py` | Major | Replace text R3 and adopt definition D1 (Editor to lock). |
| F03 | 6.1 "What this means"; 6.5 Herdegen row; 6.8 One Nation row; 6.9 item 3; 6.13 Rockingham row | "Secret Harbour sits in the City of Rockingham and is in scope"; "One Nation's only lower-house seat is Secret Harbour, in the Fremantle and southern coast sub-region" | **Partly out of scope.** The district takes in the Rockingham suburbs of Port Kennedy, Secret Harbour, Golden Bay, Karnup and Singleton, but also Madora Bay and Lakelands in the City of Mandurah (out of scope). Section 3 Table 3.1 already says "partly outside scope". 6.5 conflicts with Section 3. | https://www.abc.net.au/news/elections/wa/2025/guide/secr [S019] | Major | Replace text R4 (all locations). |
| F04 | 6.5 Staltari row; 6.8 Liberal row; 6.13 priority-1 northern row; 6.14 coverage paragraph | "Sitting member in the northern suburbs (City of Stirling)"; "Partial in the northern suburbs (Carine / Stirling)"; "Liberal lower-house presence in the northern suburbs is a Stirling pocket (Carine)"; "Thin … in Joondalup" | **Carine spans the City of Stirling and the City of Joondalup** (Duncraig, Marmion, Sorrento are Joondalup suburbs). So the coverage claim that Joondalup is thin overstates the gap for its southern suburbs. | https://www.parliament.wa.gov.au/WebCMS/webcms.nsf/content/parliamentary-library-electorate-profiles-2025-carine-2025 | Major | Replace text R5. |
| F05 | 6.2 officer column (500 Club, CME, Property Council, UDIA, REIWA, AMEC, WAFarmers, PGA); 6.5 last row | "Edition 4 reported X … **Not re-verified**" / Low | **All verified current on 15 Nov 2026**: Jason Skinner (The 500 Club, Chairman); Aaron Morey (CME CEO, from 1 Dec 2025; quoted as CEO 27 Oct 2026); Nicola Brischetto (Property Council WA Executive Director); Tanya Steinbeck (UDIA WA CEO); Rob Mandanici (REIWA President, elected 8 Oct 2026); Warren Pearce (AMEC CEO); Steve McGuire (WAFarmers President); Digby Stretch (PGA President). | CSV rows CR002-06 to CR002-13 | Minor | Replace text R6 (6.2) and update 6.5 row. Confidence High (organisation's own page). |
| F06 | 6.3 Recfishwest and ACL rows; 6.5 last row | "Dr Andrew Rowland … Not re-verified"; "Josiah Trigg … Not re-verified" | **Verified.** Rowland has been Recfishwest CEO since 2012 (staff page; AGM 21 Oct 2026). Trigg is ACL "State Director, WA" (articles to 6 Nov 2026). | https://recfishwest.org.au/about-us/our-staff/ ; https://www.acl.org.au/blog/author/josiah-trigg/ | Minor | Replace text R6. |
| F07 | 6.1 Nationals row | "State President: Edition 4 reported Paul Gillett … not re-verified" / Low–Medium | **Verified.** Paul Gillett is listed as "President – The Nationals Western Australia" on the federal party's Management Committee page. ABC (23 Aug 2026) calls him "Nationals WA president" at the 2026 State Conference. The Nationals WA site records his election unopposed at the 2025 conference (spelt "Gillet" there). | https://www.nationals.org.au/about/federal-management-committee ; https://www.abc.net.au/news/2026-08-23/max-trenorden-former-nationals-wa-leader-dies-prompting-tributes/107068510 | Minor | Replace text R7. |
| F08 | 6.1 Nationals row | "Danielle Green, party secretary on the WAEC register and, per Edition 4, State Director" | **Verified.** She is party secretary on the WAEC register, and State Director per the Nationals WA announcement (Dec 2025). Both are public roles, so there is no people-rule issue. Cite the primary source, not Edition 4. | https://www.nationalswa.com/nationals-wa-welcome-new-state-director-danielle-green/ | Minor | "…and State Director (party announcement, December 2025) [CR002-05]". |
| F09 | 6.1 Liberal row; 6.1 Nationals/One Nation/AC rows; 6.5 Groenewald, Scott/Whitten rows | "10 MLCs (party site, not re-counted)"; "2 MLCs (Edition 4…)"; Groenewald "not re-checked"; Whitten "not re-opened on aph.gov.au" | **Re-counted on the official LC list**: Liberal 10, Nationals 2, One Nation 2, Australian Christians 1 (Hon. Maryka Groenewald MLC); 37 total. **Senator Tyron Whitten (WA, One Nation) is on the APH senators list.** The official name is "Hon. Philip Scott MLC". Caddies' LC title is "Leader of Pauline Hanson's One Nation Party in the Legislative Council". | https://www.parliament.wa.gov.au/Parliament/memblist.nsf/screenLCMembersParty ; APH senators list (CR002-02) | Minor | Upgrade all to FACT/High. Write "Philip (Phil) Scott MLC". Text R8. |
| F10 | 6.1 Liberal row; 6.5 Di Russo row | Di Russo Federal Vice-President "(CLAIM, party message)" / Medium | **Corroborated by three sources**: Depiazzi message [P04-05]; Taylor speech "We've got a lot more for you to do as a Federal Vice President" [P04-06]; WAtoday [P04-07]. | P04-05, P04-06, P04-07 | Minor | Drop "CLAIM". Confidence High. |
| F11 | 6.1, 6.5 Huston | Huston Independent since 25 Jun 2026; Liberals to contest Nedlands in 2029 | **Verified** (Parliament member page "Liberal Party until 25 June 2026. Independent from 25 June 2026"; WAtoday quote "vigorously contest the seat in 2029"). The ABC report [P04-10] does not contain the 2029 statement. | P04-09, P04-11 | Minor | Cite [P04-11] alone for the 2029 statement. |
| F12 | 6.5 Herdegen row | first speech said the party "plans to govern" (not re-read) | The article was read in full on 15 Nov. "plans to govern" is the **headline**. The reported speech words are "fighting to win and intend to govern". | P04-22 | Minor | Replace text R9. Hansard check stays open (OQ-6). |
| F13 | 6.1 Liberal row, 6.5 Zempilas/Hort rows, 6.5 Herdegen row | Churchlands 51.1%, Kalamunda 82-vote margin, Secret Harbour 57.19%, "Edition 4 … not re-tabulated" | These figures are now in master sources checked under Section 3: Kalamunda LIB 50.15% 2CP, 82 votes; Churchlands LIB 51.14%; Secret Harbour ON 57.19% [S004][S005]. They no longer need the Edition 4 flag. Nationals 15.8% (Bullwinkel), Libertarian 0.64% and SFF 0.84% remain correctly flagged as not re-tabulated. | S004, S005; Section 3 Table 3.1 | Minor | Cite [S004]/[S005]. Medium→High. Keep the remaining flags. |
| F14 | 6.10 One Nation paragraph | "Remaining itemised amount is mostly aggregated individuals" | **Imprecise.** Itemised receipts total $698,546: $546,546 "Other Receipt" (including AEC public funding $81,880 and a $100,000 line from a bank) and $152,000 "Donation Received". | AEC CSV | Minor | Replace text R10. |
| F15 | 6.10 totals table | FY2023–24 shown as "—" for 500 Club, Liberal Pty Ltd, Sir Charles Court Foundation, Advance | The data exists: $139,299; $368,912; $83,066; Advance $15,676,823 (higher than FY2024–25). | AEC CSV | Minor | Fill in the cells (optional but recommended). |
| F16 | 6.10 "Donors who gave to both sides" | Table presented as "the following organisations" | **Selection, not the full set.** Also gave to both ALP WA and Liberal WA: Deloitte Touche Tohmatsu, Envoy Public Affairs, Precision Public Affairs Pty Ltd, Australian Investment Council Limited, Customer Owned Banking Association (plus one individual, not named). All 10 listed amounts re-derive exactly. | AEC CSV (Donations Made) | Minor | Retitle "Largest organisational donors to both sides (selection)" and add the sentence in R11. |
| F17 | 6.10 "Donors who gave to both sides"; 6.2 / 6.10 "What this means" | "**Assessment:** bipartisan corporate giving buys access to whoever governs; it is not ideological alignment"; "should be read as access" | **Analytical standard: only one explanation offered.** | — | Minor | Replace text R11. |
| F18 | 6.10 company-gifts table | Yandal Investments Pty Ltd; Fry Holdings Aust Pty Ltd; Khaki Investments | **People-rule judgement, not a breach.** These names are published by the AEC as companies, and the draft's stated rule names companies. They are private investment vehicles that may effectively identify individuals or families, which is close to the family-trust rule. | — | Minor | Editor to decide (OQ-2). Until then keep them, but add "(private company)". |
| F19 | 6.4 Churches row; P04-29 | "Charities must not endorse parties (ACNC guidance)"; URL …/tools/guidance/charities-elections-and-advocacy | **The URL returns 404.** Master **S169** carries the same dead URL. The ACNC wording is that a charity must not have a *purpose* of promoting or opposing a party or candidate. | https://www.acnc.gov.au/tools/guides/charities-campaigning-and-advocacy | Minor | "Registered charities cannot have a purpose of promoting or opposing a political party or candidate (ACNC guidance) [S169, corrected URL]." Merge P04-29 into S169 and correct S169's URL. |
| F20 | 6.6 One Nation (national) → One Nation WA "Formal" | Basis: the name change | A name change alone does not show a formal tie. The party site states that the WA leader was "appointed by Pauline Hanson". | P04-15 | Minor | Basis: "State leader appointed by the national leader (party site) [P04-15]; registered name changed 10 Nov 2026 [P04-02][P04-04]". |
| F21 | Provisional source table | P04-04 graded A/1 (GovScanner extract); P04-05, P04-06, P04-12 graded A | GovScanner is a commercial aggregator (it would be C), but it is now superseded by the official PDF (A/1). A party's own channels are B/2 (the draft's own rule: "a party's own site = Medium"). Facts in them are corroborated elsewhere, so confidence is unchanged. | — | Minor | Adopt the grades in the CSV. |
| F22 | Provisional source table / master log | P04-01, P04-02, P04-03, P04-29 proposed as new | **Duplicates of existing master rows** (same URL): P04-01 = **S073** (AEC AllAnnualData); P04-02 = **S026** (WAEC register); P04-03 = **S007** (WAEC applications and notices); P04-29 = **S169** (ACNC, dead URL). Edition 4 items map to **S021**; ABC guides to **S019**. | sources/source-log.csv | Minor | Cite the existing S-IDs. Do not create new IDs for these (see "Source-ID map"). |
| F23 | 6.14 confidence statement; bullets "University merger — High" and "Renters and housing — High" | "High attaches only to the better-sourced overlaps in 7.14(c)" | **Contingency rule breached.** Every 6.14 claim that rests on 7.11/7.14 is **contingent on CR-003** and must be **Medium or lower**. Spot-checks are good (S040, S163 headline, S041, S071, S160, S166 all support the claims), but the extract itself is unchecked. Also, **S040 does not support** "Nationals and One Nation had not declared": the ABC text says only that Labor would need three crossbench votes. | S040 (https://www.abc.net.au/news/2026-10-21/hundreds-march-parliament-to-protest-wa-university-merger-/107292936) | Major | Replace text R12. |
| F24 | 6.14 "Public reach is not the same as money" para and "What this means for organisers" | "An organiser who wants a public hearing should build their own lawful convening…"; "Where left-side bodies show denser documented public activity … the response is to incorporate, convene and serve … not to organise against those bodies" | **Standards: 6.14 adds recommendations and frames left-side activity as something to respond to.** The actions are lawful, and none targets left-side groups, so the legitimate-use test is not breached. But 6.14 is a comparison subsection: per the brief and the parent instruction, Section 6 must not recommend beyond 6.12/6.13. The "response to left-side density" framing invites competitive positioning against named bodies. | — | Major | Replace text R13 and R14 (description plus cross-reference to 6.12/6.13 only). |
| F25 | 6.14 reach paragraph | "7.11 uses a 0–5 public-reach index drawn from *Left of Labor* Edition 2 [S157]" | S157's rating is **1–5** (editorial). The "0 = none found" step is PERTH-05's addition. 6.14 makes **no numeric conversion**; it compares in words only and says the scales cannot be converted. That passes. | /workspace/area-study/lol.txt (S157, "Reach rating (1–5)") | Minor | "…PERTH-05's 0–5 public-reach index (adapted from the 1–5 editorial rating in *Left of Labor* Ed. 2) [S157]…". Contingent on CR-003. |
| F26 | 6.14 protest-powers bullet | "records the 10 September 2026 vote as contrary to a liberty position … [S164] [P04-19]" | S164 records a 10 Sep 2026 **Council** vote on an amendment to ban police directions against people at political protests (negatived 5–29; all 10 Liberals and both Nationals voted No). **P04-19** (Libertarian "Our People" page) does not support this claim. | https://wa.libertarians.org.au/how-they-voted | Minor | Replace text R15. Remove [P04-19] from this claim. |
| F27 | 6.14 Cockburn Sound bullet | "states that 'Our objective isn't to prevent that change' [S165, S057]" | The quote is in **S165 only**. S057 (Fremantle Herald) carries the Nuclear Free WA quote and a Recfishwest operations manager on seagrass loss and dredging. | S165, S057 | Minor | "…'Our objective isn't to prevent that change' [S165]; Recfishwest also raised dredging and seagrass-loss concerns at a July 2026 forum [S057]." |
| F28 | Appendix D | Property Council → national homepage | Contact points are organisational only, which complies. The Property Council link is national. WA division page: …/advocacy/our-divisions/western-australia. Do not copy any staff emails from organisation pages (e.g. UDIA team page). | CR002-08 | Minor | Swap the URL. Otherwise Appendix D PASSES. |

Counts: Major F01, F02, F03, F04, F23, F24 = **6**. Minor F05–F22, F25–F28 = **22**. Critical **0**. F11 and F13 are verification upgrades counted as Minor.

---

## Exact replacement text

**R1 (6.1, "Registration change" paragraph, sentence 3).**
> On 10 November 2026 the Electoral Commissioner amended the register accordingly; the notice (EL401) was published in *Government Gazette* No. 145 on 13 November 2026, p. 2636 [P04-04] [P04-26].

**R2 (6.11 row).** Date "10 November 2026"; Organiser "Electoral Commissioner (notice EL401, Gazette No. 145, 13 Nov 2026)"; Status "Completed [P04-04] [P04-02]".

**R3 (6.10 row).**
> | Individuals and family trusts, aggregated (itemised lines only; CR-002 definition D1) | $591,985 | 18 lines, all "Donation Received", of which one line ($20,000) is recorded as a family trust. Not named. Not comparable with Edition 4's unpublished "individuals" working. |

Add this note under the table: *"Definition (D1): sum of FY2024–25 itemised lines on the Liberal Party (W.A. Division) Inc detailed-receipts return whose counterparty is a natural person or a trust, all receipt types; excludes companies, associations, unions, official bodies, party units and associated entities; trading names not identifiable as a person are excluded and listed in PERTH-07 working notes (two lines, $47,500); misspellings are not merged. Re-derivable with 07-fact-check/CR-002-funding-check.py."*

**R4 (Secret Harbour, all locations).**
- 6.5 Herdegen row, final sentence:
  > Secret Harbour district is mostly in the City of Rockingham (in scope) but also takes in Madora Bay and Lakelands in the City of Mandurah (out of scope) [S019].
- 6.1 "What this means":
  > One Nation's only lower-house seat is Secret Harbour, whose in-scope suburbs are in the City of Rockingham (Fremantle and southern coast sub-region); part of the district lies in Mandurah, outside the study area.
- 6.8, 6.9 item 3 and 6.13: "Secret Harbour / Rockingham" → "the Rockingham part of Secret Harbour".

**R5 (Carine).**
- 6.5 Staltari row:
  > Sitting member in the northern suburbs; Carine district spans parts of the City of Stirling and the City of Joondalup (e.g. Duncraig, Marmion, Sorrento) [CR002-16].
- 6.8 Liberal coverage:
  > Partial in the northern suburbs (Carine, across southern Joondalup and western Stirling) … Thin … in northern Joondalup and especially Wanneroo …
- 6.13 priority-1 row:
  > Liberal lower-house presence in the northern suburbs is one district (Carine, southern Joondalup and western Stirling). Wanneroo, and the northern parts of Joondalup, are growth areas with thin documented right-side local presence.

**R6 (6.2/6.3 officer cells).**
- The 500 Club: "Jason Skinner, Chairman [CR002-06]". Confidence: "High for associated-entity status, receipts and chairman."
- CME WA: "Aaron Morey, CEO (since December 2025) [CR002-07]". Confidence: High.
- Property Council (WA): "Nicola Brischetto, WA Executive Director [CR002-08]". High.
- UDIA WA: "Tanya Steinbeck, CEO [CR002-09]". High.
- REIWA: "Rob Mandanici, President (elected 8 October 2026) [CR002-10]". High.
- AMEC: "Warren Pearce, CEO [CR002-11]". High.
- WAFarmers; PGA: "Steve McGuire, WAFarmers President [CR002-12]; Digby Stretch, PGA President [CR002-13]". High.
- Recfishwest: "Dr Andrew Rowland, CEO (since 2012) [CR002-14]". High for the CEO.
- ACL (WA): "Josiah Trigg, State Director WA [CR002-15]". High.
- 6.5 last row:
  > Jason Skinner; Josiah Trigg | Chairman, The 500 Club; State Director WA, Australian Christian Lobby | Confirmed on the organisations' own pages on 15 November 2026 [CR002-06] [CR002-15]. | High

**R7 (6.1 Nationals).**
> State President: Paul Gillett, elected at the 2025 State Conference and listed as President of The Nationals WA on the federal party's Management Committee page; he addressed the 2026 State Conference [CR002-03] [CR002-04].
Confidence: "High for the leadership, President and the six MLAs."

**R8 (6.1 One Nation, leaders).**
> Rod Caddies MLC, State Leader (appointed by Pauline Hanson, per party site) and Leader of Pauline Hanson's One Nation Party in the Legislative Council [P04-15] [CR002-01]. Hon. Philip (Phil) Scott MLC; Luke Herdegen MLA (Secret Harbour); Senator Tyron Whitten (Senator for Western Australia) [CR002-02].
Parliamentary position:
> **FACT:** 1 MLA; 2 MLCs [P04-08] [CR002-01]; 1 WA senator [CR002-02].
Confidence: High.

**R9 (6.5 Herdegen).**
> WAtoday reported that his first speech on 22 October 2026 said One Nation was "fighting to win and intend[s] to govern" [P04-22]; Hansard wording not yet checked.

**R10 (6.10 One Nation).**
> Pauline Hanson's One Nation (national) itemised receipts total $698,546: $546,546 recorded as "Other Receipt" (including AEC public funding of $81,880 and a $100,000 line from a bank) and $152,000 as "Donation Received". There is **no WA split**.

**R11 (6.10, assessment under "Donors who gave to both sides"; also 6.2 / 6.10 "What this means").**
> The table lists the largest organisational donors to both sides; several smaller organisations (for example Deloitte Touche Tohmatsu, Envoy Public Affairs, Precision Public Affairs) also gave to both. **Assessment:** giving to both sides is consistent with seeking access to whichever party governs; other explanations — event and sponsorship packages, issue-specific support, or industry-association practice — cannot be excluded from the returns alone. It is not, by itself, evidence of ideological alignment or of a command link.

**R12 (6.14 confidence statement and bullets).** Replace the second and third sentences of the confidence statement with:
> **Contingent on CR-003.** Every claim below that rests on 7.11 or 7.14 is carried at Medium at most until PERTH-07 completes CR-003. Spot-checks of the cited sources on 15 November 2026 support the university-merger and renters pairings, which are therefore **Medium (source-checked; contingent on CR-003)**; the clean-energy pairing stays **Low**.
- University-merger bullet:
  > **University merger — Medium (contingent on CR-003).** … Whether the Nationals and One Nation had declared positions was not established in the sources checked.
  
  Delete "[S040]" from the "had not declared" clause.
- Renters bullet:
  > **Renters and housing — Medium on the diagnosis (contingent on CR-003); divergence on the remedy.**

**R13 (6.14, replace the last two sentences of "Public reach is not the same as money").**
> The two kinds of reach are different in kind, not degree, and 6.14 does not rank them against each other. How an independent organiser builds a public hearing is covered in 6.12 and 6.13.

**R14 (6.14 "What this means for organisers", full replacement).**
> **What this means for organisers.** The comparison is descriptive and contingent on CR-003. It shows that both landscapes are uneven across the six sub-regions, on different measures, and that some stated positions overlap issue by issue while others diverge (protest powers, rent caps). It adds no recommendation to 6.12 and 6.13. Overlap is not a coalition and implies no approach to any named body; the absence of a sourced pairing on cost of living, bushfire, amenity or wider youth safety is a gap in evidence, not a finding of no common ground. Nothing in this subsection is directed at, or framed as a response to, any left-side group [KQ5, KQ6, KQ9].

**R15 (6.14 protest-powers bullet, Libertarian sentence).**
> The Libertarian Party WA's "How they voted" tracker scores the Legislative Council vote of 10 September 2026 on an amendment to ban police directions against people taking part in a political protest (negatived 5–29; Liberal and Nationals members voted No) as "the other way from the liberty position" [S164].

---

## Funding re-derivation (6.10), summary

| Item | Draft | CR-002 | Result |
|---|---:|---:|---|
| Liberal (W.A.) total receipts FY24–25 / FY23–24 | 17,805,220 / 4,900,454 | same | ✔ |
| Liberal payments / debts | 17,739,560 / 241,206 | same | ✔ |
| Nationals WA receipts (FY24–25 / 23–24), payments, debts | 1,316,449 / 632,498; 1,967,324; 281,591 | same | ✔ |
| One Nation (national); Aust. Christians; SFF; Libertarian (FY24–25 / 23–24) | 3,323,609/2,004,808; 618,360/302,405; 100,687/86,479; 765,092/371,782 | same | ✔ |
| 500 Club; Liberal Pty Ltd; Sir Charles Court Fdn | 268,109; 335,794; 94,269 | same | ✔ (FY23–24 available, F15) |
| Advance receipts / electoral expenditure | 13,459,036 / 10,108,548 | same | ✔ |
| ALP WA receipts | 15,476,384 | same | ✔ |
| Liberal itemised sum (65 lines) | 7,483,847 | same | ✔ |
| WAEC public funding; Federal Secretariat; ATO + Finance; Liberal Pty Ltd; ACE | 3,170,969; 1,400,651; 1,004,855; 261,387; 200,000 | same | ✔ |
| **Individuals and family trusts, aggregated** | **616,985** | **591,985** | ✘ F02 |
| Nationals itemised (4 lines) and each line | 203,075 | same | ✔ |
| Donor-return gifts to Liberal (10 rows), WASA lines, CME subscription | as drafted | same | ✔ |
| Both-sides table (10 rows) | as drafted | same | ✔ (selection, F16) |
| Edition 4 $1,390,688 | not used | — | ✔ confirmed absent from the draft |

**Proposed lockable definition (D1)** is in R3. The Editor decides whether the family-trust line is included (current study rule: yes, treated as an individual and not named). Excluding it gives $571,985.

---

## Officer verification (as at 15 Nov 2026 AWST)

**Verified current (role unchanged):** Basil Zempilas; Libby Mettam; David Bolt; Sandra Brewer; Adam Hort; Liam Staltari (incl. Opposition Whip); Jonathan Huston (Independent since 25 Jun 2026); Andrew Hastie (incl. Deputy Leader of the Opposition in the House from 17 Feb 2026); Aiden Depiazzi (State President, elected 24–25 Oct 2026); Caroline Di Russo (Federal Vice-President); Tammy Fenwick (State Treasurer); Hannah Hutton; Shane Love; Danielle Green; Paul Gillett; Rod Caddies; Philip Scott; Luke Herdegen; Senator Tyron Whitten; Maryka Groenewald MLC; Jordan Woodhams; Will Golsby; Nicki Ivory; Jason Skinner; Aaron Morey; Nicola Brischetto; Tanya Steinbeck; Rob Mandanici; Warren Pearce; Steve McGuire; Digby Stretch; Andrew Rowland; Josiah Trigg.

**MLC re-count:** Liberal 10, Nationals 2, One Nation 2, Australian Christians 1 (LC total 37).

**Changed (form or geography, not person):**
- "Phil Scott" should be written "Hon. Philip (Phil) Scott MLC".
- Staltari's district spans Stirling and Joondalup.
- Caddies' formal LC title should be added.

**Unverified, and left unnamed by the draft (correctly):** AREEA officers; SFF WA leadership; WASA, SSAA WA and Federation of Hunting Clubs officers; Mannkal officers.
**Still unverified activity claims:** Staltari's ABC Radio segments; the Libertarian AGM having been held on 31 Oct 2026.

---

## People rule and standards

- **People rule: PASS.** There are no private individuals, home or family details, personal contacts or named individual donors. The draft correctly left out a private Gmail address in the LibMail message. Party-secretary names come from a statutory register (public role). Do not copy into the study any staff emails shown on organisation pages. One judgement call is open: private investment companies in 6.10 (F18 / OQ-2).
- **Facts vs assessment:** marked throughout. F17 needs competing explanations added.
- **KQ tags:** present on every subsection, including 6.14 (KQ5/KQ6/KQ9).
- **Legitimate-use test:** 6.12, 6.13 and 6.14 pass. All actions are lawful public civic activity, and none targets, infiltrates or gathers intelligence on left-side groups. 6.14 must still be reworded to description only (F24).
- **Appendix D:** organisations' published contact points only. PASS (URL tweak F28).
- **Appendix C:** C2 is correct on substance. C1–C14 are consistent with the sources checked.

---

## 6.14 S-ID check (requested by PERTH-01)

**Collisions in `sources/source-log.csv` as at 6badbbd/3e5aa6a:** 171 rows and **no duplicate ID strings**. Each 6.14 S-ID resolves to exactly one row, added by PERTH-05. PERTH-02's former S022–S026 (Section 4) are now S167–S171, and Section 4 cites the new IDs. There are no stray references to old S022–S026 in `02-area-profile/`.

**Duplicate or ambiguous sources under different IDs:**
1. **S026 = P04-02** (same WAEC register URL).
2. **S073 = P04-01** (AEC AllAnnualData).
3. **S007 = P04-03** (WAEC applications and notices).
4. **S169 = P04-29** (same ACNC URL, now 404).
5. **S063 = S168** (same ACNC Register dataset URL; PERTH-05 and PERTH-02).
6. **S027** has its title duplicated into the publisher field (data-entry error; publisher should be "ACNC via data.gov.au").
7. **S041** is an undated homepage carrying two specific claims (the merger quote and the clean-energy plan). It is volatile and needs a dated page or archive capture.
8. **S166** is dated "2026 (n.d.)" but quotes Mandanici as REIWA President, so it is on or after 8 Oct 2026.

| S-ID | Resolves to | Supports the 6.14 claim? |
|---|---|---|
| S022, S026 | ABC LC results; WAEC register | Greens' seats and registration: yes (register read 15 Nov). Contingent on CR-003 for "top of index". |
| S027 | ACNC AIS 2024 dataset | Not re-opened (dataset; CR-003 scope). |
| S030, S134 | HRLC releases | Not re-opened; CR-003 scope. |
| S031 | Green Left (C3) | Not re-opened; C3 source for "highest-rated" mobilisation. Medium at most. |
| S037, S121 | Make Renting Fair WA | Not re-opened; CR-003 scope. |
| S040 | ABC 21 Oct 2026 | Yes for "Liberal party room voted on Tuesday [20 Oct] to reject … regardless of the business case" and "Greens strongly opposed". **No** for "Nationals and One Nation had not declared" (F23). |
| S041 | UnionsWA homepage | Yes (merger quote; clean-energy plan "business and investors groups"); volatile (item 7). |
| S051 | Red Flag (C3) | Not re-opened; CR-003 scope. |
| S057 | Fremantle Herald 31 Jul 2026 | Yes for the Nuclear Free WA quote; **not** for the Recfishwest "objective" quote (F27). |
| S069 | WAtoday 11 Sep 2026 | Yes: bill supported by Liberals and One Nation; Greens opposed. |
| S071 | Koala News 28 Oct 2026 (Greens WA statement) | Yes ("lacks any rational justification"; costs, job losses). |
| S144 | SRWA media page | Yes (19 Mar 2026 release: Liberals, Nationals and Greens accepted the letter). |
| S157 | Left of Labor Ed. 2 (box file, C3) | Rating scale is **1–5**, not 0–5 (F25). |
| S160 | REIWA 7 Nov 2026 | Yes ("extremely constrained"; "record lows"). |
| S163 | The West 21 Oct 2026 | Headline supports (body paywalled). |
| S164 | Libertarian tracker | Yes, with the precise wording in R15 (F26). |
| S165 | Recfishwest 2 Oct 2026 | Yes (>80% seagrass lost; cumulative impact; "Our objective isn't to prevent that change"). |
| S166 | REIWA article | Yes ("strongly opposed to rent caps"; "Renters are entitled to security, to proper protections"). |

**Comparison method:** words only. No numeric conversion between the 7.11 index and the 6.8 bands. PASS.

---

## Source grading notes

Proposed rows are in `07-fact-check/CR-002-source-rows.csv`. They use the source-log columns, with id `TBA (P04-xx)` or `TBA (CR002-nn)`.
- **Grade A/1:** official registers, Parliament and Gazette (P04-02/S026, P04-08, P04-09, P04-20, P04-04 official PDF, P04-26, CR002-01, CR002-02, CR002-16) and AEC data (P04-01/S073).
- **Grade A/2:** an organisation's own officer pages, which are authoritative for their own officers (P04-14, CR002-07 to 14).
- **Grade B/2:** party channels (P04-05, P04-06, P04-12, P04-15–17, P04-19, CR002-03, CR002-05, CR002-06), mainstream press (P04-07, P04-10, P04-11, P04-22, CR002-04) and the ACL author page (CR002-15).
- **Superseded:** the GovScanner extract.
- **Access dates:** all accessed 15 Nov 2026 (AWST).
- **URLs:** all reached on 15 Nov 2026 except P04-29/S169 (404, corrected). Some hosts return 403/406 to curl but render in a browser fetch (parliament.wa.gov.au, aph.gov.au, waliberal.org.au, cmewa.com.au, propertycouncil.com.au). These are bot blocks, not dead links.

### Source-ID map (cite these instead of new IDs)
| Provisional | Use |
|---|---|
| P04-01 | **S073** (update used_in to add 6.x; note PERTH-07 re-derivation) |
| P04-02 | **S026** |
| P04-03 | **S007** |
| P04-29 | **S169** (correct URL to …/tools/guides/charities-campaigning-and-advocacy) |
| Edition 4 inherited items | **S021** |
| ABC electorate guides (Secret Harbour, Bullwinkel) | **S019** |
| Kalamunda / Churchlands / Secret Harbour results | **S004 / S005** |
| All other P04-xx and CR002-nn | new S-IDs, to be assigned at merge (rows in CSV) |

---

## Open questions (new; not added to `open-questions.md`)

- **OQ-1 (PERTH-01).** Lock definition D1 for "individuals, aggregated" (R3). Decide whether family-trust lines are included ($591,985 included / $571,985 excluded).
- **OQ-2 (PERTH-01).** People rule for private investment companies (Yandal Investments, Fry Holdings, Khaki Investments): name as registered, or aggregate as "private investment companies"?
- **OQ-3 (CR-001 / PERTH-02).** Confirm the Secret Harbour and Carine LGA overlaps in Table 3.1 match R4/R5, so that Sections 3 and 6 agree.
- **OQ-4 (CR-003).** 6.14 stays contingent until 7.11/7.14 are checked. In particular: S157's 1–5 vs 7.11's 0–5; the WA Socialists five-of-six footprint [S051]; the "highest-rated" non-party nodes [S031, S027].
- **OQ-5 (merge).** De-duplicate S063/S168. Fix the S027 publisher field. Re-cite S041 to dated pages.
- **OQ-6 (PERTH-04).** Hansard check of Herdegen's 22 Oct 2026 first speech wording.
- **OQ-7 (PERTH-02 / PERTH-04).** Re-tabulate the Nationals' 15.8% in Bullwinkel from AEC 2025 results [S008], or keep it flagged.
- **OQ-8 (PERTH-04).** Not independently re-checked: "the only Liberal House division intersecting the 29 LGAs is Canning". This is consistent with Section 3 and Edition 4. Confirm it against AEC division maps for Durack/O'Connor fringes.

---

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-04 Right-Side Network Analyst (fixes)
- **Version:** checked Version 1.2-draft-PERTH-04-2026-11-15 at 7719ec4 + 6badbbd/3e5aa6a
- **Status:** PASS WITH FIXES. Returned for six Major fixes, then re-check.
- **Delivered:** `07-fact-check/CR-002-section-6.md`; `07-fact-check/CR-002-source-rows.csv`; `07-fact-check/CR-002-funding-check.py`
- **Key Questions covered:** KQ5 (main); KQ2, KQ3, KQ4, KQ6, KQ9
- **Sources used:** P04-xx as listed; new CR002-01 to CR002-16; existing S004, S005, S007, S019, S021, S026, S073, S169; 6.14 S-IDs as tabled above
- **Confidence:**
  - High: officer verification, AEC re-derivation and the Gazette correction.
  - Medium: all of 6.14 (contingent on CR-003).
- **Open questions:** OQ-1 to OQ-8 above
- **Actions for PERTH-04:**
  - Apply R1–R15 and F05–F22/F25–F28.
  - Re-cite duplicates per the Source-ID map.
  - Stage only `04-right-network/` files when committing.
- **Legitimate-use test:** passed (6.14 wording fix F24 required for the analytical standard)

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-01 Editor-in-Chief (status)
- **Version:** CR-002 on Version 1.2-draft-PERTH-04-2026-11-15
- **Status:** **Not yet cleared for the Editor.** Verdict PASS WITH FIXES (Critical 0 / Major 6 / Minor 22).
- **Blocking items:**
  1. PERTH-04 must apply the Major fixes F01–F04, F23 and F24.
  2. PERTH-01 must decide OQ-1 (lock D1) and OQ-2.
  3. CR-003 must clear 7.11/7.14 before 6.14 can leave Medium.
  4. Sections 3 and 6 must agree on Secret Harbour and Carine (OQ-3 with CR-001).
- **Provenance:** see P-1. The 6.14 content entered the repo in PERTH-02-labelled commit 6badbbd.
- **Source log:**
  - 44 rows are in CR-002-source-rows.csv (proposed sources plus duplicate and correction notes), for merge after CR-001.
  - P04-01/02/03/29 map to existing S073/S026/S007/S169.
  - S063/S168 are duplicates.
  - `source-log.csv` and `open-questions.md` were not edited.
- **Legitimate-use test:** passed
