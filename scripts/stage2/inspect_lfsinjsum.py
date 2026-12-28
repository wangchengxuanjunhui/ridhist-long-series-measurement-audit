# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"
wb = openpyxl.load_workbook(CACHE / "lfsinjsum.xlsx", read_only=True, data_only=True)
for sn in ["Table-2", "Table-3"]:
    ws = wb[sn]
    rows = list(ws.iter_rows(values_only=True))
    print("=====", sn, str(rows[0][0])[:140])
    for r in rows[7:]:
        if r and r[2] is not None:
            print("  ", r[1], "|", r[2], "|", r[3], "|", r[4], "|", r[5], r[8])
wb.close()
