# -*- coding: utf-8 -*-
from pathlib import Path
import openpyxl

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"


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


wb2 = openpyxl.load_workbook(CACHE / "lfsinjind.xlsx", read_only=True, data_only=True)
for sn in ["Table-1", "Table-2", "Table-3"]:
    ws = wb2[sn]
    rows = list(ws.iter_rows(values_only=True))
    print("=====", sn)
    for r in rows[11:]:
        if r and str(r[2]).strip() == "2023/24 - 2025/26" and str(r[3]).strip() == "Section":
            print(f"  {str(r[6]):4s} {str(r[5])[:50]:52s} est={r[7]} ci=({r[8]},{r[9]}) rate={r[10]}")
wb2.close()

wb = openpyxl.load_workbook(CACHE / "hse_ridhist.xlsx", read_only=True, data_only=True)
rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
print("=== RIDDOR T3 employee industry 2023/24-2025/26 ===")
acc = {}
for r in rows3:
    if r and len(r) > 10 and r[0] is not None and r[1] is not None and clean_year(r[1]) in ("2023/24", "2024/25", "2025/26") and str(r[0]).strip() == "Employee":
        nm = str(r[2]).split("[")[0].strip()
        acc.setdefault(nm, []).append((clean_year(r[1]), num(r[6]), num(r[10])))
for nm, v in acc.items():
    print(nm[:50], [(x[0], x[1]) for x in v], "avg", sum(x[1] for x in v) / 3)
wb.close()
