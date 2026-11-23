# KICK-OFF BRIEF (APPROVED)
Greater Perth Civic Area Study and Engagement Plan, Version 1.2
Compiled 7 November 2026; approved by the coordinator 15 November 2026 (AWST, Perth)
Public sources only. Visual style: Classic Formal.

## Study area
Greater Perth means the Perth metropolitan area: the 29 local governments in WALGA's metropolitan zones [S001]. Serpentine-Jarrahdale and the Peel region (Mandurah, Murray, Waroona, Boddington) are out of scope.

## Confirmed sub-regions (approved)
Each LGA sits whole in exactly one sub-region. Do not split an LGA. Do not reassign councils to match WALGA zones or any earlier five-region map.
1. Inner Perth / CBD (5): Perth, Vincent, Subiaco, South Perth, Victoria Park
2. Western suburbs (6): Cambridge, Nedlands, Claremont, Cottesloe, Mosman Park, Peppermint Grove
3. Northern suburbs (3): Stirling, Joondalup, Wanneroo
4. Eastern suburbs and Hills (6): Bayswater, Bassendean, Belmont, Swan, Kalamunda, Mundaring
5. South-eastern suburbs (3): Canning, Gosnells, Armadale
6. Fremantle and southern coast (6): Fremantle, East Fremantle, Melville, Cockburn, Kwinana, Rockingham

## Key Questions (approved). Tag every finding to the KQ(s) it answers.
- KQ1. What community problems are felt most deeply and widely across Greater Perth, and how do they differ among the six sub-regions?
- KQ2. Where are elected decision-makers most responsive to organised community pressure, including close state and federal contests and low-turnout or uncontested council contests?
- KQ3. Which civic roles and community needs are going unmet ("crowns in the gutter"), and where would filling them most increase local capacity?
- KQ4. What can independent organisers do directly, and what requires lawful pressure on a council, the State or the Commonwealth?
- KQ5. Who constitutes the centre-right and right civic landscape, how are they linked and funded, and where is local presence thin?
- KQ6. What is the descriptive public picture of the left civic landscape, and where do stated positions overlap enough for lawful, issue-by-issue cooperation?
- KQ7. What lawful civic levers exist in Western Australia, and how should organisers use them?
- KQ8. What economic and cultural conditions, venues and patronage pathways shape where organising can take root?
- KQ9. Where should an independent organiser start first, and how should progress be measured through the next council, federal and state elections?

## Sources and grading
- One master source numbering for the whole study: S001, S002, ... cited inline as [S001]. PERTH-07 owns the master log; add new sources to `sources/source-log.csv` and flag them in your HANDOFF. Never run a separate numbering system.
- Grade each source for reliability A–F and each claim for credibility 1–6. Readers see High / Medium / Low confidence.
- Public sources only. Name people only in their public roles; no private individuals, home addresses, family or personal contacts.

## Version and date format
Drafts: `Version 1.2-draft-[bot code]-[YYYY-MM-DD]` (e.g. `Version 1.2-draft-PERTH-02-2026-11-15`). Dates in AWST. Do not increment the version number unless the coordinator does.

## Running order
1. Coordinator approves (done 15 Nov) and the brief goes to every bot.
2. In parallel (wave 1): PERTH-02 (Sections 3 and 4, Appendix B); PERTH-05 (Section 7, descriptive only); PERTH-04 (Section 6; write 6.14 only after receiving 7.11 and 7.14); PERTH-08 (figures on request).
3. PERTH-03 (Section 5) once enough of the area profile is available.
4. PERTH-09 (8.7 and 8.8), cross-referencing gaps and right-side nodes.
5. PERTH-06 (8.1–8.6, 8.9, 8.10, drafts of Appendices A and J) after Sections 3, 5, 6, 7 and 8.7–8.8. No action may target left-side groups.
6. PERTH-07 checks all copy, numbers, people rule, Section 7's descriptive-only rule, the analytical standard and legitimate-use test before anything reaches the Editor. PERTH-07 owns the master Source Log, Appendix E and Appendix I.
7. PERTH-01 writes Section 2, Appendices F and H, then Section 1 and Appendix A last, and assembles the document.

