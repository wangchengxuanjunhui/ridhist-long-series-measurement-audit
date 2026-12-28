# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

SRC = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计" / "_cache" / "hse_ridhist.xlsx"
wb = openpyxl.load_workbook(SRC, read_only=True, data_only=True)


def clean_year(s):
    s = str(s).split("[")[0].strip()
    if s and s[-1] in ("r", "p"):
        s = s[:-1]
    return s


# Table 1 all industries rows
ws = wb["Table 1"]
print("=== TABLE 1 all industries ===")
for r in ws.iter_rows(values_only=True):
    if len(r) > 8 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        print(clean_year(r[0]), "|", r[2], r[3], r[4], "| W", r[5], "E", r[6], "S", r[7], "| rates", r[8], r[9], r[10])

ws = wb["Table 2"]
print("=== TABLE 2 ===")
for r in list(ws.iter_rows(values_only=True))[7:]:
    if r and r[0] is not None:
        print(str(r[0]).strip(), "|", r[1], r[2], "| total", r[3], "|", [x for x in r[4:]])

ws = wb["Table 3"]
print("=== TABLE 3 employee all industries ===")
emp = []
se = []
for r in ws.iter_rows(values_only=True):
    if len(r) > 10 and r[2] is not None and str(r[2]).strip().lower().startswith("all industries"):
        rec = (str(r[0]).strip(), clean_year(r[1]), r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11], r[12], r[13])
        if rec[0] == "Employee":
            emp.append(rec)
        else:
            se.append(rec)
print("employee rows", len(emp), "self-employed rows", len(se))
for rec in emp:
    print(rec[1], "|", rec[2], rec[3], rec[4], "| tot", rec[5], "maj", rec[6], "o3", rec[7], "o7", rec[8], "| r", rec[9], rec[10], rec[11], rec[12])
print("--- self-employed sample ---")
for rec in se[:5] + se[-4:]:
    print(rec)
# Check industry rows for Table 3 in 2025/26
print("--- Table 3 2025/26 industry rows ---")
for r in ws.iter_rows(values_only=True):
    if len(r) > 6 and r[1] is not None and clean_year(r[1]) == "2025/26":
        print(r[0], "|", str(r[2]).strip()[:60], "| tot", r[6], "maj", r[7], "o7", r[9], "| r", r[10])
wb.close()
