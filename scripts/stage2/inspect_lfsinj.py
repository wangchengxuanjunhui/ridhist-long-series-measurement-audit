# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计" / "_cache"
for fn in ["lfsinjind.xlsx", "lfsinjsum.xlsx"]:
    p = CACHE / fn
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    print("#########", fn, wb.sheetnames)
    for sn in wb.sheetnames:
        ws = wb[sn]
        print("=====", sn, ws.max_row, ws.max_column)
        for i, r in enumerate(ws.iter_rows(values_only=True)):
            if i < 14:
                print(i, [str(x)[:50] if x is not None else "" for x in r][:14])
            else:
                break
    wb.close()