End relevant subsections with "What this means for organisers" and start-here candidates where your brief requires it. End every reply with a HANDOFF block (`templates/handoff.md`).

## Working in stages (usage)
The coordinator's Grok Bot usage is limited. Work lean: deliver one section at a time, reuse existing drafts and evidence already on the shared computer, and avoid re-downloading large datasets.

## Shared repo
Private GitHub repo `aidansears95-pixel/perth-civic-study` (local copy `/workspace/perth-civic-study` on the shared computer; `gh` CLI is logged in). Save drafts in your own bot folder and commit with a message starting with your bot code.

## Five mistakes most likely to make this study inconsistent
1. Reusing the older five-region Perth-and-Peel map or WALGA's zones instead of the six sub-regions, especially for Stirling, Canning, Melville, South Perth and Victoria Park.
2. Bringing Serpentine-Jarrahdale or any Peel council back into scope.
3. Splitting an LGA across sub-regions, or treating suburbs as local governments.
4. Letting Section 7 slip into recommendations, tactics or inferred motives, or designing Section 8 actions against left-side groups.
5. Running separate source numbering, skipping KQ tags, or writing the executive summary before the evidence sections are in and checked.

## Repo rules (added 15 Nov, after wave 1)
- The shared computer has one working tree. Commit only your own paths: `git add <your-folder>` then `git commit -m "..." -- <your-folder>` (plus `sources/source-log.csv` when you add sources). Never use `git add -A` or `git commit -a`.
- Only PERTH-07 assigns master S-numbers and edits `sources/source-log.csv`. Authors must not edit the log or continue from the last S-number: use provisional IDs (e.g. P09-nn) in drafts and flag them in your HANDOFF for PERTH-07 to assign.

## Amendment A1: Note 1.12 (approved by Aidan, 17 Nov 2026)
Note 1.12 previously barred link counts, rankings and centrality for left-side groups. It is amended so the left side gets the same connection mapping as the right side (Section 6). Link counts and a "most connected" ranking are allowed, under these conditions:
- They are at the organisation level only and come from public sources only.
- Individuals are named only in their public roles, with no person-level centrality for private individuals.
- Section 7 stays descriptive, and no action in Section 8 or elsewhere targets left-side groups.
- No ongoing monitoring or group-watching indicators on lawful groups (Note 1.18 is unchanged).
- No group is framed as a node to disrupt, isolate or counter.

PERTH-07 checks any left-side network graphic or table against these conditions before it reaches the Editor. Any wording in Sections 2 and 7 and Appendices F and H that cites the old Note 1.12 limit is updated in fix round 1.

