# Appendix E: Methods (v1.2, working file, owner PERTH-07)

This file lists the analytical and civilian methods and definitions used in the study. Each entry gives its status and the decision behind it.

## E-D1. "Individuals, aggregated" (Section 6.10)

- **Status:** Adopted by PERTH-01 Editor-in-Chief, 15 Nov 2026 (AWST). Proposed in CR-002 (finding F02).
- **Definition:** Itemised lines on the Liberal Party (W.A. Division) FY2024–25 AEC detailed-receipts return where the counterparty is a natural person or a trust. Trading names that are not clearly persons are excluded, and the excluded names are listed.
- **Result under D1:** $591,985 (18 "Donation Received" lines, including one $20,000 family-trust line; $571,985 without the trust). It replaces the draft's $616,985, which had counted a company line ("Austtralian Gypsum", $25,000) as an individual.
- **Reproduction:** `07-fact-check/CR-002-funding-check.py`. The script prints totals only and no donor names.
- **Presentation rule:** individual donors are never named (people rule). Section 6.10 states D1 in a footnote (PERTH-04).

## E-D2. Naming corporate donors (Section 6.10)

- **Status:** Adopted by PERTH-01, 15 Nov 2026 (AWST).
- **Rule:** Private investment companies that are disclosed donors on a public AEC return (e.g. Yandal Investments, Fry Holdings, Khaki Investments) may be named. Give only the entity name, the amount and the AEC source. Do not name, guess at or link to the people behind them, and draw no inference about motive. This rule serves KQ5 (how the network is funded).
