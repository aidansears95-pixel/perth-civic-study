# Greater Perth Civic Area Study and Engagement Plan
## Appendix E: Methods, Grading and Verification
**Version 1.2** · issued Monday 16 November 2026 (AWST, UTC+8)

This appendix records the methods, source grading and verification practice used in Version 1.2. It expands the earlier working file (E-D1 and E-D2 only). Those decision IDs are retained, because Appendices F and H refer to them. No new research was undertaken for this issue; the text restates practice already recorded in CHECK REPORTs CR-001 to CR-008, their re-checks, the assembly re-check, and the master source log (`sources/source-log.csv`).

Related files in this folder are the CHECK REPORTs and re-checks, `CR-assembly-recheck-2026-11-16.md`, Appendix I, and the funding-reproduction script `CR-002-funding-check.py`. The source log itself lives at `sources/source-log.csv` and does not carry an appendix letter.

## E.1 Purpose and scope

The study area is the 29 local government areas (LGAs) of Greater Perth, grouped in six sub-regions. Peel, Mandurah and Serpentine-Jarrahdale are out of scope. Only public sources are used. Census figures are labelled Census 2021. Items that have not been verified against an original public source are flagged and are not treated as verified study-area facts.

Study-area boundaries follow the ABS ASGS Edition 3 Local Government Areas 2024 digital boundary files [S242].

The analytic frameworks cited in Section 2.2 are ATP 2-01.3 [S238], ATP 3-57.30 [S239], *A Tradecraft Primer* [S240] and *Structured Analytic Techniques for Intelligence Analysis*, 3rd ed. [S241]. This appendix does not restate those manuals. Logged grades for those methods sources, checked against the source log for this issue, are A1 for [S238], [S239] and [S242], A2 for [S240], and B2 for [S241].

## E.2 Source grading

Sources are graded on the Admiralty scale: reliability A–F and credibility 1–6. Those grades are recorded in the master source log. Claim-level confidence is stated separately as High, Medium or Low.

**Reliability (A–F)**

| Grade | Meaning |
|---|---|
| A | Completely reliable |
| B | Usually reliable |
| C | Fairly reliable |
| D | Not usually reliable |
| E | Unreliable |
| F | Reliability cannot be judged |

**Credibility (1–6)**

| Grade | Meaning |
|---|---|
| 1 | Confirmed by other sources |
| 2 | Probably true |
| 3 | Possibly true |
| 4 | Doubtful |
| 5 | Improbable |
| 6 | Truth cannot be judged |

A combined grade is written as a letter and a number (for example A1, B3). Official and statutory pages used in this edition are typically A1 or A2. Internal compilations cannot, on their own, establish the reliability of the underlying evidence (CR-001).

**Claim confidence.** High, Medium and Low are applied to claims, not to sources. High is used where a figure has been independently confirmed or re-derived from a primary official source. Medium is used where a claim is consistent with the sources but has not been fully re-derived, rests on a secondary report, or is a labelled Assessment. Low is used for unverified or otherwise flagged items, including claims not yet confirmed on an original public source.

A section may carry mixed confidence. For example, Secret Harbour percentages, turnout and the 9 September 2026 declaration are treated as holding on [S005] at High confidence. The raw two-candidate-preferred counts are not in that media release; they are cited instead to the Commission's official results page [S260] (15,851 to 11,864, a margin of 3,987), confirmed on 23 November 2026. OQ-01 remains in Appendix I, which is unchanged (decision of 23 November 2026).

**Source-log fields.** Each row in `sources/source-log.csv` carries: `id`, `title`, `publisher`, `url`, `date_published`, `date_accessed`, `reliability`, `credibility`, `used_in`, `added_by` and `notes`.

**S-number rules.** S-numbers are assigned centrally in one master source log. The log for this edition runs S001–S331.

Duplicates are flagged rather than deleted: S220 is marked "DUPLICATE of S169 — do not cite; use [S169]"; S168 is the same ACNC dataset as S063 and either may be cited. Provisional IDs (for example P01-nn, P04-nn, P06-nn) are replaced by master S-IDs before publication. Citations in the study use only logged `[Snnn]` IDs; S220 is not cited as a source.

## E.3 Verification workflow

Each section is checked after drafting, and the findings are graded Critical, Major or Minor. Required fixes are applied, the changed lines are re-checked, and only then is the section cleared for assembly. Assembly consistency is checked after reassembly. A final consistency pass was run on the reassembled draft (CR-008).

Each CHECK REPORT records the commit checked, a verdict, priority or standing-standard tests, findings with required fixes, remaining open questions, and a HANDOFF. Later light checks (CR-005, CR-006, CR-007 and CR-008) tested consistency with already-cleared figures and did not re-derive every earlier number from primary returns. Reports and re-checks live in this folder.

| Check | Section covered | Original verdict | Outcome |
|---|---|---|---|
| CR-001 | Section 3 (Area profile) | PASS WITH FIXES, 0 Critical / 5 Major / 21 Minor (`7a2268c`) | Re-check **CLEARED FOR EDITOR** (`f6c835e`). Non-blocking opens remain (Secret Harbour counts; OQ-01, OQ-03, OQ-04). |
| CR-002 | Section 6, Appendices C and D (right-side), and 6.14 | PASS WITH FIXES, 0 Critical / 6 Major / 22 Minor (`7719ec4`, `3e5aa6a`) | First re-check **OUTSTANDING** (`ab47a16`) on the 6.14 WA Socialists footprint. Re-check 2 **CLEARED FOR EDITOR** (`0c7538d`). |
| CR-003 | Section 7 (Left civic landscape; descriptive only) | PASS WITH FIXES, 0 Critical / 4 Major / 12 Minor (`82b358a`; report `dd56fa6`) | Re-check **CLEARED FOR EDITOR** (`6ef503b`), subject to a mechanical [S231] citation swap, later applied (`073f1cc`). |
| CR-004 | Section 4 (Civil overlay) and Appendix B (Seat profiles) | PASS WITH FIXES, 0 Critical / 1 Major / 6 Minor (`a6dba2f`, `f86c385`; report `af1fded`) | Re-check **CLEARED FOR EDITOR** (`4e0470c`), subject to the [S230] ID swap. |
| CR-005 | Section 5 (Gap analysis), light check | PASS WITH FIXES, 0 Critical / 0 Major / 4 Minor (`a2eac68`) | Re-check **CLEARED FOR EDITOR** (`07df181`). |
| CR-006 | Sections 8.7 and 8.8 (Economic opportunities; cultural and patronage infrastructure) | PASS WITH FIXES, 0 Critical / 0 Major / 5 Minor (`807b7ab`; report `62eada7`) | Re-check **CLEARED FOR EDITOR** (`42fd139`). |
| CR-007 | Sections 8.1–8.6, 8.9, 8.10 and draft Appendices A and J | PASS WITH FIXES, 0 Critical / 0 Major / 8 Minor (`8f778d2`) | Re-check **CLEARED FOR EDITOR** (`6176ad2`). Includes the top-five challenge review. |
| CR-008 | Final consistency pass on the reassembled draft | PASS WITH FIXES, 0 Critical / 0 Major / 6 Minor (`398bcec`) | F01–F05 **CLEARED** (`fab2f3d`). F06 (refresh the embedded Appendix I) completed at reassembly (`a6699c2`). |

Assembly consistency re-checks of later bill-stage, geography and housing alignments (`1c08cd7`, `b0a7811`, `62f0cf5`) were **CLEARED** (`CR-assembly-recheck-2026-11-16.md`), with one date-label minor on the Section 6 office-holder tables, later restored (`2123550`).

## E.4 Study standards checked

Each CHECK REPORT tests the standing standards of the study. Public sources only, and the 29-LGA scope in E.1, are part of that test. The remaining standards are:

- **People rule.** People are named only in public roles. Private individuals, family details, personal contacts and named individual donors do not appear. Organisation contact points in Appendix D are published organisational contacts only, not personal details.
- **Section 7 is descriptive only.** No motives are inferred. The section is not used to recommend actions against any left-side body. In the engagement plan, Section 7 is used only for clash avoidance and issue-by-issue overlap.
- **Fact is kept separate from labelled Assessment.** Editorial judgements (including 7.11 and the 8.9 scores) are labelled as such and are not treated as source facts.
- **KQ tags.** Every finding carries a Key Question tag (KQ1–KQ9).
- **Legitimate-use test.** No action targets, counters or monitors any group, person or party. Actions are lawful public civic participation. Bodies marked † are treated as service-only and are not asked to carry organiser goals; party work is kept off † premises.
- **Analytical standard.** An Assessment must not offer only one explanation where more than one reading is open; competing explanations are required (CR-002 F17).

## E.5 Definitions and decisions

### E-D1. "Individuals, aggregated" (Section 6.10)

- **Status:** Adopted 15 Nov 2026 (AWST). Proposed in CR-002 (finding F02).
- **Definition:** Itemised lines on the Liberal Party (W.A. Division) FY2024–25 AEC detailed-receipts return where the counterparty is a natural person or a trust. Trading names that are not clearly persons are excluded, and the excluded names are listed.
- **Result under D1:** $591,985 (18 "Donation Received" lines, including one $20,000 family-trust line; $571,985 without the trust). It replaces the draft's $616,985, which had counted a company line recorded under the misspelt name "Austtralian Gypsum" ($25,000, spelling as in the AEC record) as an individual.
- **Reproduction:** `07-fact-check/CR-002-funding-check.py`. The script prints totals only and no donor names.
- **Presentation rule:** individual donors are never named (people rule). Section 6.10 states D1 in a footnote.

### E-D2. Naming corporate donors (Section 6.10)

- **Status:** Adopted 15 Nov 2026 (AWST).
- **Rule:** Private investment companies that are disclosed donors on a public AEC return (e.g. Yandal Investments, Fry Holdings, Khaki Investments) may be named. Give only the entity name, the amount and the AEC source. Do not name, guess at or link to the people behind them, and draw no inference about motive. This rule serves KQ5 (how the network is funded).

The decision on those three entities is as stated in E-D2: give only the entity name, the amount and the AEC source [S073]. Do not name, guess at or link to the people behind them, and draw no inference about motive.

### Other method decisions recorded in the CHECK REPORTs

- **s 5.28 threshold (CR-007; applied `6176ad2`).** Official consolidation 07-at0-01 of the *Local Government Act 1995* (WA), currency start 26 June 2026 [S184]. Exact wording of s 5.28(1): a special meeting of the electors of a district is to be held on the request of not less than (a) 300 electors or 5% of the number of electors — whichever is the lesser number; or (b) one-third of the number of council members. The meeting is to be held not more than 35 days after the request is received. The Local Government Amendment and Repeal Bill 2026 (Bill No. 79), as introduced, does not amend s 5.28.
- **Bill stage (CR-007, CR-008).** The official status of Bill No. 79 is taken from the Parliament of Western Australia Progress of Bills page [S237]. As at 16 November 2026 the bill was introduced, and had its first and second readings, on 14 October 2026; its status is Legislative Assembly Second Reading, not agreed. [S011] and "29 Oct" are not used for the bill stage. Later stages are monitored as OQ-20 in Appendix I.
- **Top-five scoring (CR-007 challenge review; ranks updated in fix round 1 and confirmed in CR-017).** The published top five in Table 8.9b and Figure 8.1 are SH-01, SH-02, SH-03, SH-04 and SH-06. SH-05 ranks sixth. SH-06 remains a December 2026 time-critical action, to be done regardless of rank. The published formula weights Impact ×3 (Score = 3×I + F + T + C + R). That weighting is sensitive: with equal weights, SH-06 ranks first; with Impact ×2, it ties for first. Impact ×3 is retained, and the sensitivity is disclosed in Section 8.9. Section 1 and Appendix A still listed the pre-swap top five (SH-05 as fifth) at the CR-017 check; that text is a fix for the editor, not a change to the ranked list.
- **G12 volunteering rate (CR-005, CR-007, CR-017).** The G12 rate for ages 25–34 is a 29-council re-derivation from Census 2021 G23 [S244], confirmed in CR-017 on 23 November 2026: 11.6% of people aged 25–34 volunteered against 15.2% of all people aged 15+ (shares of all persons in each age band, including “not stated”). This is the lowest share of any age band under 85. G6 and G14 are confirmed on [S236]. The withdrawn 39-LGA ACNC counts are not restored as study-area figures (OQ-16).
- **Office-holder "as at" dates (assembly re-check; `2123550`).** Section 6 office-holder tables and 6.11 state "as at 15 Nov 2026 (verified, CR-002)". The officers were not re-verified on 16 November 2026, so a later 16 November label was not adopted.

