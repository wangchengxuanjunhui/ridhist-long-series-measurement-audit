# -*- coding: utf-8 -*-
import math, statistics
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


rows1 = list(wb["Table 1"].iter_rows(values_only=True))[8:]
t1 = {clean_year(r[0]): r for r in rows1 if len(r) > 2 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries")}
order1 = list(t1.keys())
print("T1 raw years tail", [str(t1[y][0]) for y in order1[-4:]])

rows2 = list(wb["Table 2"].iter_rows(values_only=True))[7:]
t2 = {clean_year(r[0]): r for r in rows2 if r and r[0] is not None}
order2 = list(t2.keys())
print("T2 raw years tail", [str(t2[y][0]) for y in order2[-4:]])
rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
t3e = {clean_year(r[1]): r for r in rows3 if len(r) > 10 and r[2] is not None and str(r[2]).strip().lower().startswith("all industries") and str(r[0]).strip() == "Employee"}
order3 = list(t3e.keys())
print("T3 raw years tail", [str(t3e[y][1]) for y in order3[-4:]])

# Missing Industry values T1
print("=== T1 Missing Industry ===")
for r in rows1:
    if len(r) > 5 and r[1] is not None and str(r[1]).strip().startswith("Missing Industry"):
        print(clean_year(r[0]), "workers", r[5], "employees", r[6], "self", r[7])
# Unclassified by years in T1/T3
print("T1 unclassified count", sum(1 for r in rows1 if r and len(r) > 5 and r[1] and str(r[1]).strip().startswith("Unclassified")))
print("T3 unclassified count", sum(1 for r in rows3 if r and len(r) > 2 and r[2] and str(r[2]).strip().startswith("Unclassified")))

# endpoint smoothing: avg of first 2 vs last 2 years per segment
def key1(y):
    r = t1[y]
    return (str(r[2]).strip().replace(" ", ""), str(r[3]).strip().replace(" ", ""), str(r[4]).strip().replace(" ", ""))
segs = []
for y in order1:
    k = key1(y)
    if not segs or segs[-1][0] != k:
        segs.append([k, [y]])
    else:
        segs[-1][1].append(y)
print("=== endpoint smoothing ===")
for k, ys in segs:
    if len(ys) < 2:
        continue
    a0, a1 = ys[0], ys[1]
    b0, b1 = ys[-2], ys[-1]
    for label, getter in [("fatalW", lambda y: num(t1[y][5])), ("fatalRate", lambda y: num(t1[y][8])),
                          ("nonfatal", lambda y: num(t3e[y][6])), ("nfRate", lambda y: num(t3e[y][10]))]:
        v_a = getter(a0); v_b = getter(b0)
        if v_a is None:
            continue
        s0 = (getter(a0) + getter(a1)) / 2
        s1 = (getter(b0) + getter(b1)) / 2
        ch = round((s1 - s0) / s0 * 100, 2) if s0 else None
        ch_single = round((v_b - v_a) / v_a * 100, 2) if v_a else None
        print(ys[0], ys[-1], label, "single", ch_single, "smooth2", ch, "same_sign", (ch is not None and ch_single is not None and ((ch > 0) == (ch_single > 0))))

# trend public
def slope(ys, vals):
    xs = list(range(len(ys)))
    ly = [math.log(v) for v in vals]
    n = len(xs); mx = sum(xs) / n; my = sum(ly) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_t = sum((y - my) ** 2 for y in ly); ss_r = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ly))
    return round((math.exp(b) - 1) * 100, 2), round(1 - ss_r / ss_t, 3)


print("=== trends ===")
w = [y for y in order2]
print("public 1981-2025/26", slope(w, [num(t2[y][3]) for y in w]))
print("public 1996/97-2013/14", slope([y for y in w if "1996/97" <= y <= "2013/14"], [num(t2[y][3]) for y in w if "1996/97" <= y <= "2013/14"]))
print("public 2014/15-2025/26", slope([y for y in w if y >= "2014/15"], [num(t2[y][3]) for y in w if y >= "2014/15"]))
print("public 2014/15-2025/26 excl pandemic", slope([y for y in w if y >= "2014/15" and y not in ("2020/21", "2021/22")], [num(t2[y][3]) for y in w if y >= "2014/15" and y not in ("2020/21", "2021/22")]))
print("public 2014/15-2023/24", slope([y for y in w if "2014/15" <= y <= "2023/24"], [num(t2[y][3]) for y in w if "2014/15" <= y <= "2023/24"]))
wf = [y for y in order1 if y >= "2014/15"]
print("fatalW 2014/15-2025/26", slope(wf, [num(t1[y][5]) for y in wf]), "excl pand", slope([y for y in wf if y not in ("2020/21", "2021/22")], [num(t1[y][5]) for y in wf if y not in ("2020/21", "2021/22")]))
print("fatalW 1981-2025/26 excl 2000/01", slope([y for y in order1 if y >= "1981" and y != "2000/01"], [num(t1[y][5]) for y in order1 if y >= "1981" and y != "2000/01"]))
print("fatalRate 2014/15-2025/26", slope(wf, [num(t1[y][8]) for y in wf]))

# LFS industry 2023/24-2025/26
wb2 = openpyxl.load_workbook(CACHE / "lfsinjind.xlsx", read_only=True, data_only=True)
print("=== LFS industry latest 3yr ===")
for sn in ["Table-1", "Table-3"]:
    ws = wb2[sn]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[10]
    for r in rows[11:]:
        if r and str(r[2]).strip() == "2023/24 - 2025/26":
            print(sn, r[3], r[5][:55], "| est", r[7], "ci", r[8], r[9], "rate", r[10])
print("=== RIDDOR 3yr avg by industry ===")
def ind_map(rows, ycol, icol, status=None):
    out = {}
    for r in rows:
        if r and len(r) > icol and r[ycol] is not None and clean_year(r[ycol]) == "":
            pass
    return out
for target in ["2023/24", "2024/25", "2025/26"]:
    print("---", target)
    for r in rows3:
        if r and len(r) > 10 and r[1] is not None and clean_year(r[1]) == target and str(r[0]).strip() == "Employee":
            print("  ", str(r[2]).split("[")[0].strip()[:50], "total", r[6], "major", r[7], "o7", r[9], "rate", r[10])
wb2.close(); wb.close()
