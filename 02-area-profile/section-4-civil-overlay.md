# Greater Perth Civic Area Study and Engagement Plan
## Section 4: Civil considerations overlay
**Version 1.2-draft-PERTH-02-2026-11-15** · PERTH-02 Area Profile Analyst · as at Sunday 15 November 2026 (AWST, UTC+8) · Classic Formal

**Conventions.** Citations are to the master log `sources/source-log.csv`. Facts and assessments are labelled. Reader confidence: High / Medium / Low. Key Question tags (KQ1–KQ9) appear on every finding. Scope: the 29 WALGA metropolitan local governments [S001] in the six approved sub-regions (see Section 3). No LGA is split; Serpentine-Jarrahdale, Peel and the outer shires are out of scope. Working files: `02-area-profile/data/section4-osm-venues-by-lga.csv`, `overpass-query.ql` and `overpass-counts-raw.txt`.

---

## 4.1 Venues
**Method (fact).** A single combined OpenStreetMap Overpass query was run on 15 Nov 2026 over the 29 LGA boundaries (OSM admin_level 6 within WA; each matched exactly once) [S167]. Categories and tags:
- Worship: `amenity=place_of_worship`
- Halls: `amenity=community_centre`
- Libraries: `amenity=library`
- Council: `amenity=townhall`
- Fire/SES: `amenity=fire_station` or `emergency=ses_station`
- Clubs: any `club=*` or `amenity=social_centre`
- Sport: `leisure=sports_centre`
- Ovals: `leisure=pitch` with sport = Australian football or cricket

Counts are mapped features (nodes plus ways), so a site drawn twice can be counted twice. "Ovals" counts **pitch features, not grounds**: one reserve can hold several pitches. These are new definitions and are **not comparable** with Ed4/Edition 1 Table 4.1. **The old 39-LGA counts (1,196 venues) are withdrawn**, not carried forward [S021].

Table 4.1 OSM-mapped community venues by sub-region, 15 Nov 2026 [S167]; ERP 2025 [S002]

| Sub-region | Worship | Halls | Libraries | Council | Fire/SES | Clubs | Sport centres | AFL/cricket pitches | Total | Per 10k residents | Total excl. pitches per 10k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Inner Perth / CBD | 58 | 20 | 11 | 2 | 4 | 15 | 19 | 63 | 192 | 10.1 | 6.8 |
| 2 Western suburbs | 22 | 6 | 7 | 3 | 2 | 9 | 14 | 47 | 110 | 11.8 | 6.8 |
| 3 Northern suburbs | 71 | 37 | 20 | 4 | 7 | 16 | 34 | 228 | 417 | 6.2 | 2.8 |
| 4 Eastern suburbs and Hills | 80 | 23 | 18 | 9 | 24 | 27 | 34 | 149 | 364 | 8.3 | 4.9 |
| 5 South-eastern suburbs | 62 | 34 | 12 | 2 | 11 | 15 | 21 | 82 | 239 | 6.5 | 4.3 |
| 6 Fremantle and southern coast | 65 | 40 | 23 | 4 | 11 | 34 | 51 | 141 | 369 | 7.1 | 4.4 |
| **Study area (29 LGAs)** | **358** | **160** | **91** | **24** | **59** | **116** | **173** | **710** | **1,691** | **7.4** | **4.3** |

**Findings.**
- Fact: the Northern suburbs have the fewest non-pitch venues per resident (2.8 per 10k), below every other sub-region; Wanneroo, the fastest-growing northern council, has 3 mapped libraries [S167][S002]. Assessment: new northern estates are where a new association or room-sharing arrangement fills the clearest gap. Confidence: Medium. KQ3, KQ8.
- Fact: the Eastern suburbs and Hills hold 24 of the 59 mapped fire/SES stations (41%), mostly in Swan (12) and Mundaring (8) [S167]. The brigade shed is a civic hub there. Confidence: Medium. KQ3, KQ8.
- Fact: places of worship are the most common non-pitch venue type in every sub-region except the Western suburbs, where pitches and sport centres dominate. The South-eastern suburbs have 62 worship sites for 366,506 people [S167][S002]. Confidence: Medium. KQ6, KQ8.
- Implausibly low OSM counts in some councils show mapping gaps, not a real absence: Rockingham 6 worship sites, Kwinana 2 worship sites, and Wanneroo 3 libraries [S167]. The City of Wanneroo's own list names five public libraries (Wanneroo, Clarkson, Dordaak Kepup in Landsdale, Girrawheen, and Yanchep/Two Rocks) [S-PROV-PERTH02-01]. Treat OSM totals as a lower bound, especially in the growth councils, and use each council's facilities page as the working list. KQ8.

