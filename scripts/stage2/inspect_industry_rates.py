# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"
wb = openpyxl.load_workbook(CACHE / "hse_ridhist.xlsx", read_only=True, data_only=True)


def clean_year(s):
    s = str(s).split("[")[0].strip()
    if s and s[-1] in ("r", "p"):
        s = s[:-1]
    return s


for sn, ycol, icol in [("Table 1", 0, 1), ("Table 3", 1, 2)]:
    ws = wb[sn]
    print("#####", sn)
    rows = list(ws.iter_rows(values_only=True))
    for target in ["1981", "1991/92", "2001/02", "2014/15", "2025/26"]:
        print("---", target)
        for r in rows[8:]:
            if r and len(r) > icol and r[ycol] is not None and clean_year(r[ycol]) == target:
                print("  ", str(r[0]).strip()[:12], "|", str(r[icol]).strip()[:55], "|", [str(x)[:12] if x is not None else "" for x in r[icol + 1:]])
wb.close()

print("##### LFSINJSUM")
wb = openpyxl.load_workbook(CACHE / "lfsinjsum.xlsx", read_only=True, data_only=True)
for sn in ["Table-1", "Table-2", "Table-3"]:
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    print("=====", sn, str(rows[0][0])[:120])
    hdr = rows[6]
    print("hdr", [str(x).split("\n")[0] for x in hdr if x])
    for r in rows[7:]:
        if r and r[1] is not None and str(r[4]).strip() == "All workplace injuries":
            print(r[2], r[5], r[8])
wb.close()
