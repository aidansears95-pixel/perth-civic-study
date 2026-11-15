"""PERTH-07 CR-002: re-derivation of Section 6.10 figures from AEC annual disclosure CSVs (FY2024-25).
Data: /workspace/area-study/v1.2/right-evidence/aec/ (AEC Transparency Register AllAnnualData, downloaded 7 Nov 2026).
People rule: this script never prints the names of individual donors. Individuals are identified by
EXCLUSION: every counterparty on the Liberal (W.A.) detailed return that is NOT in the listed organisation
or ambiguous sets is treated as a natural person or family trust and is only counted.
"""
import pandas as pd
D = "/workspace/area-study/v1.2/right-evidence/aec/"
FY = "2024-25"
LIB = "Liberal Party (W.A. Division) Inc"

pr = pd.read_csv(D + "Party Returns.csv", dtype=str); pr["Name"] = pr["Name"].str.strip()
dr = pd.read_csv(D + "Detailed Receipts.csv", dtype=str)
dr["Value"] = dr["Value"].astype(float)
dr["Recipient Name"] = dr["Recipient Name"].str.strip(); dr["From"] = dr["Received From"].str.strip()
dr = dr[dr["Financial Year"] == FY]

print("Party total receipts FY2024-25:")
for n in [LIB, "National Party of Australia (WA) Inc", "Pauline Hanson's One Nation", "Australian Christians",
          "Shooters, Fishers and Farmers Party", "Libertarian Party", "Australian Labor Party (Western Australian Branch)"]:
    r = pr[(pr["Financial Year"] == FY) & (pr.Name == n)]
    print(f"  {n}: {int(r['Total Receipts'].iloc[0]):,}")

lib = dr[dr["Recipient Name"] == LIB]
print(f"\nLiberal (WA) itemised lines: {len(lib)}; sum {lib.Value.sum():,.0f}")

ORGS = {  # organisations, official bodies, party units, associated entities (names as recorded on the return)
 "Western Australian Electoral Commission", "Liberal Party Federal Secretariat", "Australian Taxation Office",
 "Department of Finance", "Liberal PTY LTD", "Australian Capital Equity", "Yandal Investments Pty Ltd",
 "S Kidman & Co", "Fry Holdings", "Areea", "Minerals Council of Australia", "Australian Gypsum",
 "Australian Gypsum Industries", "Austtralian Gypsum", "TG Public Affairs", "Mineral Resources",
 "Ramsay Healthcare", "THE CHAMBER OF MINERALS AND ENERGY OF WESTERN AUSTRALIA INC", "Perth Airport",
 "Coogee Chemicals PTY LTD", "Austal Ltd", "Hall & prior", "Hall & Prior", "Northen Star",
 "Khaki Investments", "Land SA Pty Ltd", "Schaffer Corporation"}
AMBIGUOUS = {"DFD Rhodes", "Harvest estate"}  # trading names not identifiable as a person: excluded, listed here
ind = lib[~lib.From.isin(ORGS | AMBIGUOUS)]
print(f"Individuals and family trusts, aggregated (CR-002 definition): {ind.Value.sum():,.0f} "
      f"across {len(ind)} lines; receipt types: {ind['Receipt Type'].value_counts().to_dict()}")
trust = ind[ind.From.str.contains("Trust", case=False)]
print(f"  of which lines recorded as a family trust: {len(trust)}, {trust.Value.sum():,.0f}")
amb = lib[lib.From.isin(AMBIGUOUS)]
print(f"Ambiguous trading-name lines excluded: {len(amb)}, {amb.Value.sum():,.0f}")
print("Official receipts (ATO + Dept of Finance):",
      f"{lib[lib.From.isin({'Australian Taxation Office','Department of Finance'})].Value.sum():,.0f}")
print("Draft figure 616,985 minus CR-002 figure =", f"{616985 - ind.Value.sum():,.0f}")
print("Line recorded against misspelt company name 'Austtralian Gypsum':",
      f"{lib[lib.From=='Austtralian Gypsum'].Value.sum():,.0f}")

nat = dr[dr["Recipient Name"] == "National Party of Australia (WA) Inc"]
print(f"\nNationals WA itemised: {nat.Value.sum():,.0f} ({len(nat)} lines)")
on = dr[dr["Recipient Name"] == "Pauline Hanson's One Nation"]
print(f"One Nation (national) itemised: {on.Value.sum():,.0f}; by type {on.groupby('Receipt Type').Value.sum().to_dict()}")