## E.6 Limitations and open questions

Open, monitoring and resolved questions are recorded in Appendix I (`07-fact-check/appendix-I-open-questions.md`). This appendix does not restate that register.

The High-impact items listed in Appendix I at issue of this appendix remain OQ-01, OQ-13, OQ-16 and OQ-28, and the High-impact monitoring item remains OQ-20 (later stages of Bill No. 79, [S237]). Appendix I itself is unchanged (decision of 23 November 2026). Two of those register rows are now stale relative to the checked sections: the G12 25–34 volunteering rate has been re-derived for the 29 councils from Census 2021 G23 (11.6% against 15.2%) [S244], and the Secret Harbour vote counts are now cited to the official results page [S260] in Section 3 and Appendix B. OQ-16 (deferred 29-council ACNC counts) and OQ-28 (Section 7.12 October extracts) are unchanged.

Remaining method limitations include items still flagged Low or unverified in the cleared sections, area-based (not elector-weighted) district-to-LGA overlaps (OQ-03), and source-log housekeeping still open in Appendix I (including OQ-31 and the S041 dated-page recites, OQ-32).

This issue of Appendix E resolves OQ-61 in that register. OQ-19 (further figures) is unchanged.

## E.7 Source list

The published sources for this edition are recorded in the master source log (`sources/source-log.csv`), which now runs S001–S331, except S020 and S021, which are withdrawn and are not cited. Those two rows are kept in the log and are not renumbered. A `notes` field records the withdrawal and other log housekeeping. S244–S258 are the master IDs assigned from P03-01 to P03-15; S259 and S260 were added in CR-017; S264–S331 were added in CR-011, including the master IDs for the provisional P02 and P09 sources of Sections 3.3 and 8.7–8.9. No provisional IDs remain in the published text.

Titles used in the published edition omit any edition history of this study. Titles of other works that use an edition number of their own are unchanged: for example *Structured Analytic Techniques for Intelligence Analysis*, 3rd ed. [S241], and the ABS ASGS Edition 3 boundary files [S242] and Commonwealth Electoral Divisions [S174]. S016 is a media report replaced by [S015].

Internal compilations and files without a public web address cannot, on their own, establish a claim (see E.2). S220 is a duplicate of S169 and is not cited; S168 is the same ACNC dataset as S063.

<!-- E7-LIST START (generated by tools/build_source_list.py) -->

**Table E.7.** Sources cited in this edition, in ID order (322 sources). Grade = reliability (A–F) and credibility (1–6), as in E.2.

