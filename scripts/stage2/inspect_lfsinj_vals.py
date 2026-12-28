# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"
wb = openpyxl.load_workbook(CACHE / "lfsinjind.xlsx", read_only=True, data_only=True)
print("Contents:")
for r in wb["Contents"].iter_rows(values_only=True):
    if r and r[0]:
        print("  ", r[0], "|", r[1] if len(r) > 1 else "")
for sn in ["Table-1", "Table-2", "Table-3"]:
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[10]
    print("=====", sn, "header:", [str(x).split("\n")[0] for x in hdr if x])
    periods = sorted(set(str(r[2]) for r in rows[11:] if r and r[2] is not None))
    levels = sorted(set(str(r[3]) for r in rows[11:] if r and r[3] is not None))
    print("periods:", periods[-8:], "n=", len(periods))
    print("levels:", levels)
    # show rows for latest 5-year period at level Section
    latest = periods[-1]
    print("latest period", latest)
    for r in rows[11:]:
        if r and str(r[2]) == latest and str(r[3]) in ("Section", "All"):
            print("  ", r[3], r[4], r[5], r[6], "est", r[7], "rate", r[10])
wb.close()
