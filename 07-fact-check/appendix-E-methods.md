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

A section may carry mixed confidence. For example, Secret Harbour percentages, turnout and the 9 September 2026 declaration are treated as holding on [S005], while the vote counts remain unverified and Medium or Low (OQ-01).

**Source-log fields.** Each row in `sources/source-log.csv` carries: `id`, `title`, `publisher`, `url`, `date_published`, `date_accessed`, `reliability`, `credibility`, `used_in`, `added_by` and `notes`.

**S-number rules.** S-numbers are assigned centrally in one master source log. The log for this edition runs S001–S243.

Duplicates are flagged rather than deleted: S220 is marked "DUPLICATE of S169 — do not cite; use [S169]"; S168 is the same ACNC dataset as S063 and either may be cited. Provisional IDs (for example P01-nn, P04-nn, P06-nn) are replaced by master S-IDs before publication. Citations in the study use only logged `[Snnn]` IDs; [S220] is not cited as a source.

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
- **Top-five scoring (CR-007 challenge review).** SH-01 to SH-05 are retained as the published top five. SH-06 is kept as a December 2026 time-critical companion, to be done regardless of rank. The published formula weights Impact ×3 (Score = 3×I + F + T + C + R). That weighting is sensitive: with equal weights, SH-06 ranks first; with Impact ×2, it ties for first. Impact ×3 is retained, and the sensitivity is disclosed in Section 8.9.
- **G12 volunteering rate (CR-005, CR-007).** The G12 rate for ages 25–34 remains a 39-LGA figure, not a 29-council re-derivation, and must not be quoted as a 29-council fact. G6 and G14 are confirmed on [S236]. The withdrawn 39-LGA ACNC counts are not restored as study-area figures (OQ-16).
- **Office-holder "as at" dates (assembly re-check; `2123550`).** Section 6 office-holder tables and 6.11 state "as at 15 Nov 2026 (verified, CR-002)". The officers were not re-verified on 16 November 2026, so a later 16 November label was not adopted.

## E.6 Limitations and open questions

Open, monitoring and resolved questions are recorded in Appendix I (`07-fact-check/appendix-I-open-questions.md`). This appendix does not restate that register.

The High-impact open items at issue of this appendix are: OQ-01 (Secret Harbour by-election vote counts), OQ-13 (the G12 25–34 volunteering rate, still a 39-LGA figure), OQ-16 (deferred 29-council ACNC counts) and OQ-28 (Section 7.12 statutory funding totals, labelled as October extracts). The High-impact monitoring item is OQ-20 (later stages of Bill No. 79, [S237]).

Remaining method limitations include items still flagged Low or unverified in the cleared sections, area-based (not elector-weighted) district-to-LGA overlaps (OQ-03), and source-log housekeeping still open in Appendix I (including OQ-31 and the S041 dated-page recites, OQ-32).

This issue of Appendix E resolves OQ-61 in that register. OQ-19 (further figures) is unchanged.

## E.7 Source list

The published sources for this edition are S001–S243 as recorded in the master source log (`sources/source-log.csv`), except S020 and S021, which are withdrawn and are not cited. Those two rows are kept in the log and are not renumbered. A `notes` field records the withdrawal and other log housekeeping.

Titles used in the published edition omit any edition history of this study. Titles of other works that use an edition number of their own are unchanged: for example *Structured Analytic Techniques for Intelligence Analysis*, 3rd ed. [S241], and the ABS ASGS Edition 3 boundary files [S242] and Commonwealth Electoral Divisions [S174]. S016 is a media report replaced by [S015].

Internal compilations and files without a public web address cannot, on their own, establish a claim (see E.2). S220 is a duplicate of S169 and is not cited; S168 is the same ACNC dataset as S063.