| ID | Title | Publisher | Web address | Published | Accessed | Grade |
|---|---|---|---|---|---|---|
| S001 | Local Government Directory 2026 | WALGA | <https://walga.asn.au/getmedia/85eb5241-c2ae-4e79-a305-089ecb89e5d7/The-Western-Australian-Local-Government-Directory.pdf> | 2026-03 | 2026-11-07 | A1 |
| S002 | Regional population 2024-25 (latest release; LGA ERP 2024-2025 via ABS ArcGIS service LGA_Regional_Population_2025) | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/people/population/regional-population/latest-release> | 2026-03 | 2026-11-15 | A1 |
| S003 | Population and people by 2021 LGA (Census 2021: born overseas; religion; ADF service) - Data by Region ArcGIS service ABS_Population_and_people_by_2021_LGA_Nov_2023 | Australian Bureau of Statistics | <https://services-ap1.arcgis.com/ypkPEy1AmwPKGNNv/ArcGIS/rest/services/ABS_Population_and_people_by_2021_LGA_Nov_2023/FeatureServer> | 2023-11 | 2026-11-15 | A2 |
| S004 | 2025 WA State Election - Results and Statistics (2CP; margins; turnout; ballot papers) | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/sites/default/files/SGE2025/Reports/WAEC9467%20State%20Election%20Stats+Results%20Report%20WEB.pdf> | 2025 | 2026-11-07 | A1 |
| S005 | Results declared and writ returned for the Secret Harbour by-election (media release) | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/about-us/media/releases/2627> | 2026-09-09 | 2026-11-07 | A2 |
| S006 | One Nation secures victory in Secret Harbour by-election, taking first WA lower house seat | ABC News | <https://www.abc.net.au/news/2026-08-30/one-nation-claims-win-secret-harbour-by-election/107094074> | 2026-08-30 | 2026-11-07 | B2 |
| S007 | Party registration applications and notices (One Nation WA: name changed 10 Nov 2026; no advertised applications) | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/candidates-and-parties/registered-political-parties/applications-and-notices> | 2026-11-10 | 2026-11-15 | A1 |
| S008 | 2025 federal election: two-candidate-preferred and two-party-preferred by division (Tally Room CSV) | Australian Electoral Commission | <https://results.aec.gov.au/31496/Website/HouseDownloadsMenu-31496-Csv.htm> | 2025 | 2026-11-07 | A1 |
| S009 | 2025 Local Government Ordinary Elections - Statewide Report | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/sites/default/files/LGE2025/Report/2025-Local-Government-Election-Report.pdf> | 2026 | 2026-10-23 | A2 |
| S010 | Local government reforms introduced to Parliament (Local Government Amendment and Repeal Bill 2026) | Government of Western Australia | <https://www.wa.gov.au/government/announcements/local-government-reforms-introduced-parliament> | 2026-10-14 | 2026-11-15 | A1 |
| S011 | Local Government Amendment and Repeal Bill 2026 (bill tracker; latest stage 29 Oct 2026) | FOCUp | <https://www.focup.au/bills/wa/local-government-amendment-and-repeal-bill-2026> | 2026-10-29 | 2026-11-15 | C3 |
| S012 | New listings rise but sales are down as Spring selling season starts (October 2026 market update) | REIWA | <https://reiwa.com.au/news/new-listings-rise-but-sales-are-down-as-spring-selling-season-starts/> | 2026-11 | 2026-11-15 | B2 |
| S013 | Perth vacancy rate drops to lowest level in nearly two years | REIWA | <https://reiwa.com.au/news/perth-vacancy-rate-drops-to-lowest-level-in-nearly-two-years/> | 2026-10-13 | 2026-11-15 | B2 |
| S014 | ASX release: Change of company name, ASX code and website address (Seven Media Group Limited; SMG from 10 Nov 2026) | Seven Media Group Limited (via financialreports.eu mirror) | <https://cdn.financialreports.eu/financialreports/media/filings/65885/2026/RNS/65885_rns_2026-11-05_94a92dab-468f-42ef-bbe4-f1b8606be4c0.pdf> | 2026-11-05 | 2026-11-15 | A1 |
| S015 | ASX release: 2026 Annual General Meeting voting results (Item 11 change of name) | Southern Cross Media Group Limited (via Market Index) | <https://www.marketindex.com.au/data-api/api/v1/announcements/XASX:SXL:3A705886/pdf/inline/results-of-annual-general-meeting> | 2026-11-05 | 2026-11-15 | A2 |
| S016 | Seven Media Group shareholders approve name change (reports 96.95%; superseded by S015) | AdNews | <https://www.adnews.com.au/news/seven-media-group-shareholders-approve-name-change> | 2026-11-06 | 2026-11-15 | B4 |
| S017 | ASX release: Implementation of Scheme of Arrangement and changes to the Board | Southern Cross Media Group Limited | <https://announcements.asx.com.au/asxpdf/20260107/pdf/06v1khsjt0d8cs.pdf> | 2026-01-07 | 2026-10-24 | A2 |
| S018 | Tapt Media launches as Laundy Family Office completes Nine acquisition | Mediaweek | <https://www.mediaweek.com.au/tapt-media-launches-as-laundy-family-office-completes-nine-acquisition> | 2026-05 | 2026-10-24 | B2 |
| S019 | WA Election 2025 and Federal Election 2025 electorate guides (Antony Green): Kalamunda, Fremantle, Churchlands, South Perth, Nedlands, Bateman, Kingsley, Secret Harbour, Dawesville, Murray-Wellington; Bullwinkel, Canning, Curtin, Fremantle, Moore | ABC News | <https://www.abc.net.au/news/elections/wa/2025/guide/> | 2025 | 2026-10-24 | B1 |
| S022 | WA election 2025: Legislative Council results | ABC News | <https://www.abc.net.au/news/elections/wa/2025/guide/lc-results> | 2025 | 2026-10-23 | B2 |
| S023 | WA upper house final results revealed | ABC News | <https://www.abc.net.au/news/2025-04-16/wa-upper-house-final-election-results-revealed/105185376> | 2025-04-16 | 2026-10-23 | B2 |
| S025 | WA Senate first preferences by group – 2025 | AEC Tally Room | <https://results.aec.gov.au/31496/Website/SenateStateFirstPrefsByGroup-31496-WA.htm> | 2025 | 2026-10-23 | A1 |
| S026 | Registered political parties in WA | WAEC | <https://www.elections.wa.gov.au/candidates-and-parties/registered-political-parties-in-wa> | n.d. | 2026-11-15 | A1 |
| S027 | ACNC 2024 Annual Information Statement data (FY2023–24 for most charities) | ACNC via data.gov.au | <https://data.gov.au/data/dataset/acnc-2024-annual-information-statement-ais-data> | n.d. | 2026-10-23 | A1 |
| S028 | WA government to introduce new laws on hate speech, face coverings and protests | ABC News | <https://www.abc.net.au/news/2026-02-15/wa-government-introduce-new-protest-hate-speech-laws/106347042> | 2026-02-15 | 2026-10-23 | B2 |
| S029 | WAtoday live blog: WA defence event security bill passes parliament after marathon debate | WAtoday live blog: WA defence event security bill passes parliament after marathon debate | <https://www.watoday.com.au/national/western-australia/wa-news-live-land-forces-expo-security-bill-passes-wa-parliament-after-marathon-debate-20260911-p60whj.html> | 2026-09-11 | 2026-10-23 | B2 |
| S030 | Weapons expo access granted after Supreme Court challenge filed against WA Police | Human Rights Law Centre | <https://www.hrlc.org.au/news/supreme-court-challenge-filed-wa-police/> | 2026-10-05 | 2026-11-15 | B2 |
| S031 | Three years of genocide: nationwide support shown (Perth ~1,500) | Green Left | <https://www.greenleft.org.au/2026/1464/news/three-years-genocide-nationwide-support-shown-justice-palestinians> | 2026-10-13 | 2026-10-23 | C3 |
| S032 | Global Day for Gaza – Boorloo (hosts) | Green Left event | <https://www.greenleft.org.au/2026-10/event/global-day-gaza-3-years-genocide-and-resistance-boorloo> | 2026-10-11 | 2026-10-23 | C2 |
| S033 | Protest Land Forces 2026 (co-host list) | Green Left event | <https://www.greenleft.org.au/2026-10/event/protest-landforces-2026> | 2026-10-06 | 2026-10-23 | C2 |
| S034 | National Day of Action against AUKUS – Boorloo/Rockingham | Green Left event | <https://www.greenleft.org.au/2026-09/event/national-day-action-against-aukus-boorloo> | 2026-09-20 | 2026-10-23 | C2 |
| S035 | Protest Pauline Hanson in Perth (hosts) | Green Left event | <https://www.greenleft.org.au/2026-07/event/protest-pauline-hanson-perth> | 2026-07-21 | 2026-10-23 | C2 |
| S036 | homepage and events | WA Socialists | <https://wa.socialists.org.au/> | n.d. | 2026-11-15 | B2 |
| S037 | Rent cap now would save renters tens of thousands of dollars over five years ('The Cap Still Fits') | Make Renting Fair WA | <https://makerentingfairwa.org.au/news-media/media-releases/rent-cap-now-would-save-renters-tens-of-thousands-of-dollars-over-five-years/> | 2026-10-22 | 2026-11-15 | B2 |
| S038 | Tens of thousands support calls to reject Woodside's Browse proposal | CCWA | <https://www.ccwa.org.au/thousands_of_australians_support_calls_for_environment_minister_watt_to_reject_woodside_s_browse_proposal> | 2026-07-23 | 2026-10-23 | B2 |
| S039 | Oil and gas giant feels the heat from climate activists (Woodside AGM) | AAP | <https://aapnews.aap.com.au/news/oil-and-gas-giant-feels-the-heat-from-climate-activists> | 2026-04-23 | 2026-10-23 | B2 |
| S040 | University students and staff rally against proposed UWA, Murdoch and Curtin merger | ABC News | <https://www.abc.net.au/news/2026-10-21/hundreds-march-parliament-to-protest-wa-university-merger-/107292936> | 2026-10-21 | 2026-11-15 | B1 |
| S041 | homepage | UnionsWA | <https://www.unionswa.com.au/> | n.d. | 2026-11-11 | B2 |
| S042 | Hiroshima–Nagasaki 81st remembrance peace vigil (co-hosts) | Green Left event | <https://www.greenleft.org.au/2026-08/event/hiroshima-nagasaki-81st-remembrance-peace-vigil> | 2026-08-06 | 2026-10-23 | C2 |
| S043 | Green Left event: Save Palestine! Sanction Israel! Break the US Alliance! (Jews for Palestine WA; FOPWA; Russell Square, 15 Nov 2026) | Green Left | <https://www.greenleft.org.au/2026-11/event/save-palestine-sanction-israel-break-us-alliance> | 2026-11 | 2026-11-15 | C2 |
| S044 | WA – Boorloo/Perth branch page | Socialist Alliance | <https://socialist-alliance.org/branch/wa-%E2%80%93-boorlooperth> | n.d. | 2026-10-23 | B2 |
| S045 | Socialist Alternative club page | UWA Student Guild | <https://www.uwastudentguild.com/clubs/socialist-alternative> | n.d. | 2026-11-11 | B2 |
| S046 | Students for Palestine club page | UWA Student Guild | <https://www.uwastudentguild.com/clubs/students-for-palestine> | n.d. | 2026-11-11 | B2 |
| S047 | The Greens (WA) contact page (state office, Stirling St, Perth) | The Greens (WA) | <https://cdn.greens.org.au/wa/contact-us> | n.d. | 2026-10-07 | B2 |
| S048 | Who's who (team page) | CFMEU WA | <https://wa.cfmeu.org/about-the-union/team-members/> | n.d. | 2026-10-23 | B2 |
| S049 | Green Left event: 'Earth's Greatest Enemy' film and panel (Luna Leederville; co-presenters) | Green Left | <https://www.greenleft.org.au/2026-07/event/earths-greatest-enemy-film-and-panel-discussion-abby-martin-1> | 2026-07-21 | 2026-10-07 | C2 |
| S050 | Green Left event: Don't despair, organise – counter-demo (Queer Liberation Boorloo, Yagan Square) | Green Left | <https://www.greenleft.org.au/2026-07/event/dont-despair-organise-counter-demo-against-terfs-and-fascists> | 2026-07-04 | 2026-10-07 | C2 |
| S051 | Impressive result for socialists in WA council elections | Red Flag | <https://redflag.org.au/article/impressive-result-for-socialists-in-wa-council-elections/> | 2025-10-25 | 2026-10-23 | C3 |
| S052 | Socialists Australia-wide launch tour (WA Socialists launch, Fremantle, 11 Jul 2025) | Victorian Socialists | <https://victoriansocialists.org.au/pingers-tour> | 2025 | 2026-10-23 | B2 |
| S053 | info page | Socialism Perth 2026 conference | <https://socialismperth.com/info> | n.d. | 2026-10-23 | B2 |
| S054 | Australia must stop supporting illegal US wars (WA Anti-War Collective launch) | Green Left event | <https://www.greenleft.org.au/2026-03/event/australia-stand-stop-supporting-illegal-us-wars-middle-east> | 2026-03-17 | 2026-10-23 | C2 |
| S055 | About (MUA WA-sponsored site) | Westport Threatens AUKUS | <https://westportthreatensaukus.org/about/> | n.d. | 2026-10-23 | B2 |
| S056 | Sophie McNeill's August update (newsletter) | Greens WA | <https://greens.org.au/wa/news/sophie-mcneills-august-update-0> | 2026-09-03 | 2026-10-23 | B2 |
| S057 | Westport delay fuels fears over Cockburn Sound | Fremantle Herald | <https://heraldonlinejournal.com/2026/07/31/westport-delay-fuels-fears-over-cockburn-sound/> | 2026-07-31 | 2026-11-15 | B2 |
| S058 | author page: Right To Protest WA (event list) | Green Left | <https://www.greenleft.org.au/author/right-protest-wa> | n.d. | 2026-10-23 | C3 |
| S059 | Murdoch Guild: Find a club (incl. Murdoch Students for Palestine) | Murdoch University Guild | <https://www.murdochguild.com.au/find-a-club/> | n.d. | 2026-10-07 | B2 |
| S060 | Perth takes the fight to One Nation | Red Flag | <https://redflag.org.au/article/perth-takes-the-fight-to-one-nation/> | 2026-06 | 2026-10-07 | C3 |
| S061 | Pauline Hanson in Perth amid protesters | ABC News | <https://www.abc.net.au/news/2026-06-10/pauline-hanson-in-perth-amid-protesters/106780510> | 2026-06-10 | 2026-10-23 | B2 |
| S062 | ETU WA Branch homepage (address: 3 Focal Way, Bayswater; news and media releases) | Electrical Trades Union WA | <https://www.etuwa.com.au/> | n.d. | 2026-11-11 | B2 |
| S063 | ACNC Register of Australian charities (data.gov.au extract) | ACNC via data.gov.au | <https://data.gov.au/data/dataset/acnc-register> | n.d. | 2026-10-23 | A1 |
| S064 | Legal observers and aid (WA: 'no centralised legal observer group') | Calls to Action for Palestine Toolkit | <https://palestinetoolkit.org/safety-privacy-rights/legal-observers-and-aid/> | updated 12 Jun 2026 | 2026-10-23 | C3 |
| S065 | Green Left event: Forest Fact Tours 2026 – Round 3 (Mundijong; out of scope) | Green Left | <https://www.greenleft.org.au/2026-11/event/forest-fact-tours-2026-round-3-nov-15> | 2026-11 | 2026-11-15 | C2 |
| S066 | WA House first preferences by party – 2025 | AEC Tally Room | <https://results.aec.gov.au/31496/Website/HouseStateFirstPrefsByParty-31496-WA.htm> | 2025 | 2026-10-23 | A1 |
| S068 | Lessons from One Nation's Secret Harbour by-election win (by Sam Wainwright) | Green Left | <https://www.greenleft.org.au/2026/1461/analysis/lessons-one-nations-secret-harbour-election-win> | 2026-09-03 | 2026-10-23 | C3 |
| S069 | Rough sleepers to be moved away from Perth arms expo under new police powers (bill passed; Liberal and One Nation support) | WAtoday | <https://www.watoday.com.au/politics/western-australia/rough-sleepers-to-be-moved-away-from-perth-arms-expo-under-new-police-powers-20260910-p60wdv.html> | 2026-09-11 | 2026-11-15 | B2 |
| S070 | Activists plan legal action against police ban near Perth weapons expo | The Guardian | <https://www.theguardian.com/australia-news/2026/oct/02/activists-plan-legal-action-against-police-ban-on-entering-security-zone-near-perth-weapons-expo> | 2026-10-02 | 2026-10-23 | B2 |
| S071 | How not to attempt a university merger (Greens WA statement) | The Koala News | <https://thekoalanews.com/how-not-to-attempt-a-university-merger/> | 2026-10 (n.d.) | 2026-11-15 | C2 |
| S072 | Our MPs | The Greens (WA) | <https://greens.org.au/wa/mps> | n.d. | 2026-10-23 | B2 |
| S073 | All annual disclosure data (Party Returns, Detailed Receipts, Significant Third Party Returns) | AEC Transparency Register | <https://transparency.aec.gov.au/Download/AllAnnualData> | n.d. | 2026-10-23 | A1 |
| S074 | Division of Fremantle – 2025 federal election (final) | AEC Tally Room | <https://results.aec.gov.au/31496/Website/HouseDivisionPage-31496-240.htm> | 2025 | 2026-10-23 | A1 |
| S075 | Solidarity will defeat racism (SA WA / CPA-WA forum) | Green Left event | <https://www.greenleft.org.au/2026-08/event/solidarity-will-defeat-racism-how-migrant-and-indigenous-workers-built-australia> | 2026-08-29 | 2026-10-23 | C2 |
| S076 | Embracing apocalypse: Labor's plan for climate collapse (SA WA) | Green Left event | <https://www.greenleft.org.au/2026-10/event/embracing-apocalypse-labors-plan-climate-collapse> | 2026-10-17 | 2026-10-23 | C2 |
| S077 | Response to the Socialist Party's proposal for unity | Socialist Alliance | <https://socialist-alliance.org/news/2025-11-24/socialist-alliance-response-socialist-partys-proposal-unity> | 2025-11-24 | 2026-10-23 | B2 |
| S078 | Socialist Party electoral registration update | Victorian Socialists | <https://www.victoriansocialists.org.au/news/socialist-party-electoral-registration-update> | 2025-11-12 | 2026-10-23 | B2 |
| S079 | Reporting from the WA Socialists conference | Partisan | <https://partisanmagazine.org/2026/02/18/invigoriation-vs-administration-at-the-wa-socialists-conference/> | 2026-02-18 | 2026-10-23 | C3 |
| S080 | Apply to join WA Socialists (electoral registration eligibility) | Socialists (WA) | <https://member.socialists.org.au/join/wa> | n.d. | 2026-11-15 | B2 |
| S081 | Pauline Hanson addresses Perth event | ABC News | <https://www.abc.net.au/news/2026-07-21/pauline-hanson-addresses-white-australia-policy-perth-event/106936050> | 2026-07-21 | 2026-10-23 | B2 |
| S082 | 6PR, 'Their message is getting out there': protesters rally outside Hanson's breakfast event | 6PR | <https://www.6pr.com.au/their-message-is-getting-out-there-protesters-rally-outside-hansons-breakfast-event/> | 2026-07-21 | 2026-10-07 | B3 |
| S083 | 'A crack of light through the door': founding the Australian Socialist Party | Red Flag | <https://redflag.org.au/article/a-crack-of-light-through-the-door-founding-the-australian-socialist-party/> | 2026-07-24 | 2026-10-23 | C3 |
| S084 | Roger Cook yields power after WA Labor factional tussle | ABC News | <https://www.abc.net.au/news/2026-07-11/roger-cook-yields-power-after-wa-labor-factional-tussle/106903962> | 2026-07-11 | 2026-10-07 | B2 |
| S085 | UWU: formidable Labor Left powerbroker | Labor Tribune | <https://labortribune.net.au/uwu-formidable-labor-left-powerbroker/> | 2026-03-02 (upd. 2026-07-12) | 2026-10-07 | C3 |
| S086 | WA Labor's factional makeup has changed dramatically since Saturday | WAtoday | <https://www.watoday.com.au/politics/western-australia/wa-labor-s-factional-makeup-has-changed-dramatically-since-saturday-here-s-what-we-know-20250312-p5lizv.html> | 2025-03-12 | 2026-10-07 | B3 |
| S087 | 2024–25 annual returns (political parties, associated entities, third-party campaigners) | WAEC | <https://www.elections.wa.gov.au/annual-returns-2024-2025> | n.d. | 2026-10-23 | A1 |
| S088 | Western Australia tag page (article list) | Red Flag | <https://redflag.org.au/tag/western-australia/> | n.d. | 2026-10-23 | C3 |
| S089 | Socialists' election registration at an impasse | Labor Tribune | <https://labortribune.net.au/socialists-election-registration-at-an-impasse/> | 2025 | 2026-10-23 | C3 |
| S090 | Student Guild election results 2026 | Curtin University | <https://www.curtin.edu.au/news/oasis-news/curtin-student-guild-election-results-2026/> | 2026-10-01 | 2026-10-23 | B2 |
| S091 | Perth Branch page | CPA | <https://cpa.org.au/perth-branch/> | n.d. | 2026-10-23 | C3 |
| S092 | Protest Land Forces 2026 (event) | CPA | <https://cpa.org.au/event/protest-land-forces-2026/> | 2026-10 | 2026-10-23 | C3 |
| S093 | Red Spark host page and events | Humanitix | <https://events.humanitix.com/host/red-spark> | n.d. | 2026-10-23 | B2 |
| S094 | 'Seeing Red' column | Fremantle Shipping News | <https://fremantleshippingnews.com.au/2026/08/18/seeing-red-an-empire-is-sinking-and/> | 2026-08-18 | 2026-10-23 | C3 |
| S095 | Solidarity meetings (branch list incl. Perth) | Solidarity | <https://solidarity.net.au/meetings/> | n.d. | 2026-11-11 | C3 |
| S096 | Solidarity magazine #211 (contacts page lists Perth) | Solidarity magazine #211 (contacts page lists Perth) | <https://solidarity.net.au/wp-content/uploads/2026/09/Soli211.pdf> | 2026-09 | 2026-10-23 | C3 |
| S097 | Trans Day of Resistance 2026 – Boorloo (Queer Liberation Boorloo) | Green Left event | <https://www.greenleft.org.au/2026-11/event/trans-day-resistance-2026-boorloo> | 2026-11-21 | 2026-11-15 | C2 |
| S098 | Green Left event: That's fighting music (Queer Liberation Boorloo fundraiser, Boorloo Activist Centre) | Green Left | <https://www.greenleft.org.au/2026-10/event/thats-fighting-music> | 2026-10-24 | 2026-10-07 | C2 |
| S099 | People's Expo (ILPS Australia / Migrante Perth) | Green Left event | <https://www.greenleft.org.au/2026-10/event/peoples-expo> | 2026-10-07 | 2026-10-23 | C2 |
| S100 | SEP meetings in Australia and New Zealand (no Perth venue) | WSWS | <https://www.wsws.org/en/articles/2026/05/12/udfy-m12.html> | 2026-05-12 | 2026-10-23 | C3 |
| S101 | Join page | Revolutionary Communist International (Australia) | <https://communist.org.au/join/> | n.d. | 2026-10-23 | B2 |
| S102 | About | Partisan | <https://partisanmagazine.org/about/> | n.d. | 2026-11-11 | C3 |
| S103 | TUFA launches in Perth, WA | Partisan | <https://partisanmagazine.org/2025/12/01/tufa-launches-in-perth-wa/> | 2025-12-01 | 2026-10-07 | C3 |
| S104 | incl. Annexure C | Fair Work (Registered Organisations) (CFMEU C&G Division Administration) Determination 2024 | <https://cg.cfmeu.org/wp-content/uploads/2024/10/240823-Determination_23-August-2024.pdf> | 2024-08-23 | 2026-10-23 | A1 |
| S105 | CFMEU construction arm placed into administration, including WA and ACT branches | ABC News | <https://www.abc.net.au/news/2024-08-23/cfmeu-branches-forced-into-administration/104260994> | 2024-08-23 | 2026-10-23 | B2 |
| S106 | Appointment of new CFMEU Administrator | Fair Work Commission | <https://www.fwc.gov.au/about-us/news-and-media/news/general-manager-statement-appointment-new-cfmeu-administrator> | 2026-05-22 | 2026-10-23 | A1 |
| S107 | Stop SCL Privatisation rally, Solidarity Park (16 Jul 2026) | CPSU/CSA | <https://www.cpsucsa.org/scl_rally_16072026> | 2026-07 | 2026-10-07 | B2 |
| S108 | homepage (constitutional aims) | Friends of Palestine WA | <https://fopwa.org/> | n.d. | 2026-10-23 | B2 |
| S109 | Stop Killing Kids – sanction Israel now (FOPWA, J4P WA, HCW4P WA) | Green Left event | <https://www.greenleft.org.au/2026-07/event/protest-stop-killing-kids-sanction-israel-now> | 2026-07-25 | 2026-10-23 | C2 |
| S110 | Forrest Place full as Perth crowds join national pro-Palestine rally | WAtoday | <https://www.watoday.com.au/national/western-australia/forrest-place-full-as-perth-crowds-join-national-pro-palestine-rally-20250824-p5mpd1.html> | 2025-08-24 | 2026-10-23 | B2 |
| S111 | Pro-Palestinian rallies across Australia | ABC News | <https://www.abc.net.au/news/2025-08-24/pro-palestian-rallies-protest-brisbane-melbourne-sydney/105690512> | 2025-08-24 | 2026-10-23 | B2 |
| S112 | WA Anti-War Collective organisers on protesting Land Forces 2026 | Sydney Criminal Lawyers blog | <https://www.sydneycriminallawyers.com.au/blog/resisting-rising-militarism-wa-anti-war-collective-organisers-on-protesting-land-forces-2026/> | 2026 | 2026-10-23 | C3 |
| S113 | Green Left event: Land Forces protest community day (Boorloo Activist Centre) | Green Left | <https://www.greenleft.org.au/2026-10/event/land-forces-protest-community-day-info-workshops-and-film> | 2026-10-05 | 2026-10-07 | C2 |
| S114 | Hundreds protest against Land Forces defence expo | ABC News | <https://www.abc.net.au/news/2026-10-06/hundreds-protest-against-land-forces-defence-expo/107223822> | 2026-10-06 | 2026-10-23 | B2 |
| S115 | More than 1000 people protest genocide, AUKUS at Land Forces | Green Left | <https://www.greenleft.org.au/2026/1464/news/more-1000-people-protest-genocide-aukus-land-forces> | 2026-10 | 2026-10-23 | C3 |
| S116 | Peace protests demand Australia scraps AUKUS | Green Left | <https://www.greenleft.org.au/2026/1463/news/peace-protests-demand-australia-scraps-aukus-cuts-weapons-ties-israel> | 2026-09 | 2026-10-23 | C3 |
| S117 | Thousands of WA students skip school for 'Say No to Pauline Hanson' rally | PerthNow | <https://www.perthnow.com.au/wa/thousands-of-wa-students-skip-school-for-rowdy-say-no-to-pauline-hanson-rally-in-perth-cbd-c-22721354> | 2026-08 | 2026-10-23 | B2 |
| S118 | Students say no to Hanson – Boorloo | Green Left event | <https://www.greenleft.org.au/2026-08/event/students-say-no-hanson-nationwide-day-protest-boorloo-perth> | 2026-08-13 | 2026-10-23 | C2 |
| S119 | Sold-out screening of 'No Other Land' | Green Left | <https://www.greenleft.org.au/2025/1426/news/sold-out-screening-no-other-land-raises-funds-medical-support-palestinians> | 2025-03 | 2026-10-23 | C3 |
| S120 | Groups directory | Unionists for Palestine | <https://www.unionistsforpalestine.com.au/groups-directory> | n.d. | 2026-10-23 | B2 |
| S121 | homepage and news (incl. 4 May 2026 and 22 Oct 2026 releases) | Make Renting Fair WA | <https://makerentingfairwa.org.au/> | n.d. | 2026-10-23 | B2 |
| S122 | Perth Mornings: Shelter report calls for rental caps (Make Renting Fair, 'The Cap Still Fits') | ABC Radio Perth | <https://www.abc.net.au/listen/programs/perth-mornings/shelter-report-calls-for-rental-caps/107295762> | 2026-10-22 | 2026-11-15 | B2 |
| S123 | LinkedIn: 'part of the Make Renting Fair Alliance' / welcomes end of no-grounds evictions (seen via search) | Circle Green Community Legal | <https://www.linkedin.com/posts/circlegreen_makerentingfair-warentersrights-activity-7457016625574342656-Egbt> | 2026 | 2026-10-23 | B2 |
| S124 | Organisers of Invasion Day rally urge WA Premier to pursue major reforms | National Indigenous Times | <https://nit.com.au/09-02-2026/22541/critical-national-importance-organisers-of-invasion-day-rally-urge-wa-premier-to-pursue-major-reforms-in-wake-of-attack> | 2026-02-09 | 2026-10-23 | B2 |
| S125 | Uncle Hedley Hayward: 'Today is a Day of Mourning' | Green Left | <https://www.greenleft.org.au/2026/1446/analysis/uncle-hedley-hayward-today-day-mourning> | 2026-01-27 | 2026-10-23 | C3 |
| S126 | Invasion Day Rally 2026 – Boorloo | Green Left event | <https://www.greenleft.org.au/2026-01/event/invasion-day-rally-2026-boorloo> | 2026-01-26 | 2026-10-23 | C2 |
| S127 | Reclaim the Space (Boorloo Aboriginal Alliance) | South West Aboriginal Land and Sea Council | <https://www.noongar.org.au/news/reclaim-the-space> | 2026-03-27 | 2026-10-23 | B2 |
| S128 | Hundreds gather to reclaim Boorloo/Perth site of alleged January 26 terror attack | National Indigenous Times | <https://nit.com.au/29-03-2026/23454/hundreds-gather-to-reclaim-boorlooperth-site-of-alleged-january-26-terror-attack> | 2026-03-29 | 2026-10-23 | B2 |
| S129 | Boorloo Walk for Truth (Boorloo Aboriginal Alliance) | Reconciliation Australia NRW calendar | <https://www.reconciliation.org.au/event/boorloo-walk-for-truth/> | 2026-05-27 | 2026-10-23 | B2 |
| S130 | Protesters storm stage before Anthony Albanese speaks at resources event | Nine.com.au | <https://www.nine.com.au/australia-news/wa/protesters-storm-stage-prime-minister-anthony-albanese-speech-20260429-p5zs26.html> | 2026-04-29 | 2026-10-23 | B2 |
| S131 | Nuclear Free WA homepage (self-description) | Nuclear Free WA | <https://www.nuclearfreewa.com/> | n.d. | 2026-11-11 | B2 |
| S132 | Woodside carbon bomb approved | Extinction Rebellion Australia | <https://ausrebellion.earth/news/woodside-carbon-bomb-approved-in-labor-betrayal/> | 2025 | 2026-10-23 | B2 |
| S133 | website | Grandparents for Climate Action | <https://grandparentsforclimateaction.au/> | n.d. | 2026-11-11 | B2 |
| S134 | Cook Government's anti-protest bill must be scrapped | Human Rights Law Centre | <https://www.hrlc.org.au/news/cook-governments-anti-protest-bill-must-be-scrapped-to-protect-peaceful-protest/> | 2026-04-16 | 2026-10-23 | B2 |
| S135 | Cook Government's anti-protest Bills raise constitutional concerns | Human Rights Law Centre | <https://www.hrlc.org.au/news/cook-wa-protest-concerns/> | 2026-08-20 | 2026-10-23 | B2 |
| S136 | WA Greens staffer's Land Forces ban overturned after police backflip | Sydney Morning Herald / WAtoday | <https://www.smh.com.au/politics/western-australia/wa-greens-staffer-s-land-forces-ban-overturned-after-police-backflip-20261005-p612xa.html> | 2026-10-05 | 2026-11-15 | B2 |
| S137 | Lawful speech, protests and petitions in WA | EDO | <https://www.edo.org.au/publication/lawful-speech-protests-and-petitions/> | n.d. | 2026-10-23 | B2 |
| S138 | Protest and police powers in WA factsheet (Defending the Defenders) | EDO | <https://www.edo.org.au/wp-content/uploads/2024/02/231214-WA-Protest-and-Police-Powers-Factsheet-updated-Nov-2023.pdf> | updated 2023 | 2026-10-23 | B2 |
| S139 | WA legal centres welcome $2m funding but warn more is needed | Community Legal WA | <https://communitylegalwa.org.au/news/the-west-australian-wa-legal-centres-welcome-2m-funding-but-warn-more-is-needed/> | 2026-10-08 | 2026-10-23 | B2 |
| S140 | Humanitarian (immigration and refugee legal service) | Circle Green Community Legal | <https://circlegreen.org.au/humanitarian/> | n.d. | 2026-10-23 | B2 |
| S141 | LinkedIn posts on PEP exclusion orders and local homelessness policy (seen via search) | Street Law Centre WA | <https://www.linkedin.com/posts/street-law-centre-wa-inc-_a-recent-report-by-ombudsman-wa-has-highlighted-activity-7516339594297081856-obCn> | 2026 | 2026-10-23 | B2 |
| S142 | Aboriginal Legal Service receives funding boost | National Indigenous Times | <https://nit.com.au/10-09-2026/26409/aboriginal-legal-service-receives-funding-boost-for-vital-work> | 2026-09-10 | 2026-10-23 | B2 |
| S143 | Raise the Age WA campaign | Social Reinvestment WA | <https://www.socialreinvestmentwa.org.au/raise-the-age> | n.d. | 2026-10-23 | B2 |
| S144 | Media page (2022–2026 releases) | Social Reinvestment WA | <https://www.socialreinvestmentwa.org.au/media> | n.d. | 2026-10-23 | B2 |
| S145 | In Limbo: a conversation on seeking asylum in WA (event) | CARAD | <https://www.carad.org.au/events-feed/2026/3/26/in-limbo-a-conversation-on-seeking-asylum-in-wa> | 2026-04-22 | 2026-10-23 | B2 |
| S147 | Lawyers Letter (Australian lawyers' open letters on Gaza) | Lawyers Letter (Australian lawyers' open letters on Gaza) | <https://lawyersletter.au/> | 2023–24 | 2026-10-23 | B2 |
| S148 | website | Lawyers for Climate Justice | <https://www.lawyersforclimatejustice.org/> | n.d. | 2026-10-23 | B2 |
| S149 | Activist and resistance centres | Resistance Books | <https://www.resistancebooks.com/activist-and-resistance-centres/> | n.d. | 2026-11-11 | B2 |
| S150 | Green Left event: Institutional silencing of the Palestine solidarity movement (FOPWA, State Library Theatre) | Green Left | <https://www.greenleft.org.au/2026-08/event/institutional-silencing-palestine-solidarity-movement> | 2026-08-21 | 2026-10-07 | C2 |
| S151 | Socialist Alliance to contest Fremantle, WA Senate | Green Left | <https://www.greenleft.org.au/2025/1424/news/socialist-alliance-contest-fremantle-wa-senate-people-profit-platform> | 2025-02-19 | 2026-10-23 | C3 |
| S152 | A local socialist alternative | Western Independent | <https://westernindependent.com.au/2025/08/11/a-local-socialist-alternative/> | 2025-08-11 | 2026-10-23 | B2 |
| S156 | Tenancy service page | Circle Green Community Legal | <https://circlegreen.org.au/tenancy/> | n.d. | 2026-10-23 | B2 |
| S157 | Left of Labor: Perth & Western Australia (compiled 23 Oct 2026; reach ratings are editorial) | Unpublished compilation | No public web address (file source; see E.2) | 2026-10-23 | 2026-11-15 | C3 |
| S158 | FD019 State campaign account annual return 2024–25 – Conservation Council WA | WAEC | <https://www.elections.wa.gov.au/sites/default/files/political_funding/2024-2025%20Annual%20Returns/FD019%20-%20State%20Campaign%20Account%20Annual%20Return%202024-2025%20-%20Conservation%20Council_Redacted.pdf> | 2025 | 2026-10-23 | A1 |
| S159 | Land Forces Event (Special Powers) Bill 2026 – parliamentary progress | GovScanner | <https://www.govscanner.com.au/bills/land-forces-event-special-powers-bill-2026> | 2026-09 | 2026-11-15 | C2 |
| S160 | Policy changes must be based on sound data, not sensational claims | REIWA | <https://reiwa.com.au/news/policy-changes-must-be-based-on-sound-data--not-sensational-claims/> | 2026-11 (n.d.) | 2026-11-15 | B2 |
| S161 | Politics at the Palace: peace is union business (CPA-WA) | Green Left event | <https://www.greenleft.org.au/2026-06/event/politics-palace-peace-union-business> | 2026-06 | 2026-10-23 | C2 |
| S162 | website | Street Law Centre WA | <https://streetlawcentre.org.au/> | n.d. | 2026-10-23 | B2 |
| S163 | Tony Buti admits uni merger plans may fail as Basil Zempilas confirms Liberals will vote against legislation | The West Australian | <https://thewest.com.au/politics/state-politics/tony-buti-admits-uni-merger-plans-may-fail-as-basil-zempilas-confirms-liberals-will-vote-against-legislation-c-23050026> | 2026-10 | 2026-10-25 | B2 |
| S164 | How they voted (liberty tracker, 42nd Parliament; last checked 13 Nov 2026) | Libertarian Party WA | <https://wa.libertarians.org.au/how-they-voted> | 2026-11-13 | 2026-11-15 | C2 |
| S165 | Our vision for a healthier, more productive Cockburn Sound | Recfishwest | <https://recfishwest.org.au/news/our-vision-for-a-healthier-more-productive-cockburn-sound/> | 2026-10-02 | 2026-11-15 | B2 |
| S166 | Rent caps do not benefit the market | REIWA | <https://reiwa.com.au/the-wa-market/resources/articles/rent-caps-do-not-benefit-the-market/> | 2026 (n.d.) | 2026-11-15 | B2 |
| S167 | OpenStreetMap community-venue counts for the 29 metro LGAs (single Overpass query) | OpenStreetMap contributors (ODbL), via overpass.private.coffee | <https://www.openstreetmap.org/copyright> | 2026-11-15 | 2026-11-15 | B3 |
| S168 | ACNC Register of Australian charities (CSV; last modified 9 Nov 2026) - referenced, not processed; same dataset as S063, cite either | ACNC via data.gov.au | <https://data.gov.au/data/dataset/acnc-register> | 2026-11-09 | 2026-11-15 | A1 |
| S169 | Charities, elections and advocacy (guidance) | Australian Charities and Not-for-profits Commission | <https://www.acnc.gov.au/tools/guides/charities-campaigning-and-advocacy> | n.d. | 2026-10-24 | A2 |
| S170 | Protests, marches and rallies in the city (guidance) | City of Perth | <https://perth.wa.gov.au/en/forms-and-payments/Hire-and-Bookings/marches-and-rallies-in-the-city> | n.d. | 2026-10-24 | A2 |
| S171 | Public Order in Streets Act 1984 (WA) | WA Legislation | <https://www.legislation.wa.gov.au/legislation/statutes.nsf/law_a644.html> | 1984 | 2026-10-24 | A2 |
| S172 | Charges - Electoral Office Threats (WA Police: man charged over threats at an electoral office, Victoria Park, 21 Oct 2026) | Government of Western Australia (WA Police Force) | <https://www.wa.gov.au/government/announcements/charges-electoral-office-threats> | 2026-10-21 | 2026-11-15 | A1 |
| S173 | SLIP Public Services - Boundaries MapServer: State Electorates [Current] (LGATE-069; 2023 distribution districts used at the 8 Mar 2025 SGE), Local Government Authority Boundaries (LGATE-233), Localities (LGATE-234) | Landgate (Government of Western Australia) | <https://public-services.slip.wa.gov.au/public/rest/services/SLIP_Public_Services/Boundaries/MapServer> | 2025-03 | 2026-11-15 | A2 |
| S174 | ASGS Edition 3 (2025) Commonwealth Electoral Divisions (CED) - ABS mesh-block approximation of AEC 2025 division boundaries | Australian Bureau of Statistics | <https://geo.abs.gov.au/arcgis/rest/services/ASGS2025/CED/MapServer> | 2025 | 2026-11-15 | A2 |
| S175 | State Government introduces Local Government Amendment and Repeal Bill to WA Parliament (all-in all-out four-year cycles from 2031) | WALGA | <https://walga.asn.au/media-and-resources/media-releases/state-government-introduces-local-government-amendment-and-repeal-bill-to-wa-parliament> | 2026-10-15 | 2026-11-15 | B2 |
| S176 | Councils fire back at chaos claims (Minister–WALGA dispute over dysfunction claims) | Government News | <https://www.governmentnews.com.au/councils-fire-back-at-chaos-claims/> | 2026-11-04 | 2026-11-15 | B2 |
| S177 | Statewide Demersal Scalefish (key issue page; Ministerial Advisory Committee and reopening terms) | Recfishwest | <https://recfishwest.org.au/key-issues/state-wide-demersal-scalefish/> | 2026 | 2026-11-15 | B2 |
| S178 | What life will look like for WA's fishers after controversial ban lifts (parliamentary inquiry; DPIRD catch and season evidence) | WAtoday | <https://www.watoday.com.au/politics/western-australia/what-life-will-look-like-for-wa-s-fishers-after-controversial-ban-lifts-20261103-p61b1o.html> | 2026-11-03 | 2026-11-15 | B2 |
| S179 | Crime statistics (method and quality statement) | WA Police Force | <https://www.wa.gov.au/organisation/western-australia-police-force/crime-statistics> | 2026-08-10 | 2026-11-15 | A1 |
| S180 | Year to date annual crime statistics, FY2025–26 (Jul 2025–Jun 2026; data extracted 6 Jul 2026) | WA Police Force | <https://www.wa.gov.au/media/49606/download?inline=> | 2026-08-10 | 2026-11-15 | A1 |
| S181 | Matilda Bay ferry terminal: Protest to go to Parliament House | PerthNow | <https://www.perthnow.com.au/news/environment/matilda-bay-ferry-terminal-protest-to-go-to-parliament-house-community-demands-project-pause-in-recent-rally-c-23042986> | 2026-10 | 2026-11-15 | B2 |
| S182 | A safer Swan River for all Western Australians (campaign site) | Safety on Swan | <https://safetyonswan.com.au/> | n.d. | 2026-11-15 | B3 |
| S183 | Save Matilda Bay Rallies – 18 October & 12 November 2026; Save Matilda Bay – There's Still Time | Sailability WA | <https://www.sailabilitywa.org.au/save-matilda-bay-rallies-18-october-12-november-2026/> | 2026-10 | 2026-11-15 | B3 |
| S184 | Local Government Act 1995 (WA), including s 5.24 (question time) and s 5.27–5.28 (electors' meetings) | WA Legislation | <https://www.legislation.wa.gov.au/legislation/statutes.nsf/main_mrtitle_551_homepage.html> | 1995 | 2026-11-15 | A2 |
| S185 | Electoral Act 1907 - Notice of Amendment to the Register (ss 62H & 62K), notice EL401: Pauline Hanson's One Nation renamed One Nation WA, amended 10 Nov 2026; Government Gazette No. 145, 13 Nov 2026, p. 2636 (official PDF; replaces GovScanner extract and the No. 144 citation) | State of Western Australia (Electoral Commissioner; Government Printer) | <https://www.legislation.wa.gov.au/legislation/prod/gazettestore.nsf/FileURL/gg2026_145.pdf/$FILE/Gg2026_145.pdf?OpenElement> | 2026-11-13 | 2026-11-15 | A1 |
| S186 | A message from your new State President (Aiden Depiazzi) - elected 24-25 Oct; Treasurer Tammy Fenwick; Di Russo Federal Vice-President; State Council Sat 5 Dec 2026 | Liberal Party of WA (LibMail) | <https://www.libmail.org.au/post/a-message-from-your-new-state-president> | 2026-11-02 | 2026-11-15 | B2 |
| S187 | Angus Taylor: Address to the Western Australian State Conference (24 Oct 2026; 'impending appointment' of Depiazzi) | Liberal Party of Australia | <https://www.liberal.org.au/2026/10/24/address-to-the-western-australian-state-conference> | 2026-10-24 | 2026-11-15 | B2 |
| S188 | Outgoing WA Liberals president declares 'The Clan' a footnote (Di Russo; Depiazzi former Young Liberals president; One Nation remarks) | WAtoday | <https://www.watoday.com.au/politics/western-australia/outgoing-wa-liberals-president-declares-the-clan-a-footnote-20260921-p60yoq.html> | 2026-09-21 | 2026-11-15 | B2 |
| S189 | Current Legislative Assembly members by political party | Parliament of Western Australia | <https://www.parliament.wa.gov.au/Parliament/memblist.nsf/screenLAMembersParty> | current page | 2026-11-15 | A1 |
| S190 | Member page: Mr Jonathan Huston MLA (Liberal until 25 June 2026; Independent from 25 June 2026) | Parliament of Western Australia | <https://www.parliament.wa.gov.au/Parliament/memblist.nsf/d568c74c360e0bd4482568fc00652fea/c931a00b2ddec06248258c4d0025b083?OpenDocument=> | current page | 2026-11-15 | A1 |
| S191 | Nedlands MP Jonathan Huston quits WA Liberal Party | ABC News | <https://www.abc.net.au/news/2026-06-25/nedlands-mp-jonathan-huston-quits-wa-liberal-party/106840964> | 2026-06-25 (updated 2026-06-26) | 2026-11-15 | B2 |
| S192 | 'WA needs a fairer return': Nedlands MP Jonathan Huston quits WA Liberal party (Zempilas: Liberals will contest Nedlands in 2029) | WAtoday | <https://www.watoday.com.au/national/western-australia/zempilas-disappointed-as-nedlands-mp-jonathan-huston-quits-wa-liberal-party-20260625-p60a4h.html> | 2026-06-25 | 2026-11-15 | B2 |
| S193 | State Team (6 MLAs; 10 MLCs) | Liberal Party of WA | <https://www.waliberal.org.au/state-members/> | current page | 2026-11-15 | B2 |
| S194 | Leader of the Opposition official site: Our Leader; media releases 5 Nov 2026 (CME breakfast reforms) and 9 Nov 2026 (petition) | Office of the Leader of the Opposition (WA) | <https://loop.wa.gov.au/2026/11/05/opposition-unveils-practical-reforms-to-unlock-investment/> | 2026-11-05; 2026-11-09 | 2026-11-15 | A2 |
| S195 | Leadership and Governance (CEO Will Golsby, appointed March 2026; Board President Nicki Ivory) | CCIWA | <https://cciwa.com/about-us/leadership-governance/> | current page | 2026-11-15 | A2 |
| S196 | Our WA Team (Rod Caddies state leader appointed by Pauline Hanson; Phil Scott MLC; Senator Tyron Whitten; Luke Herdegen) | One Nation Western Australia | <https://wa.onenation.org.au/team> | current page | 2026-11-15 | B2 |
| S197 | Our Team (Hannah Hutton, WA Young Liberals President; Federal Young Liberal Vice-President) | Young Liberal Movement of Australia | <https://www.youngliberal.org.au/team> | current page | 2026-11-15 | B2 |
| S198 | 2026 State Conference Wrap (Perth; Royalties for Regions; Regional Family Guarantee) | The Nationals WA | <https://nationalswa.com/2026-state-conference-wrap/> | 2026-08-24 | 2026-11-15 | B2 |
| S199 | Our People (Jordan Woodhams, President) | Libertarian Party WA | <https://wa.libertarians.org.au/our_people> | current page | 2026-11-15 | B2 |
| S200 | Hon Andrew Hastie MP - biography and electorate (Canning: Mandurah, Murray, Waroona, part Rockingham, part Serpentine-Jarrahdale) | Parliament of Australia | <https://www.aph.gov.au/A_Hastie_MP> | current page | 2026-11-15 | A1 |
| S201 | One Nation MP says his party plans to govern in first speech (speech wording: 'fighting to win and intend to govern'); read in full 15 Nov 2026 | WAtoday | <https://www.watoday.com.au/politics/western-australia/one-nation-mp-says-his-party-plans-to-govern-in-first-speech-20261022-p617x6.html> | 2026-10-22 | 2026-11-15 | B2 |
| S202 | Government Gazettes for 2026 (index: No. 145, 13 Nov 2026, pp. 2633-48; No. 144 does not contain EL401) | Parliamentary Counsel's Office / WA Legislation | <https://www.legislation.wa.gov.au/legislation/statutes.nsf/gazettes2026.html> | 2026-11-13 | 2026-11-15 | A1 |
| S203 | Current Legislative Council members by political party (Liberal 10; Nationals 2; One Nation 2; Australian Christians 1 - Groenewald; 37 total) | Parliament of Western Australia | <https://www.parliament.wa.gov.au/Parliament/memblist.nsf/screenLCMembersParty> | current page | 2026-11-15 | A1 |
| S204 | Senators and Members search - senators (Senator Tyron Whitten, Western Australia, One Nation) | Parliament of Australia | <https://www.aph.gov.au/Senators_and_Members/Parliamentarian_Search_Results?q=&sen=1&par=-1&gen=0&ps=96&st=1> | current page | 2026-11-15 | A1 |
| S205 | Federal Management Committee (Paul Gillett, President - The Nationals Western Australia) | National Party of Australia | <https://www.nationals.org.au/about/federal-management-committee> | current page | 2026-11-15 | B2 |
| S206 | Tributes flow for former Nationals WA leader Max Trenorden (Nationals WA president Paul Gillett at state conference 22 Aug 2026) | ABC News | <https://www.abc.net.au/news/2026-08-23/max-trenorden-former-nationals-wa-leader-dies-prompting-tributes/107068510> | 2026-08-23 | 2026-11-15 | B2 |
| S207 | Nationals WA welcome new State Director, Danielle Green | The Nationals WA | <https://www.nationalswa.com/nationals-wa-welcome-new-state-director-danielle-green/> | 2025-12 | 2026-11-15 | B2 |
| S208 | Executive Committee (Jason Skinner, Chairman) | The 500 Club | <https://www.the500club.com.au/about/executive-committee/> | current page | 2026-11-15 | B2 |
| S209 | Our Team (Aaron Morey, Chief Executive Officer) and media release 27 Oct 2026 | Chamber of Minerals and Energy of WA | <https://cmewa.com.au/our-team/> | current page; 2026-10-27 | 2026-11-15 | A2 |
| S210 | Western Australia division page (Nicola Brischetto, WA Executive Director) | Property Council of Australia | <https://www.propertycouncil.com.au/advocacy/our-divisions/western-australia> | current page | 2026-11-15 | A2 |
| S211 | About - UDIA WA Team (Tanya Steinbeck, Chief Executive Officer) | UDIA WA | <https://www.udiawa.com.au/about/> | current page | 2026-11-15 | A2 |
| S212 | Rob Mandanici elected as new REIWA President | REIWA | <https://reiwa.com.au/news/rob-mandanici-elected-as-new-reiwa-president/> | 2026-10-08 | 2026-11-15 | A2 |
| S213 | Meet the Team (Warren Pearce, Chief Executive Officer) | AMEC | <https://amec.org.au/about-amec/meet-the-team/> | current page | 2026-11-15 | A2 |
| S214 | Our People (Steve McGuire, President) | WAFarmers | <https://wafarmers.org.au/about/our-people/> | current page | 2026-11-15 | A2 |
| S215 | Meet the PGA Team (Digby Stretch, President) | Pastoralists and Graziers Association of WA | <https://pgaofwa.org.au/our-team/> | current page | 2026-11-15 | A2 |
| S216 | Our Staff (Dr Andrew Rowland, Chief Executive Officer since 2012); AGM 21 Oct 2026 | Recfishwest | <https://recfishwest.org.au/about-us/our-staff/> | current page | 2026-11-15 | A2 |
| S217 | Author page: Josiah Trigg, State Director WA (articles to 6 Nov 2026) | Australian Christian Lobby | <https://www.acl.org.au/blog/author/josiah-trigg/> | current page | 2026-11-15 | B2 |
| S218 | Carine Electorate Profile (2025) - local governments: City of Stirling; City of Joondalup | Parliament of Western Australia (Parliamentary Library) | <https://www.parliament.wa.gov.au/WebCMS/webcms.nsf/content/parliamentary-library-electorate-profiles-2025-carine-2025> | 2025 | 2026-11-15 | A1 |
| S219 | Applying for a grant (eligibility, limits, auspicing, timing) | Lotterywest | <https://www.lotterywest.wa.gov.au/grants/applying-for-a-grant> | current page | 2026-11-15 | A1 |
| S221 | How to incorporate an association (name, model rules, AssociationsOnline, certificate) | Consumer Protection WA (Department of Local Government, Industry Regulation and Safety) | <https://www.consumerprotection.wa.gov.au/how-incorporate-association> | current page (page stamped last updated 25 November 2024) | 2026-11-15 | A1 |
| S222 | What is an incorporated association (eligibility: at least 6 voting members; not-for-profit; eligible purposes including political and community purposes) | Consumer Protection WA (Department of Local Government, Industry Regulation and Safety) | <https://www.consumerprotection.wa.gov.au/what-incorporated-association> | current page (page stamped last updated 25 February 2025) | 2026-11-15 | A1 |
| S223 | Deductible gift recipient endorsement (overview) and Apply for DGR endorsement | Australian Taxation Office | <https://www.ato.gov.au/businesses-and-organisations/not-for-profit-organisations/getting-started/getting-endorsed-for-tax-concessions-or-as-a-dgr/is-my-organisation-eligible-for-dgr-endorsement/apply-for-dgr-endorsement> | overview last updated 4 July 2025; apply page last updated 9 July 2025 | 2026-11-16 | A1 |
| S224 | Sport and recreation funding (Community Sporting and Recreation Facilities Fund landing page) | Department of Local Government, Sport and Cultural Industries (WA) | <https://www.dlgsc.wa.gov.au/funding/sport-and-recreation-funding> | current page | 2026-11-15 | A2 |
| S225 | CSRFF guidelines (eligibility: local government or incorporated NFP under the Associations Incorporation Act 2015; ABN; public access) | Department of Local Government, Sport and Cultural Industries (WA) | <https://www.dlgsc.wa.gov.au/funding/sport-and-recreation-funding/community-sporting-and-recreation-facilities-fund/csrff-guidelines> | current page (2025-2026 program year referenced on the page as located) | 2026-11-15 | A2 |
| S226 | Community Grants Program (streams, 2026/27 dates, eligibility, political-activity exclusion, incorporation and insurance support) | City of Stirling | <https://www.stirling.wa.gov.au/community-support/community-grants-program> | current page (2026/27 program year) | 2026-11-15 | A1 |
| S227 | Community grants and funding (Community Grants, Activation Grants, Event Sponsorships and related streams; EOI process) | City of Swan | <https://www.swan.wa.gov.au/services-and-community/community-support/community-grants-and-funding> | current page | 2026-11-16 | A2 |
| S228 | Youth and community grants (Community Grants program; Youth grants) | City of Fremantle | <https://www.fremantle.wa.gov.au/services-and-support/grants-and-sponsorships/youth-and-community-grants/> | current page (2026-27 rounds listed) | 2026-11-16 | A2 |
| S229 | Community Funding Program (incorporated community groups; small and large grants) | City of Joondalup | <https://www.joondalup.wa.gov.au/community-and-spaces/grants-and-sponsorship/community-development-funding-program> | current page (2026-27 Round 1 dates listed) | 2026-11-15 | A2 |
| S230 | Public libraries list (Wanneroo, Clarkson, Dordaak Kepup Landsdale, Girrawheen, Yanchep/Two Rocks) | City of Wanneroo | <https://www.wanneroo.wa.gov.au/libraries> | current | 2026-11-15 | A1 |
| S231 | Our Team | UnionsWA | <https://www.unionswa.com.au/about-us/our-team/> | n.d. | 2026-11-16 | B2 |
| S232 | Authorising electoral communications (updated 13 October 2026) | Australian Electoral Commission | <https://www.aec.gov.au/About_AEC/Publications/Backgrounders/authorisation.htm> | 2026-10-13 | 2026-11-16 | A1 |
| S233 | Transitional Rules for funding and disclosure (threshold $17,300 to 31 Dec 2026; $5,000 from 1 Jan 2027) | Australian Electoral Commission | <https://aec.gov.au/FADTransitionalRules/> | current page (rules in operation from 1 July 2026) | 2026-11-16 | A1 |
| S234 | Third-Party Campaigners (definition; $500 expenditure; gifts over $2,900; 2026-27 by-election cap $42,100) | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/third-party-campaigners> | current page | 2026-11-16 | A1 |
| S235 | Small business (Privacy Act coverage; $3 million turnover; opt-in; best practice) | Office of the Australian Information Commissioner | <https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business> | current page | 2026-11-16 | A1 |
| S236 | 2026 Bushfire Management Roundtable - Summary Report (23 March 2026) | WALGA | <https://walga.asn.au/getmedia/0d2828ab-9b05-4b64-a671-2fa7a1f78662/WALGA-Bushfire-Management-Roundtable-Summary-Report-2026.pdf> | 2026-03-23 | 2026-11-16 | A2 |
| S237 | Progress of Bills: Local Government Amendment and Repeal Bill 2026 (Bill No. 79; status Legislative Assembly Second Reading; dated stages 14 Oct 2026) | Parliament of Western Australia | <https://www.parliament.wa.gov.au/parliament/bills.nsf/BillProgressPopup?openForm&ParentUNID=E81644397F6C8E6C48258E8F002490F8> | 2026-10-14 (introduced; first and second reading) | 2026-11-16 | A1 |
| S238 | ATP 2-01.3, Intelligence Preparation of the Operational Environment (PMESII-PT / civil considerations; published with basic including Change 3) | United States Army (Army Publishing Directorate) | <https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN43736-ATP_2-01.3-003-WEB-7.pdf> | 2019-03-01 (incorporating Change 3, 2025-05-15) | 2026-11-16 | A1 |
| S239 | ATP 3-57.30, Civil Network Development and Engagement (published with basic including Change 1) | United States Army (Army Publishing Directorate) | <https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN44419-ATP_3-57.30-001-WEB-2.pdf> | 2023-02-06 (incorporating Change 1, 2025-07-30) | 2026-11-16 | A1 |
| S240 | A Tradecraft Primer: Structured Analytic Techniques | Central Intelligence Agency (Center for the Study of Intelligence) | <https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf> | 2009-04 | 2026-11-16 | A2 |
| S241 | Structured Analytic Techniques for Intelligence Analysis, 3rd ed. | CQ Press, an imprint of SAGE Publications | <https://us2.sagepub.com/en-us/nam/structured-analytic-techniques-for-intelligence-analysis/book255432> | 2020 (3rd ed.; SAGE catalogue lists December 2019) | 2026-11-16 | B2 |
| S242 | ASGS Edition 3 Local Government Areas 2024 digital boundary files | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/standards/australian-statistical-geography-standard-asgs/edition-3-july-2021-june-2026/access-and-downloads/digital-boundary-files> | 2024 (ASGS Edition 3, July 2021-June 2026) | 2026-11-16 | A1 |
| S243 | Working with Children Check (official pages; who needs a WWC Check under the Working with Children (Screening) Act 2004) | Department of Communities (Government of Western Australia) | <https://www.wa.gov.au/organisation/department-of-communities/working-children-check> | current page (last updated 22 September 2026) | 2026-11-22 | A1 |
| S244 | Census 2021 General Community Profile DataPack, Local Government Areas for WA, tables G23 (Voluntary work for an organisation or group) and G54 (Industry of employment) | Australian Bureau of Statistics | <https://www.abs.gov.au/census/find-census-data/datapacks/download/2021_GCP_LGA_for_WA_short-header.zip> | 2022 | 2026-11-23 | A1 |
| S245 | Fishing Futures WA: Demersal fishing rules and reforms | Department of Primary Industries and Regional Development | <https://www.dpird.wa.gov.au/environment-and-sustainability/sustainable-fisheries/demersal-scalefish-resources/> | current page | 2026-11-23 | A1 |
| S246 | Volunteer numbers decline in specialist groups Rotary, Lions (29 Jan 2026) | ABC News | <https://www.abc.net.au/news/2026-01-29/volunteer-numbers-decline-specialist-groups-rotary-lions/106267256> | 2026-01-29 | 2026-11-23 | B2 |
| S247 | Sub-Branch Signal, October 2026 | RSL WA | <https://www.rslwa.org.au/article/sub-branch-signal-october-2026> | 2026-10 | 2026-11-23 | B2 |
| S248 | Sub-Branch Signal, September 2025 | RSL WA | <https://www.rslwa.org.au/article/sub-branch-signal-september-2025> | 2025-09 | 2026-11-23 | B2 |
| S249 | 2026 March local government extraordinary elections | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/2026-march-local-government-extraordinary-elections> | 2026 | 2026-11-23 | A1 |
| S250 | 2026 extraordinary election notice, 18 Feb 2026 | City of Nedlands | <https://www.nedlands.wa.gov.au/publicnotices/2026-extraordinary-election-notice/333> | 2026-02-18 | 2026-11-23 | A1 |
| S251 | Results of election, 26 March 2026 extraordinary elections | Shire of Peppermint Grove | <https://www.peppermintgrove.wa.gov.au/Profiles/sopg/Assets/ClientData/26_March_2026_Extraordinary_Elections_-_Results_of_Election_-_Shire_of_Peppermint_Grove.pdf> | 2026-03-26 | 2026-11-23 | A1 |
| S252 | Help shape the future of arts and culture in Perth (Culture and Arts Advisory Group EOI, 11 May 2026) | City of Perth | <https://www.perth.wa.gov.au/news-and-updates/all-news/help-shape-the-future-of-arts-and-culture-in-perth> | 2026-05-11 | 2026-11-23 | A1 |
| S253 | Applecross residents / Melville electors' meeting (13 Feb 2026) | PerthNow | <https://www.perthnow.com.au/wa/perth/south/melville/applecross-residents-claim-high-density-development-will-turn-canning-highway-into-carpark-c-21525385> | 2026-02-13 | 2026-11-23 | B3 |
| S254 | Seven West Media to retire Community Newspaper Group brand (25 Jun 2021) | PerthNow | <https://www.perthnow.com.au/wa/perth/seven-west-media-to-retire-community-newspaper-group-brand-relaunching-as-free-perthnow-newspapers-ng-b881912202z> | 2021-06-25 | 2026-11-23 | B3 |
| S255 | About | POST Newspapers | <https://postnewspapers.com.au/about/> | current page | 2026-11-23 | B2 |
| S256 | FAQ | Echo News | <https://echonewspaper.com.au/faq/> | current page | 2026-11-23 | B2 |
| S257 | Home page | The Herald (Fremantle) | <https://www.fremantleherald.com/> | current page | 2026-11-23 | B2 |
| S258 | About | Yanchep News Online | <https://www.yanchepnewsonline.com.au/about/> | current page | 2026-11-23 | B2 |
| S259 | First Nations Deaths in Custody Watch Committee (organisation site) | First Nations Deaths in Custody Watch Committee | <https://www.deathsincustody.org.au/> | current page | 2026-11-23 | B2 |
| S260 | 2026 Secret Harbour By-election Results | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/2026-secret-harbour-election-results> | 2026-09 | 2026-11-23 | A1 |
| S261 | Trade union membership, August 2024 | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/trade-union-membership/latest-release> | 2024-12-09 | 2026-11-23 | A1 |
| S262 | Why Join? Why Stay? Instrumentality, Beliefs, Satisfaction and Individual Decisions on Union Membership, The Economic and Labour Relations Review 9(1) | The Economic and Labour Relations Review (Cambridge University Press) | <https://doi.org/10.1177/103530469800900106> | 1998 | 2026-11-23 | B2 |
| S263 | General Social Survey: Summary Results, Australia, 2025 | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/people/people-and-communities/general-social-survey-summary-results-australia/latest-release> | 2026-05-06 | 2026-11-23 | A1 |
| S264 | Counts of Australian Businesses, including Entries and Exits, July 2021 – June 2025, Data cube 10 (businesses by LGA by industry division by employment size, June 2023–2025) | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/economy/business-indicators/counts-australian-businesses-including-entries-and-exits/jul2021-jun2025/8165DC10.xlsx> | 2025-12-16 | 2026-11-23 | A1 |
| S265 | 2026 Occupation Shortage List: Key Findings Report (October 2026) and 2026 Unit Group Shortage List (4-digit ANZSCO) | Jobs and Skills Australia | <https://www.jobsandskills.gov.au/sites/default/files/2026-10/2026_osl_key_findings_report.pdf> | 2026-10 | 2026-11-23 | A1 |
| S266 | Counts of Australian Businesses, including Entries and Exits, July 2022 – June 2026, Data cube 1 (Australia, states and territories) | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/economy/business-indicators/counts-australian-businesses-including-entries-and-exits/jul2022-jun2026/8165DC01.xlsx> | 2026-08-18 | 2026-11-23 | A1 |
| S267 | WA Workforce Strategy 2026–2030 | Department of Training and Workforce Development (WA) | <https://www.wa.gov.au/system/files/2026-11/dtwd-wa-workforce-strategy-2026-2030.pdf> | 2026-11 | 2026-11-23 | A1 |
| S268 | WA Workforce Strategy 2026–2030: overview | Department of Training and Workforce Development (WA) | <https://www.wa.gov.au/system/files/2026-11/dtwd-wa-workforce-strategy-2026-2030-overview.pdf> | 2026-11 | 2026-11-23 | A2 |
| S269 | Albanese and Cook Governments select site of the Henderson Defence Precinct (media release, 24 Aug 2026) | Minister for Defence Industry (Australian Government) | <https://www.minister.defence.gov.au/media-releases/2026-08-24/albanese-cook-governments-select-site-henderson-defence-precinct> | 2026-08-24 | 2026-11-23 | A1 |
| S270 | Henderson Defence Precinct | Department of Defence | <https://www.defence.gov.au/business-industry/industry-capability-programs/continuous-naval-shipbuilding-sustainment-enterprise/henderson-defence-precinct> | current page | 2026-11-23 | A1 |
| S271 | Defence industry and AUKUS opportunities (guide) | Small Business Development Corporation (WA) | <https://www.smallbusiness.wa.gov.au/templates-tools-guides/guides/defence-industry-AUKUS-opportunities> | current page | 2026-11-23 | A1 |
| S272 | AUKUS and Kwinana | City of Kwinana | <https://www.kwinana.wa.gov.au/business-and-development/economic-data/aukus-and-kwinana> | undated | 2026-11-23 | A2 |
| S273 | The Heart of WA's Defence Industry | City of Cockburn | <https://www.cockburn.wa.gov.au/Business-and-Investment/Blue-Economy-and-Defence/The-Heart-of-WA-s-Defence-Industry> | undated | 2026-11-23 | A2 |
| S274 | Counts of Australian Businesses, including Entries and Exits (series landing page) | Australian Bureau of Statistics | <https://www.abs.gov.au/statistics/economy/business-indicators/counts-australian-businesses-including-entries-and-exits> | current page | 2026-11-23 | A1 |
| S275 | Insurance costs blamed for closure of Perth bar Badlands | Insurance Business (trade media) | <https://www.insurancebusinessmag.com/au/news/breaking-news/insurance-costs-blamed-for-closure-of-perth-bar-badlands-453275.aspx> | 2023-07-20 | 2026-11-23 | C3 |
| S276 | WAM welcomes live music commitments in the Night-Time Economy Strategy (9 Oct 2026) | West Australian Music (peak body) | <https://wam.org.au/2026/10/09/west-australian-music-wam-welcomes-live-music-commitments-in-the-night-time-economy-strategy/> | 2026-10-09 | 2026-11-23 | B3 |
| S277 | Youth music spaces under threat as Y-HQ Leederville, HyperFest face obstacles | ABC News | <https://www.abc.net.au/news/2026-11-13/hyperfest-youth-hq-perth-young-live-music-audience-festivals/107349954> | 2026-11-13 | 2026-11-23 | B2 |
| S278 | Occasional liquor licence lodgement guide | Racing, Gaming and Liquor (WA) | <https://www.wa.gov.au/organisation/racing-gaming-and-liquor/occasional-liquor-licence-lodgement-guide> | 2026-06-26 | 2026-11-23 | A1 |
| S279 | Associated entities (guide; updated 24 Jun 2026) | Australian Electoral Commission | <https://www.aec.gov.au/Parties_and_Representatives/financial_disclosure/guides/associated-entities/> | 2026-06-24 | 2026-11-23 | A1 |
| S280 | Submitting a Return | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/candidates-and-parties/returns-and-reports/submitting-return> | current page | 2026-11-23 | A1 |
| S281 | Political conviction discrimination information | Equal Opportunity Commission (WA) | <https://www.wa.gov.au/government/publications/political-conviction-discrimination-information> | 2025-12-15 | 2026-11-23 | A1 |
| S282 | Protection from discrimination at work | Fair Work Ombudsman | <https://www.fairwork.gov.au/employment-conditions/protections-at-work/protection-from-discrimination-at-work> | current page | 2026-11-23 | A1 |
| S283 | Electronic gaming machines policy | Gaming and Wagering Commission (WA) | <https://www.wa.gov.au/government/publications/electronic-gaming-machines-policy> | 2026-06-18 | 2026-11-23 | A1 |
| S284 | Register a managed investment scheme | Australian Securities and Investments Commission | <https://www.asic.gov.au/for-finance-professionals/fund-operators/register-a-managed-investment-scheme> | current page | 2026-11-23 | A1 |
| S285 | Crowd-sourced funding | Australian Securities and Investments Commission | <https://www.asic.gov.au/regulatory-resources/financial-services/crowd-sourced-funding> | current page | 2026-11-23 | A1 |
| S286 | Check if you need an AFS licence | Australian Securities and Investments Commission | <https://www.asic.gov.au/for-finance-professionals/afs-licensees/check-if-you-need-an-afs-licence> | current page | 2026-11-23 | A1 |
| S287 | Register a co-operative | Consumer Protection (WA) | <https://www.consumerprotection.wa.gov.au/register-co-operative> | current page | 2026-11-23 | A1 |
| S288 | Business structures | business.gov.au (Australian Government) | <https://business.gov.au/planning/business-structures-and-types/business-structures> | current page | 2026-11-23 | A1 |
| S289 | Industry Capability Network WA (ICN Gateway) | Chamber of Commerce and Industry of WA | <https://cciwa.com/business-services/industry-capability-network-wa/> | current page | 2026-11-23 | B2 |
| S290 | Tenders WA (portal) | Government of Western Australia | <https://www.tenders.wa.gov.au/watenders/index.do> | current page | 2026-11-23 | A1 |
| S291 | Music licences | APRA AMCOS | <https://www.apraamcos.com.au/music-licences> | current page | 2026-11-23 | B2 |
| S292 | Do I need to be a registered building contractor? | Building and Energy (WA) | <https://www.wa.gov.au/government/publications/do-i-need-be-registered-building-contractor> | 2026-11-17 | 2026-11-23 | A1 |
| S293 | Security licence: application requirements | Western Australia Police Force | <https://www.wa.gov.au/organisation/western-australia-police-force/security-licence-application-requirements> | 2026-06-16 | 2026-11-23 | A1 |
| S294 | Apply for an electrical contractor's licence | Government of Western Australia (Building and Energy) | <https://www.wa.gov.au/government/multi-step-guides/electrical-contractor-and-house-electrical-installing-work-licence/apply-electrical-contractors-licence> | current page | 2026-11-23 | A1 |
| S295 | Australian Apprenticeships Incentive System – Employer Incentives | business.gov.au (Australian Government) | <https://business.gov.au/grants-and-programs/apprenticeship-wage-subsidies-and-hiring-incentives> | current page | 2026-11-23 | A1 |
| S296 | Volunteer Grants | Department of Social Services | <https://www.dss.gov.au/volunteering-initiatives/volunteer-grants> | current page | 2026-11-23 | A1 |
| S297 | 2025–26 Volunteer Grants Round | Community Grants Hub | <https://www.communitygrants.gov.au/news/2025-26-volunteer-grants-round> | 2026-07-30 | 2026-11-23 | A1 |
| S298 | Stronger Communities Programme Round 10 | business.gov.au (Australian Government) | <https://business.gov.au/grants-and-programs/stronger-communities-programme-round-10> | 2026-09-30 | 2026-11-23 | A1 |
| S299 | Commemorative grants to honour Australian veterans (Saluting Their Service) | Department of Veterans' Affairs (Anzac Portal) | <https://anzacportal.dva.gov.au/commemoration/community-grants> | current page | 2026-11-23 | A1 |
| S300 | Arts Projects for Organisations | Creative Australia | <https://creative.gov.au/investment-and-development/arts-projects-organisations> | 2026-09-01 | 2026-11-23 | A1 |
| S301 | Community Heritage Grants | National Library of Australia | <https://www.library.gov.au/services/grants/community-heritage-grants> | 2026-03-03 | 2026-11-23 | A1 |
| S302 | Funding (program list) | Department of Creative Industries, Tourism and Sport (WA) | <https://www.cits.wa.gov.au/funding> | current page | 2026-11-23 | A1 |
| S303 | Creative Projects for Organisations | Department of Creative Industries, Tourism and Sport (WA) | <https://cits.wa.gov.au/funding/creative-industries-funding/creative-projects-organisations> | 2026-07-28 | 2026-11-23 | A1 |
| S304 | Apply for up to $5,000 (Healthy Communities Program) | Healthway | <https://healthway.wa.gov.au/our-funding/healthy-communities-program/apply-for-up-to-5000> | current page | 2026-11-23 | A1 |
| S305 | Community Grants Program | Office of Multicultural Interests (WA) | <https://www.omi.wa.gov.au/funding/community-grants-program> | 2025-07-18 | 2026-11-23 | A1 |
| S306 | Applications now open for WA heritage conservation grants (15 Sep 2026) | Government of Western Australia | <https://www.wa.gov.au/government/announcements/applications-now-open-wa-heritage-conservation-grants> | 2026-09-15 | 2026-11-23 | A1 |
| S307 | Community Initiatives Grant Program | Road Safety Commission (WA) | <https://www.wa.gov.au/organisation/road-safety-commission/community-initiatives-grant-program> | 2026-10-22 | 2026-11-23 | A1 |
| S308 | Community Stewardship Grants (State NRM) | Department of Primary Industries and Regional Development (WA) | <https://www.dpird.wa.gov.au/CSG> | current page | 2026-11-23 | A1 |
| S309 | Department of Communities grants programs directory | Department of Communities (WA) | <https://www.wa.gov.au/organisation/department-of-communities/community-grants-directory> | 2026-11-10 | 2026-11-23 | A1 |
| S310 | Volunteer grants | Department of Communities (WA) | <https://www.wa.gov.au/organisation/department-of-communities/volunteer-grants> | 2026-09-24 | 2026-11-23 | A1 |
| S311 | New round of community grants to drive waste reduction (media statement, 8 Jul 2026) | Government of Western Australia | <https://www.wa.gov.au/government/media-statements/Cook%20Labor%20Government/New-round-of-community-grants-to-drive-waste-reduction--20260708> | 2026-07-08 | 2026-11-23 | A1 |
| S312 | Coastwest grants | Government of Western Australia | <https://www.wa.gov.au/government/document-collections/coastwest-grants> | 2026-07-09 | 2026-11-23 | A1 |
| S313 | Gaming Community Trust | Racing, Gaming and Liquor (WA) | <https://www.wa.gov.au/organisation/racing-gaming-and-liquor/gaming-community-trust> | 2026-06-19 | 2026-11-23 | A1 |
| S314 | Apply (Lotterywest and Healthway) | Community Impact Hub | <https://communityimpacthub.wa.gov.au/apply/> | current page | 2026-11-23 | A1 |
| S315 | Assessing your application | Lotterywest | <https://www.lotterywest.wa.gov.au/grants/assessing-your-application> | current page | 2026-11-23 | A1 |
| S316 | Community Grants Category 1: Level 1 and Level 2 | City of Gosnells | <https://www.gosnells.wa.gov.au/Lifestyle/Get_involved/Community_Funding_Program/Community-Grants-Level-1-and-Level-2> | current page | 2026-11-23 | A2 |
| S317 | Sponsorship and grants | City of Perth | <https://www.perth.wa.gov.au/community/sponsorship-and-grants> | current page | 2026-11-23 | A1 |
| S318 | Community Funding | Town of Cambridge | <https://www.cambridge.wa.gov.au/Community/Get-Involved/Community-Funding> | undated | 2026-11-23 | A2 |
| S319 | External funding opportunities | City of Kalamunda | <https://www.kalamunda.wa.gov.au/community/funding-grants/external-funding-opportunities> | current page | 2026-11-23 | A2 |
| S320 | 2026 IMPACT Philanthropy Application Program guidelines | Perpetual | <https://www.perpetual.com.au/4a76cb/globalassets/_au-site-media/01-documents/03-wealth-management/impact/2026/2026-ipap-guidelines.pdf> | 2025 | 2026-11-23 | B1 |
| S321 | Can we apply? | The Ian Potter Foundation | <https://www.ianpotter.org.au/can-we-apply> | current page | 2026-11-23 | B1 |
| S322 | Grant funding | Telethon Trust | <https://www.telethon7.com/grant-funding> | current page | 2026-11-23 | B1 |
| S323 | Clubs | Australian Sports Foundation | <https://asf.org.au/clubs> | current page | 2026-11-23 | B1 |
| S324 | Australian Cultural Fund | Creative Australia | <https://creative.gov.au/partnerships-philanthropy/australian-cultural-fund> | current page | 2026-11-23 | A1 |
| S325 | Community Grants program | Bunnings | <https://www.bunnings.com.au/campaign/community-grants-program> | current page | 2026-11-23 | B1 |
| S326 | Community grants (Community Bank branch programs) | Bendigo Bank | <https://www.bendigobank.com.au/community/foundation/community-grants> | current page | 2026-11-23 | B1 |
| S327 | Sponsorships 2026 (SmartyGrants portal) | Community Bank Forrestfield | <https://communitybankforrestfield.smartygrants.com.au/sponsorships2026> | 2026 | 2026-11-23 | B2 |
| S328 | Record number of WA communities share in Synergy grants (media statement, 2 Oct 2026) | Government of Western Australia | <https://www.wa.gov.au/government/media-statements/Cook%20Labor%20Government/Record-number-of-WA-communities-share-in-Synergy-grants--20261002> | 2026-10-02 | 2026-11-23 | A1 |
| S329 | Funding | Foundation for Rural and Regional Renewal | <https://frrr.org.au/funding/> | current page | 2026-11-23 | B1 |
| S330 | Funding and Disclosure Update – Dollar Value Amount Updates 2026-27 (1 Jul 2026) | Western Australian Electoral Commission | <https://www.elections.wa.gov.au/about-us/media/whats-new/2598> | 2026-07-01 | 2026-11-23 | A1 |
| S331 | Community Sporting and Recreation Facilities Fund | Department of Creative Industries, Tourism and Sport (WA) | <https://www.cits.wa.gov.au/funding/sport-and-recreation-funding/community-sporting-and-recreation-facilities-fund> | 2026-11-23 | 2026-11-23 | A1 |

<!-- E7-LIST END -->

