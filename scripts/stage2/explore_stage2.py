# -*- coding: utf-8 -*-
"""Quick exploration of core stage 2 numbers for RIDHIST."""
import math, re
from pathlib import Path
import openpyxl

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


def flag(v):
    s = str(v).split("[")[0].strip()
    return "p" if s.endswith("p") else ("r" if s.endswith("r") else "")


def norm_code(v):
    s = str(v).strip()
    m = re.match(r"^\(\s*([a-o])\s*\)$", s)
    return f"({m.group(1)})" if m else s


rows1 = list(wb["Table 1"].iter_rows(values_only=True))[8:]
t1 = {}
for r in rows1:
    if len(r) > 2 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        t1[clean_year(r[0])] = r
order1 = list(t1.keys())

rows2 = list(wb["Table 2"].iter_rows(values_only=True))[7:]
t2 = {clean_year(r[0]): r for r in rows2 if r and r[0] is not None}
order2 = list(t2.keys())

rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
t3e, t3s = {}, {}
for r in rows3:
    if len(r) > 10 and r[2] is not None and str(r[2]).strip().lower().startswith("all industries"):
        y = clean_year(r[1])
        if str(r[0]).strip() == "Employee":
            t3e[y] = r
        else:
            t3s[y] = r
order3 = list(t3e.keys())

print("orders", len(order1), len(order2), len(order3))
print("codes t1", [(y, norm_code(t1[y][2]), norm_code(t1[y][3]), norm_code(t1[y][4]), flag(t1[y][0])) for y in order1 if norm_code(t1[y][2:5]) != []])


def pct(a, b):
    if a in (None, 0) or b is None:
        return None
    return round((b - a) / a * 100.0, 2)


print("=== Table 1 year-over-year ===")
for i in range(1, len(order1)):
    y0, y1 = order1[i - 1], order1[i]
    w0, w1 = num(t1[y0][5]), num(t1[y1][5])
    e0, e1 = num(t1[y0][6]), num(t1[y1][6])
    rw0, rw1 = num(t1[y0][8]), num(t1[y1][8])
    re0, re1 = num(t1[y0][9]), num(t1[y1][9])
    code_ch = (norm_code(t1[y0][2]), norm_code(t1[y0][3]), norm_code(t1[y0][4])) != (norm_code(t1[y1][2]), norm_code(t1[y1][3]), norm_code(t1[y1][4]))
    print(y1, "CHG" if code_ch else "   ", "W%", pct(w0, w1), "E%", pct(e0, e1), "rateW%", pct(rw0, rw1), "rateE%", pct(re0, re1),
          "| W", w1, "E", e1, "rW", rw1)

print("=== Table 2 year-over-year ===")
for i in range(1, len(order2)):
    y0, y1 = order2[i - 1], order2[i]
    tot0, tot1 = num(t2[y0][3]), num(t2[y1][3])
    sv0, sv1 = num(t2[y0][10]), num(t2[y1][10])
    ns0 = tot0 - sv0
    ns1 = tot1 - sv1
    code_ch = (norm_code(t2[y0][1]), norm_code(t2[y0][2])) != (norm_code(t2[y1][1]), norm_code(t2[y1][2]))
    print(y1, "CHG" if code_ch else "   ", "tot%", pct(tot0, tot1), "svc%", pct(sv0, sv1), "nonsvc%", pct(ns0, ns1), "| tot", tot1, "svc", sv1, "nonsvc", ns1)

print("=== Table 3 year-over-year ===")
for i in range(1, len(order3)):
    y0, y1 = order3[i - 1], order3[i]
    def g(y, i2):
        return num(t3e[y][i2])
    code_ch = (norm_code(t3e[y0][3]), norm_code(t3e[y0][4]), norm_code(t3e[y0][5])) != (norm_code(t3e[y1][3]), norm_code(t3e[y1][4]), norm_code(t3e[y1][5]))
    print(y1, "CHG" if code_ch else "   ", "tot%", pct(g(y0, 6), g(y1, 6)), "maj%", pct(g(y0, 7), g(y1, 7)),
          "o3/o7%", pct(g(y0, 8) or g(y0, 9), g(y1, 8) or g(y1, 9)), "rate%", pct(g(y0, 10), g(y1, 10)), "| tot", g(y1, 6), "rate", g(y1, 10))

