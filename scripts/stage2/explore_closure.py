# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"
wb = openpyxl.load_workbook(CACHE / "hse_ridhist.xlsx", read_only=True, data_only=True)


def num(v):
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip()
    if s in ("[x]", "[u]", "[z]", ""):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def clean_year(s):
    s = str(s).split("[")[0].strip()
    if s and s[-1] in ("r", "p"):
        s = s[:-1]
    return s


# Table 1 industry closure (workers col 5)
rows = list(wb["Table 1"].iter_rows(values_only=True))[8:]
by = {}
for r in rows:
    if len(r) > 5 and r[0] is not None and r[1] is not None:
        y = clean_year(r[0]); nm = str(r[1]).strip().split("[")[0].strip()
        by.setdefault(y, {})[nm] = num(r[5])
bad = []; nrows = {}
for y, d in by.items():
    tot = d.get("All industries")
    parts = {k: v for k, v in d.items() if k != "All industries"}
    nrows[y] = len(parts)
    s = sum(v for v in parts.values() if v is not None)
    if tot is not None:
        bad.append((y, tot, s, tot - s, [k for k, v in parts.items() if v is None]))
print("T1 industry closure diffs !=0:", [(x[0], x[3]) for x in bad if x[3] != 0])
print("T1 row count ranges:", min(nrows.values()), max(nrows.values()), "years with Missing:", [y for y, d in by.items() if "Missing Industry" in d])
print("T1 all good except diff:", sorted(set(x[3] for x in bad)))

# Table 2 closure
rows2 = list(wb["Table 2"].iter_rows(values_only=True))[7:]
r2 = [r for r in rows2 if r and r[0] is not None]
bad2 = []
for r in r2:
    tot = num(r[3]); vals = [num(x) for x in r[4:] if num(x) is not None]
    bad2.append((clean_year(r[0]), tot, sum(vals)))
print("T2 closure nonzero:", [x for x in bad2 if x[1] != x[2]])

# Table 3 industry closure (Employee, by year, sum of non-all rows vs all)
rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
by3 = {}
for r in rows3:
    if len(r) > 6 and r[1] is not None and r[2] is not None and str(r[0]).strip() == "Employee":
        y = clean_year(r[1]); nm = str(r[2]).strip().split("[")[0].strip()
        by3.setdefault(y, {})[nm] = (num(r[6]), num(r[7]), num(r[8]), num(r[9]), num(r[10]))
bad3 = []
for y, d in by3.items():
    tot = d.get("All industries", (None,))[0]
    parts = [v[0] for k, v in d.items() if k != "All industries" and v[0] is not None]
    s = sum(parts)
    if tot is not None:
        bad3.append((y, tot, s, tot - s, len(parts)))
print("T3 closure diffs nonzero:", [x for x in bad3 if x[3] != 0])
print("T3 min/max rows:", min(x[4] for x in bad3), max(x[4] for x in bad3))
# T3 self-employed: all industries vs sum industries
by3s = {}
for r in rows3:
    if len(r) > 6 and r[1] is not None and r[2] is not None and str(r[0]).strip() == "Self-employed":
        y = clean_year(r[1]); nm = str(r[2]).strip().split("[")[0].strip()
        by3s.setdefault(y, {})[nm] = (num(r[6]), num(r[7]), num(r[8]), num(r[9]), num(r[10]))
bad3s = []
for y, d in by3s.items():
    tot = d.get("All industries", (None,))[0]
    parts = [v[0] for k, v in d.items() if k != "All industries" and v[0] is not None]
    s = sum(parts)
    if tot is not None:
        bad3s.append((y, tot, s, tot - s))
print("T3 self-employed closure diffs nonzero:", [x for x in bad3s if x[3] != 0][:10], "n_year", len(bad3s))
# self-employed first year
print("self-emp years", min(by3s), max(by3s), len(by3s))
# closure of major components for Table 1: workers = emp+self
bad1c = []
for r in rows1 if False else rows:
    if len(r) > 7 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        w, e, s = num(r[5]), num(r[6]), num(r[7])
        if w is not None and e is not None and s is not None and w != e + s:
            bad1c.append((clean_year(r[0]), w, e, s))
print("T1 workers!=emp+self:", bad1c)
wb.close()
