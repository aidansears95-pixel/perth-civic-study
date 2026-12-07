"""Parse the economic and cultural scan tables (8.7b sectors, 8.8b ventures) and the venture sequence at run time.
Scores with a trailing 'a' are assessments (no direct public source; Low confidence for that criterion)."""
import re, glob
SRC = sorted(glob.glob("../09-economic-cultural/v1.2-draft-09-*.md"))[-1]   # newest Section 8 scan file (economic and cultural parts)
L = open(SRC, encoding="utf-8").read().splitlines()

def table(first):
    i = next(i for i, l in enumerate(L) if l.startswith(first)); hdr = [c.strip() for c in L[i].strip("|").split("|")]; rows = []
    for l in L[i + 2:]:
        if not l.startswith("|"): break
        c = [x.strip() for x in l.strip("|").split("|")]; rows.append(dict(zip(hdr, c)))
    return hdr, rows

def score(v):
    v = v.strip().strip("*"); return float(v.rstrip("a")), v.endswith("a")

def sectors():
    hdr, rows = table("| Sector |"); out = []
    for r in rows:
        s = {k: score(r[k]) for k in ["Demand", "Ease", "Network", "Durability", "Resilience"]}
        tot = float(r["Total"].strip("*")); assert abs(sum(v for v, _ in s.values()) - tot) < 1e-6, (r["Sector"], tot)
        out.append(dict(name=r["Sector"], total=tot, best=r["Best sub-region(s)"], **s))
    return out

def ventures():
    hdr, rows = table("| Venture |"); out = []
    for r in rows:
        s = {k: score(r[k]) for k in ["Reach", "Ease", "Sustainability", "Pipeline", "Ownership"]}
        tot = float(r["Total"].strip("*")); assert abs(sum(v for v, _ in s.values()) - tot) < 1e-6, (r["Venture"], tot)
        out.append(dict(name=r["Venture"], total=tot, gaps=r["Gap cross-ref"], **s))
    return out

def sequence():
    i = next(i for i, l in enumerate(L) if l.startswith("**Venture sequence.**")); stages = []
    for l in L[i + 1:i + 4]:
        m = re.match(r"^- \*\*(.+?)\s*\((.+?)\):\*\*\s*(.+)$", l); assert m, l
        items = [x.strip().rstrip(".") for x in re.split(r";\s*", m.group(3))]
        stages.append((m.group(1), m.group(2), items))
    return stages