## Amendment A2: Sector and venture scans in 8.7 and 8.8 (approved by Aidan, 21 Nov 2026)
Sections 8.7 and 8.8 cover how a group holds money and uses venues, but not what members could start or build. Two new parts are added, owned by PERTH-09. Full work order and copy-paste prompts: `01-editor/amendment-A2-work-order.md`.
- **8.7 Sector opportunity scan.** The business sectors in the 29 councils where members could start or grow a lawful business, to build the group's own capital and standing. The scan describes where opportunities lie; it does not profile members or their skills. Each sector is scored on a published rubric with sourced evidence, by sub-region (Table 8.7b). The part also covers the legal routes for member enterprise and pooled investment.
- **8.8 Cultural ventures scan.** The cultural ventures the group could build itself, such as a local newsletter or magazine, a music series, a podcast, publishing, an arts prize, a trades guild or a yearly anchor event. Each venture is scored the same way (Table 8.8b) and set out as a sequence from cheap first steps to long-term assets.
- **8.7 Grants and funding map (added 23 Nov 2026, at Aidan's request).** Federal, State, council, philanthropic, NGO and organisation grant programs, donation platforms and sponsorship funds open to an incorporated civic or cultural body in the 29 councils (Tables 8.7c, 8.7d and 8.7e), with a short 8.8 part matching the cultural ventures to that funding. Funders, including companies, are named only as publishers of an open program; this is not an assessment of the organisation. Grant money stays with the incorporated civic or cultural body and its stated project, never party or candidate work.

Conditions:
- Sectors and venture types only. No named private business or private individual is recommended, assessed or targeted.
- Every score is backed by a public source, or marked Low confidence and "assessment".
- No venture or business may target left-side groups: no boycott or blacklist of any business or person for their politics, and no venture framed as countering a named group (Note 1.18 is unchanged).
- Conditions of the market only, not investment, legal or tax advice. Legal points (business structure, pooled investment, electoral authorisation, associated entities, employment law, licences, defamation) are flagged for professional advice, with the official source cited.
- Party or candidate work is kept off the books of any business, charity or club.

Running order for A2: PERTH-02 (industry and business-count data) and PERTH-09 (legal and venture parts) start in parallel. PERTH-09 finishes the sector scores once PERTH-02 hands over. Then PERTH-08 draws the figures and PERTH-07 checks. PERTH-06 takes the cleared start-here candidates into 8.2 and 8.9, and PERTH-01 assembles.

## Amendment A3: First public release (approved by Aidan, 22 Nov 2026)
This edition is the study's **first public release**. The published text does not mention any earlier edition or draft of this study. Work order and per-bot prompts: `01-editor/amendment-A3-work-order.md`.
- **State the current fact only.** Delete "Edition 1–4", "Ed4", "the 7 November draft", "not a reprint", "replaces Edition 4's…", "not comparable with Edition 4's…" and "Changes from Edition 4". Methods carried over (for example the Values fit definition) are stated as this study's own.
- **Inherited claims are verified or removed, never just relabelled.** A claim marked "inherited", "Unverified (Ed4)" or cited to S020 or S021 (files of earlier editions) keeps its place only if it is re-sourced to an original public source and cited. Where a figure cannot be re-derived for the 29 councils, say that it is not available, or remove it.
- **Sources.** S020 and S021 are cited nowhere in the published edition. PERTH-07 marks them withdrawn in the log and leaves them out of Appendix E.7. Unpublished internal compilations are replaced by their original public sources (issue #3).
- **Title and version.** The published edition is the "First edition", dated at release, with release tag `v1.0`. Working files keep their `Version 1.2-draft-…` lines; PERTH-01 leaves version strings and bot drafting notes out of the published text.
- **Appendices F and H** describe this edition only. Drop the letter-mapping history, "Changes from Edition 4" and the standing errata list.
- **No mention of the bots (added 22 Nov 2026).** The published text does not mention the drafting bots at all: no bot codes (PERTH-01 to PERTH-09), no bot role titles ("the Editor", "Fact-Checker", "Area Profile Analyst", "Engagement Planner" and so on), and no description of the bot team. Write in the passive voice ("was fact-checked", "was population-weighted") or say "the study". Notes addressed to another bot and drafting notes ("Changes in this draft…", "fix round 1", HANDOFF references) go in the HANDOFF, not the text. The coordinator removed every existing mention on 22 Nov 2026, including the Owner column of the Appendix I register.
- **Working files are exempt:** READMEs, HANDOFF blocks and files, check reports, this brief and its amendments, assembly notes, and hand-over files addressed to another bot. They are not published.
- **The study checks enforce this (rules PAST-ED and BOT).** A pull request that changes a draft, or Appendix E or I, fails while it still mentions an earlier edition, cites S020 or S021, or mentions the bots outside its HANDOFF block.

Do the A3 changes in the same branch as each bot's current round (fix round 1 or A2). The goal is that draft-02 is already clean.
