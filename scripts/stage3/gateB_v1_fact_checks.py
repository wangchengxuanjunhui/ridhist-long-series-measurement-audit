# -*- coding: utf-8 -*-
"""Deterministic checks of Gate B v1 factual claims against frozen stage 2 data."""
import csv
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-RIDDOR长序列测量审计")
S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-RIDDOR长序列测量审计")
MS = (S3 / "Manuscript_draft_v0.1.md").read_text(encoding="utf-8")
r = json.loads((BASE / "results_stage2.json").read_text(encoding="utf-8"))


def rows(name):
    with open(BASE / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


print("== A. intervals ==")
iv = r["intervals"]
print(type(iv), list(iv)[:5] if isinstance(iv, dict) else len(iv))
print(json.dumps(iv, ensure_ascii=False)[:2500])
ci = rows("comparability_intervals.csv")
print("comparability rows:", len(ci))
print("cols:", list(ci[0].keys()))
for x in ci:
    print(x)
print("== B. robustness ==")
rb = r["robustness"]
print(json.dumps(rb, ensure_ascii=False)[:3500])
print("== D. counterfactual ==")
print(json.dumps(r["counterfactual"], ensure_ascii=False)[:3000])
cf = rows("counterfactual_bounds_panel.csv")
for x in cf:
    print(x)
print("== F. shift share W4 ==")
ss = r["shift_share"]
print(json.dumps(ss, ensure_ascii=False)[:3500])
print("== citation first appearance ==")
nums = [int(n) for n in re.findall(r"\[(\d+)\]", MS)]
first = []
for n in nums:
    if n not in first:
        first.append(n)
print("first appearance order:", first)
print("counts:", {n: nums.count(n) for n in sorted(set(nums))})
print("== I01 use ==")
print("I01 count:", MS.count("I01"), "S01 count:", MS.count("S01"))
print("== Figure 3 cited? ==")
for pat in ["Figure 3", "Figure 1", "Figure 2", "Additional file 1", "Table 4", "Table 3", "Table 2", "Table 1"]:
    print(pat, MS.count(pat))
print("== 'all 45 Table 2 years' ==")
for line in MS.splitlines():
    if "45 Table 2" in line or ("44" in line and "Table 2" in line):
        print(line[:300])
print("== 51 transitions ==")
for line in MS.splitlines():
    if "transitions" in line:
        print(line[:400])
print("== NA, not available duplicates ==")
for line in MS.splitlines():
    if line.startswith("Changes are adjacent-year"):
        print(line[:400])
print("== three workbooks and one page snapshot ==")
for line in MS.splitlines():
    if "page snapshot" in line:
        print(line[:400])
print("== LFS table cols ==")
import openpyxl
wb = openpyxl.load_workbook(BASE / "_cache" / "lfsinjsum.xlsx", data_only=True)
print(wb.sheetnames)
for ws in wb.worksheets[:2]:
    print("SHEET", ws.title, ws.max_row, ws.max_column)
    for row in ws.iter_rows(min_row=1, max_row=min(14, ws.max_row), values_only=True):
        print(["%s" % (c if c is not None else "") for c in row[:12]])
