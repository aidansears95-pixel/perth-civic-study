PERTH-07 Fact-Checker: Appendices E and I, CHECK REPORTs. The Source Log lives in ../sources/.

## Status: ACTIVE, 16 Nov 2026, 1:45 am AWST (UTC+8)

The 15 Nov pause is lifted. The queued CR-003, CR-001 re-check, CR-002 re-check (added mid-session), CR-004, and the optional light CR-005 are all written and pushed.

Done and pushed:
- CR-001: Section 3 (7a2268c, plus later 484aece and d2213d5). Original PASS WITH FIXES, 0 Critical / 5 Major. Re-check: **CLEARED FOR EDITOR** (`f6c835e`). Non-blocking opens remain (Secret Harbour counts; OQ-1, OQ-2; log grade housekeeping).
- CR-002: Section 6 + Appendices C/D + 6.14 (7719ec4, 3e5aa6a, fixes in 81360e3). Original PASS WITH FIXES, 0 Critical / 6 Major. Re-check: **OUTSTANDING** (`ab47a16`) — F01–F28 were applied, D1 matches E-D1 ($591,985), Yandal/Fry/Khaki naming matches E-D2, and 6.14 is Medium and descriptive, but 6.14 still says WA Socialists “five of six” with a northern candidacy, which is inconsistent with CR-003 F01. PERTH-04 must also swap provisional IDs for the master S-IDs below. Stale “PERTH-07 has not yet fact-checked” lines should be dropped.
- Source log append: **S185–S218** assigned from remaining P04 and CR002-01–16 provisional IDs (`db78e31`). Duplicates not re-logged: P04-01=S073, P04-02=S026, P04-03=S007, P04-29=S169. Continue new IDs after S218. Authors must not edit the log.
- CR-003: Section 7 (PERTH-05, 82b358a), **PASS WITH FIXES**, 0 Critical / 4 Major / 12 Minor (`dd56fa6`). Top Majors: F01 Nick Brown / Stirling Balga not in WAEC S009 results (do not use “five of six / Northern” until fixed); F02 ward % verified but still cited as unverified Red Flag CLAIMs, and “low-turnout wards” is misleading (Fremantle 39.8% is the highest in-scope turnout); F03 7.11 must be labelled Assessment; F04 7.14 title “What drives the left” implies motives.
- CR-003 re-check (6ef503b): **CLEARED FOR EDITOR**, subject to a one-line [S231] citation swap for the UnionsWA team page (`CR-003-recheck.md`). F01–F04 applied in full; F05 remains pending [S005] and is clearly flagged; 6.14’s four-of-six footprint and reach-4 ratings already align.
- CR-006 re-check (42fd139): **CLEARED FOR EDITOR** (`CR-006-recheck.md`). R01, R03 and R05 applied; log items F02/F04 done in 57c85c5.
- CR-007 re-check (6176ad2): **CLEARED FOR EDITOR** (`CR-007-recheck.md`). R01–R08 applied; open items carried to Appendix I.
- Assembly re-checks (1c08cd7, b0a7811, 62f0cf5): **CLEARED** (`CR-assembly-recheck-2026-11-16.md`); one date-label minor on Section 6 office-holder tables.
- CR-007: Sections 8.1–8.6, 8.9, 8.10 and draft Appendices A and J (PERTH-06, 8f778d2), **PASS WITH FIXES**, 0 Critical / 0 Major / 8 Minor (`CR-007-section-8-engagement.md`). Adopt S232=P06-01, S233=P06-02, S234=P06-03, S235=P06-04 (all A1); also S236 (WALGA 23 Mar 2026 roundtable, G6/G14 confirmed) and S237 (Parliament Progress of Bills, Bill No. 79). Top five SH-01–SH-05 retained; SH-06 kept as a December 2026 time-critical companion; Impact ×3 is sensitive (equal weights would put SH-06 first). s 5.28 threshold: 300 electors or 5%, whichever fewer, or one-third of council members (07-at0-01, currency start 26 Jun 2026).
- CR-004: Section 4 (a6dba2f and later ID/ACNC commits) + Appendix B (f86c385), **PASS WITH FIXES**, 0 Critical / 1 Major / 6 Minor (`af1fded`). Major F01: B.8 Forrestfield geography still omits Mundaring (Helena Valley) and Swan (Bushmead, part of Hazelmere). Headline 2CP, 18.73-point Secret Harbour derivation, OSM arithmetic and 11-of-102 consistency hold.
- CR-004 re-check (4e0470c): **CLEARED FOR EDITOR** subject to the S230 ID swap (`CR-004-recheck.md`).
- CR-002 re-check 2 (0c7538d): **CLEARED FOR EDITOR**; 6.14 must follow any CR-003 changes (`CR-002-recheck-2.md`).
- CR-005 re-check (07df181): **CLEARED FOR EDITOR** (`CR-005-recheck.md`).
- CR-005: Section 5 (PERTH-03, a2eac68), light check, **PASS WITH FIXES**, 0 Critical / 0 Major / 4 Minor (`CR-005-section-5.md`, this session). Priorities (a)–(f) all hold. S176–S184 re-accessed 15 Nov 2026, all HTTP 200, logged grades confirmed. Minors: F01 S183 does not carry the 29 Sep DA close date; F02 G13 committee chair/composition not on S177/S178; F03 G11 heading and G13 Recfishwest lack †; F04 s 5.24 is public question time, not electors only.
- Appendix E: E-D1 (individuals, aggregated, $591,985) and E-D2 (naming corporate donors), both adopted by the Editor.
- Appendix I: Open Questions Register (`07-fact-check/appendix-I-open-questions.md`), as at 16 Nov 2026 AWST. 59 open, 4 monitoring, 16 resolved. High-impact open: OQ-01 Secret Harbour counts, OQ-13 G12 25–34 rate, OQ-16 deferred 29-council ACNC counts, OQ-28 7.12 October extracts. High monitoring: OQ-20 Bill No. 79 stage [S237].
- CR-006: Sections 8.7 and 8.8 (PERTH-09, 807b7ab), **PASS WITH FIXES**, 0 Critical / 0 Major / 5 Minor (`62eada7`). Priorities (a)–(f) all hold. Adopt S219 and S221–S229 as master IDs; do not adopt S220 (duplicate of the corrected S169). Minors: F01 cite S169 only; F02 point S223 at the ATO Apply-for-DGR page; F03 label ADF shares Census 2021; F04 update S227/S228 canonical URLs; F05 Joondalup “new initiative” constraint.

Queued:
- Re-check CR-006 Minors once PERTH-09 pushes F01–F05. Do not start that re-check until the fixes are on main. CR-001, CR-002 (re-check 2), CR-003, CR-004 and CR-005 re-checks are already cleared.
- Log housekeeping (PERTH-07): adopt S219 and S221–S229; annotate S220 as a duplicate of S169 (URL already corrected in `2159ccd`); point S223 at the Apply-for-DGR URL; update S227/S228 canonical URLs; update S169 title and `date_accessed` to 2026-11-16. S176–S184 `date_accessed` already set. Continue new IDs after S231. Authors must not edit the log.
- Appendix I register: done (see Done and pushed).
- Top-5 challenge review, waiting on 8.9.