> **Limitation.** OpenStreetMap is volunteer-mapped and incomplete, especially in new estates. Treat counts as a sample for comparing sub-regions, not an inventory. Council facility registers are the authoritative list. Confidence: Low for any single LGA count, Medium for sub-region comparisons.

**Charities (not regenerated).** No ACNC register extract with locations is on disk. The register is published on data.gov.au (CSV about 15 MB, updated 9 Nov 2026) [S168], but it has no LGA field, and a postcode-to-LGA split for the six sub-regions would need an extra correspondence file. Charity counts are an open item, deferred by the Editor on 15 Nov 2026 because of usage, and may reopen for PERTH-03. **Ed4's 4,004 charities (39-LGA postcodes) is withdrawn and not reused.** KQ3, KQ5, KQ6.

### What this means for organisers
Use Table 4.1 to see where rooms are scarce (Northern, then South-eastern and the Fremantle–Rockingham coast), not to pick a room. The working list is each council's bookable-facilities page. In the Hills, ask brigades about hall use on their terms; in the Northern growth estates, schools, libraries and sports clubhouses are the realistic meeting places.
**Start-here candidates:**
- Facility-hire pages of the City of Wanneroo, City of Joondalup, City of Stirling, City of Rockingham and City of Gosnells.
- Library meeting-room booking pages (Joondalup, Stirling, Melville, Cockburn, Armadale).
- Shire of Mundaring and City of Swan hall-hire pages for Hills halls.

## 4.2 How to read the overlay
- **Worship sites** are the most common non-pitch venue (358) [S167]. Parish halls are often the cheapest rooms, but only on the owner's terms (rule below). KQ6, KQ8.
- **The Hills and fringe** (Mundaring, Swan, Kalamunda, Armadale) rely on brigade sheds and halls [S167]. KQ3.
- **Growth corridors have the fewest rooms per resident** (Northern 2.8 non-pitch venues per 10k) [S167][S002]. Assessment: this is where a new association fills a gap. KQ3, KQ9.
- **Council halls and libraries are neutral ground.** Council facility-hire guidance:
  1. Book through the council's published facility-hire page.
  2. Read its conditions of hire; some restrict political or advocacy use.
  3. Describe the event accurately on the application.
  4. Confirm public-liability insurance and bond requirements before advertising.

  KQ4, KQ7.
- **Charity and church premises rule.** Do not hold partisan events on charity or church premises unless the owner explicitly agrees in writing. Registered charities may advocate on policy but must not promote or oppose a party or candidate [S169]. Never treat a place of worship as a campaign site. KQ4, KQ6, KQ7.

### What this means for organisers
Booking honestly through the published process protects both the group's reputation and the venue owner. Non-partisan civic meetings are acceptable in most council venues, for example a local issue forum, or a candidates' forum with every candidate invited. Partisan events need explicit, written owner consent.
**Start-here candidates:**
- Each council's conditions-of-hire document (all 29; start with the five largest: Stirling, Wanneroo, Swan, Joondalup, Rockingham).
- ACNC guidance on charities, elections and advocacy [S169].
- The parish or congregation office of the relevant faith community (community-only use).

## 4.3 Accessibility and capacity
**Not assessed.** OSM does not reliably record capacity, step-free access or hire terms, and no consolidated council figures were collected this pass. **No capacity or accessibility figure is given here. Do not rely on any figure that is not on the venue's own page.** KQ4, KQ8.