# check rates and employment closure for shift-share
print("=== Table3 industry names & rates 2014/15 2025/26 ===")
def industry_rows(sheet_rows, ycol, icol, year, status_filter=None):
    out = {}
    for r in sheet_rows:
        if r and len(r) > icol and r[ycol] is not None and clean_year(r[ycol]) == year:
            if status_filter and str(r[0]).strip() != status_filter:
                continue
            out[str(r[icol]).strip().split("[")[0].strip()] = r
    return out


print("t3 names 2014/15:", list(industry_rows(rows3, 1, 2, "2014/15", "Employee").keys()))
for y in ["2014/15", "2025/26", "2004/05", "2011/12"]:
    d = industry_rows(rows3, 1, 2, y, "Employee")
    print("---", y)
    for k, r in d.items():
        print("  ", k[:45], "cnt", r[6], "maj", r[7], "o3", r[8], "o7", r[9], "rates", r[10], r[11], r[12], r[13])

# shift share test 2014/15 -> 2025/26
def shift_share(y0, y1, table="t3"):
    if table == "t3":
        d0 = industry_rows(rows3, 1, 2, y0, "Employee")
        d1 = industry_rows(rows3, 1, 2, y1, "Employee")
        get = lambda r: (num(r[6]), num(r[10]))
    else:
        d0 = industry_rows(rows1, 0, 1, y0)
        d1 = industry_rows(rows1, 0, 1, y1)
        get = lambda r: (num(r[5]), num(r[8]))
    keys = [k for k in d0 if k in d1 and k != "All industries" and "Missing" not in k and "Unclassified" not in k]
    items = []
    for k in keys:
        c0, r0 = get(d0[k])
        c1, r1 = get(d1[k])
        if c0 is None or c1 is None or r0 is None or r0 == 0 or c0 == 0:
            continue
        e0 = c0 / r0 * 100000
        e1 = c1 / r1 * 100000
        items.append((k, c0, c1, r0, r1, e0, e1))
    E0 = sum(x[5] for x in items)
    E1 = sum(x[6] for x in items)
    R0 = sum(x[5] * x[3] for x in items) / E0 if E0 else None
    R1 = sum(x[6] * x[4] for x in items) / E1 if E1 else None
    s0 = [x[5] / E0 for x in items]
    s1 = [x[6] / E1 for x in items]
    within = sum(s0[i] * (items[i][4] - items[i][3]) for i in range(len(items)))
    between = sum((s1[i] - s0[i]) * items[i][3] for i in range(len(items)))
    inter = sum((s1[i] - s0[i]) * (items[i][4] - items[i][3]) for i in range(len(items)))
    return dict(R0=round(R0, 2), R1=round(R1, 2), dR=round(R1 - R0, 2), within=round(within, 2), between=round(between, 2), inter=round(inter, 2), E0=round(E0), E1=round(E1), n=len(items), items=[(x[0][:30], round(x[5]), round(x[6])) for x in items])


print("=== shift share t3 2014/15->2025/26 ===")
print(shift_share("2014/15", "2025/26", "t3"))
print("=== shift share t3 2004/05->2011/12 ===")
print(shift_share("2004/05", "2011/12", "t3"))
print("=== shift share t1 fatal 2014/15->2025/26 ===")
print(shift_share("2014/15", "2025/26", "t1"))
print("=== shift share t1 fatal 2004/05->2011/12 ===")
print(shift_share("2004/05", "2011/12", "t1"))
wb.close()
