#!/usr/bin/env python3
"""CR-011: independent recomputation of PR #50 Tables 3.3b, 3.3c and OQ-13 from the raw ABS files.
Inputs (downloaded 23 Nov 2026 by PERTH-07 into /workspace/cr011-data):
  2021_GCP_LGA_for_WA_short-header.zip (unzipped to gcp/), 8165DC10.xlsx (CABEE Jul2021-Jun2025 cube 10).
"""
import csv, glob, sys, collections, openpyxl
D = sys.argv[1] if len(sys.argv) > 1 else '/workspace/cr011-data'
SUB = {}
for r in csv.DictReader(open('02-area-profile/data/section3-lga-subregion-table.csv')):
    SUB[r['lga_code_2025']] = (r['sub_region'], r['lga'])
assert len(SUB) == 29
def gcp(table):
    rows = {}
    for f in sorted(glob.glob(f'{D}/gcp/*/2021Census_{table}*_WA_LGA.csv')):
        for r in csv.DictReader(open(f)):
            rows.setdefault(r['LGA_CODE_2021'], {}).update(r)
    return rows
g54 = gcp('G54'); g23 = gcp('G23')
IND = ['Ag_For_Fshg','Mining','Manufact','El_Gas_Wt_Waste','Constru','WhlesaleTde','RetTde','Accom_food','Trans_post_wrehsg','Info_media_teleco','Fin_Insur','RtnHir_REst','Pro_scien_tec','Admin_supp','Public_admin_sfty','Educ_trng','HlthCare_SocAs','Art_recn','Oth_scs','ID_NS']
def col(r, ind):
    k = [c for c in r if c.startswith('P_'+ind) and c.endswith('_Tot')]
    assert len(k) == 1, (ind, k); return int(r[k[0]])
emp = collections.defaultdict(lambda: collections.Counter())
vol = collections.defaultdict(lambda: collections.Counter())
for code, (sr, lga) in SUB.items():
    r = g54['LGA'+code]
    for i in IND: emp[sr][i] += col(r, i); emp['ALL'][i] += col(r, i)
    t = int(r['P_Tot_Tot']); emp[sr]['TOT'] += t; emp['ALL']['TOT'] += t
    v = g23['LGA'+code]
    for k in ['P_25_34_yr_Volunteer','P_25_34_yr_Tot','P_Tot_Volunteer','P_Tot_Tot']:
        vol[sr][k] += int(v[k]); vol['ALL'][k] += int(v[k])
print('== G54 shares of employed (P_Tot_Tot)')
for sr in sorted(emp):
    e = emp[sr]; print(sr, e['TOT'], ' '.join(f"{i}={100*e[i]/e['TOT']:.1f}" for i in IND))
print('== G23 volunteering')
for sr in sorted(vol):
    v = vol[sr]; print(sr, f"25-34 {v['P_25_34_yr_Volunteer']}/{v['P_25_34_yr_Tot']}={100*v['P_25_34_yr_Volunteer']/v['P_25_34_yr_Tot']:.1f}%  15+ {v['P_Tot_Volunteer']}/{v['P_Tot_Tot']}={100*v['P_Tot_Volunteer']/v['P_Tot_Tot']:.1f}%")
wb = openpyxl.load_workbook(f'{D}/8165DC10.xlsx', read_only=True, data_only=True)
def cabee(sheet):
    out = collections.defaultdict(collections.Counter)
    for r in wb[sheet].iter_rows(min_row=8, values_only=True):
        if r[0] != 'Western Australia' or r[1] is None: continue
        c = str(r[1])
        if c in SUB and r[3] is not None:
            sr = SUB[c][0]; out[sr][r[3]] += r[10]; out['ALL'][r[3]] += r[10]
            out[sr]['TOT'] += r[10]; out['ALL']['TOT'] += r[10]
    return out
c25, c24 = cabee('Table 1'), cabee('Table 2')
print('== CABEE stocks 30 Jun 2024 -> 30 Jun 2025 (net, %)')
for sr in sorted(c25):
    a, b = c24[sr]['TOT'], c25[sr]['TOT']; print(sr, a, b, b-a, f"{100*(b-a)/a:.1f}%")
    print('   ', ' '.join(f"{k}:{c25[sr][k]}({100*c25[sr][k]/b:.1f}%,{100*(c25[sr][k]-c24[sr][k])/c24[sr][k]:+.1f}%)" for k in sorted(c25[sr]) if k != 'TOT' and c24[sr][k]))
    print('    total check (sum of divisions incl. X):', sum(v for k,v in c25[sr].items() if k!='TOT'))

print('== Ranks within each sub-region (excluding ID_NS), G54')
for sr in sorted(emp):
    e = emp[sr]; rk = sorted([i for i in IND if i != 'ID_NS'], key=lambda i: -e[i])
    print(sr, ' > '.join(f"{i}({e[i]})" for i in rk[:11]))
print('== Volunteering rate by age band, 29 councils (G23)')
bands = ['15_19_yr','20_24_yr','25_34_yr','35_44_yr','45_54_yr','55_64_yr','65_74_yr','75_84_yr','85ov']
for b in bands:
    v = t = 0
    for code in SUB:
        r = g23['LGA'+code]; v += int(r[f'P_{b}_Volunteer']); t += int(r[f'P_{b}_Tot'])
    print(b, v, t, f"{100*v/t:.1f}%")
print('== CABEE published LGA "Total" rows summed (method used in PR #50)')
for sheet in ['Table 2', 'Table 1']:
    tot = collections.Counter()
    for r in wb[sheet].iter_rows(min_row=8, values_only=True):
        if r[0] == 'Western Australia' and r[1] is not None and str(r[1]) in SUB and r[3] is None:
            tot[SUB[str(r[1])][0]] += r[10]; tot['ALL'] += r[10]
    print(sheet, dict(sorted(tot.items())))