Checklist for every venue:
- Step-free entry and an accessible toilet
- Hearing loop
- Parking and public transport (Transperth / METRONET stations; see §3.6)
- Capacity under the venue's fire certificate
- Public-liability insurance

Street events in the Perth CBD follow City of Perth guidance on marches and rallies [S170], and public-assembly notification follows the Public Order in Streets Act 1984 (WA) [S171]. Both sources are carried from Ed4 and should be re-accessed before publication. KQ4, KQ7.

### What this means for organisers
An inaccessible meeting excludes the older residents and parents with prams who are most likely to come. Check the venue page and phone the booking officer before advertising, and choose venues near stations where possible.
**Start-here candidates:**
- Council facility pages (capacity and access fields, where published).
- Transperth journey planner.
- City of Perth marches-and-rallies guidance [S170]; WA Police public-assembly notification page.

---

### Figures changed for the new scope (summary for PERTH-07)
| Item | Ed4 / 7 Nov draft | Now (15 Nov) |
|---|---|---|
| Venue basis | 1,196 OSM venues, 39 LGAs, five sub-regions (Edition 1 extract) | 1,691 mapped features, 29 LGAs, six sub-regions, new tag definitions [S167]; not comparable |
| Venues per 10k | 4.8 study area; Northern 2.7 | 7.4 overall (4.3 excluding pitches); Northern 6.2 (2.8 excluding pitches) |
| Charity count | 4,004 (39-LGA postcodes) | Withdrawn; open item, deferred by the Editor 15 Nov (usage); may reopen for PERTH-03 |
| Capacity/accessibility | Not assessed | Not assessed (unchanged) |

### Open questions (Section 4)
1. **Open item: ACNC charity counts by sub-region. Deferred by the Editor on 15 Nov 2026 because of usage; may reopen for PERTH-03.** Method if reopened: the ACNC register [S168] plus an ABS postcode-to-LGA correspondence, or address-geocoding of the records (KQ3, KQ5, KQ6).
2. Validate the OSM gaps against council facility registers for Rockingham, Kwinana and Wanneroo (KQ8).
3. Collect published capacities and access features for the 20 most-used council venues (KQ4, KQ8).
4. Re-access S169–S171 (inherited URLs from Ed4) before publication (KQ7).
5. PERTH-08: Table 4.1 can feed a sub-region bar chart; per-LGA data is in `data/section4-osm-venues-by-lga.csv`.

---

## HANDOFF
- **From:** PERTH-02 Area Profile Analyst
- **To:** PERTH-07 Fact-Checker; PERTH-01 Editor/Assembler
- **Version:** Version 1.2-draft-PERTH-02-2026-11-15
- **Status:** Draft, ready for fact-check (Section 4 only). Appendix B follows next on the Editor-confirmed seat list.
- **Delivered:** `02-area-profile/section-4-civil-overlay.md` (4.1–4.3); `data/section4-osm-venues-by-lga.csv`, `data/overpass-query.ql`, `data/overpass-counts-raw.txt`, `data/overpass-meta.json`; 5 new rows in `sources/source-log.csv` (renumbered S167–S171 after a collision with PERTH-05's S022–S166).
- **Key Questions covered:** KQ3, KQ4, KQ5 (charity gap noted), KQ6, KQ7, KQ8, KQ9.
- **Sources used:** S001, S002, S021, plus **new S167–S171, flagged for PERTH-07**: S167 OSM Overpass extract, 15 Nov 2026; S168 ACNC register (data.gov.au, referenced, not processed); S169 ACNC elections and advocacy guidance; S170 City of Perth marches and rallies guidance; S171 Public Order in Streets Act 1984.
- **Confidence:** Medium for sub-region venue comparisons (one reproducible query, volunteer-mapped data); Low for any single-LGA count; capacity and accessibility not assessed.
- **Open questions:** five, listed above. Priorities: checking OSM gaps against council registers. ACNC charity counts are deferred by the Editor (15 Nov, usage) and may reopen for PERTH-03.
- **Legitimate-use test:** Passed. Venue guidance is about lawful, honest booking; the charity and church premises rule is retained; no private individuals are named; no action targets any group.
