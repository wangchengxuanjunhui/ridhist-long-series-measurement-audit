# -*- coding: utf-8 -*-
"""Explore counterfactual, LFS anchor, trends, intervals."""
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


def pct(a, b):
    return round((b - a) / a * 100.0, 2)


rows1 = list(wb["Table 1"].iter_rows(values_only=True))[8:]
t1 = {clean_year(r[0]): r for r in rows1 if len(r) > 2 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries")}
order1 = list(t1.keys())
rows2 = list(wb["Table 2"].iter_rows(values_only=True))[7:]
t2 = {clean_year(r[0]): r for r in rows2 if r and r[0] is not None}
order2 = list(t2.keys())
rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
t3e = {clean_year(r[1]): r for r in rows3 if len(r) > 10 and r[2] is not None and str(r[2]).strip().lower().startswith("all industries") and str(r[0]).strip() == "Employee"}
order3 = list(t3e.keys())

# segments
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
print("SEGMENTS", len(segs))
for k, ys in segs:
    print(k, len(ys), ys[0], ys[-1])

# segment endpoint changes
print("=== segment endpoints ===")
for k, ys in segs:
    a, b = ys[0], ys[-1]
    def g1(y, i):
        return num(t1[y][i])
    print(a, "->", b,
          "fatalW", pct(g1(a, 5), g1(b, 5)) if g1(a, 5) and g1(b, 5) else None,
          "fatalE", pct(g1(a, 6), g1(b, 6)),
          "rateW", pct(g1(a, 8), g1(b, 8)) if g1(a, 8) else None,
          "nonfatal", pct(num(t3e[a][6]), num(t3e[b][6])),
          "nfRate", pct(num(t3e[a][10]), num(t3e[b][10])) if num(t3e[a][10]) else None)

# LFS data
wbs = openpyxl.load_workbook(CACHE / "lfsinjsum.xlsx", read_only=True, data_only=True)
def lfs_table(sn):
    ws = wbs[sn]
    rows = list(ws.iter_rows(values_only=True))
    out = {}
    for r in rows[7:]:
        if r and r[2] is not None:
            y = str(r[2]).split("[")[0].strip()
            est = num(r[5])
            lo = num(r[6]); hi = num(r[7]); rate = num(r[8])
            out[y] = (est, lo, hi, rate)
    return out

lfs_all = lfs_table("Table-1")
lfs_o3 = lfs_table("Table-2")
lfs_o7 = lfs_table("Table-3")
print("LFS years", len(lfs_all), len(lfs_o3), len(lfs_o7))
ratios = []
for y in sorted(lfs_o7):
    if y in lfs_o3 and lfs_o3[y][0] and lfs_o7[y][0]:
        ratios.append((y, lfs_o7[y][0] / lfs_o3[y][0]))
print("over7/over3 ratios:")
for y, r in ratios:
    print(" ", y, round(r, 3))
vals = [r for _, r in ratios]
print("ratio min max median", min(vals), max(vals), statistics.median(vals))

print("=== RIDDOR vs LFS annual ===")
for y in order3:
    if y in lfs_o7:
        rd = num(t3e[y][6])
        rd_o7 = num(t3e[y][9])
        rd_o3 = num(t3e[y][8])
        emp = t3e[y]
        print(y, "RIDDOR", rd, "o3", rd_o3, "o7", rd_o7, "| LFS all", lfs_all.get(y, (None,))[0], "o3", lfs_o3.get(y, (None,))[0], "o7", lfs_o7[y][0],
              "| tot/LFS_o7", round(rd / lfs_o7[y][0] * 100, 1) if lfs_o7[y][0] else None)

# counterfactual 2011/12 -> 2012/13
maj11 = num(t3e["2011/12"][7]); o3_11 = num(t3e["2011/12"][8])
for label, ratio in [("median_all", statistics.median(vals)), ("min", min(vals)), ("max", max(vals)),
                     ("recent_2023_25", (145 + 124 + 130) / (206 + 188 + 183))]:
    cf = maj11 + ratio * o3_11
    print("CF", label, round(ratio, 4), "cf2011", round(cf), "obs2012", num(t3e["2012/13"][6]),
          "pred change %", pct(num(t3e["2011/12"][6]), round(cf)),
          "residual % vs obs", pct(round(cf), num(t3e["2012/13"][6])))

# major list 1996/97 counterfactual
print("1995/96 major share", round(16568 / 147150 * 100, 2), "expected major 1996/97 at 1995 share", round(16568 / 147150 * 155250),
      "observed", 27964)

# 1985->1986/87 ratio
print("1986/87 total/major", 179706 / 20695, "1985 major 13175 * ratio", round(13175 * 179706 / 20695))

# trend slopes log-linear
def slope(ys, vals):
    xs = list(range(len(ys)))
    ly = [math.log(v) for v in vals]
    n = len(xs)
    mx = sum(xs) / n; my = sum(ly) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_t = sum((y - my) ** 2 for y in ly)
    ss_r = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ly))
    return round((math.exp(b) - 1) * 100, 2), round(1 - ss_r / ss_t, 3)

def series(y0, y1, src, coli, exclude=()):
    ys = [y for y in src if y0 <= (y if "/" in y else y) and False]
    return ys

yrs = order1
print("trend fatal workers 1981-2025/26", slope([y for y in yrs if y >= "1981" and y != "2000/01"], [num(t1[y][5]) for y in yrs if y >= "1981" and y != "2000/01"]))
w_years = [y for y in yrs if y >= "1981"]
print("trend fatal workers 1981-2025/26 (all)", slope(w_years, [num(t1[y][5]) for y in w_years]))
print("trend fatal workers 1981-2025/26 excl pandemic", slope([y for y in w_years if y not in ("2020/21", "2021/22")], [num(t1[y][5]) for y in w_years if y not in ("2020/21", "2021/22")]))
print("trend fatal employees 1974-2025/26", slope(yrs, [num(t1[y][6]) for y in yrs]))
print("trend fatal employees 1981-2025/26", slope(w_years, [num(t1[y][6]) for y in w_years]))
print("trend fatal rate 1981-2025/26", slope(w_years, [num(t1[y][8]) for y in w_years]))
print("trend fatal rate 1981-2025/26 excl pandemic", slope([y for y in w_years if y not in ("2020/21", "2021/22")], [num(t1[y][8]) for y in w_years if y not in ("2020/21", "2021/22")]))
print("trend fatal rate 1981-2025/26 excl 24/25,25/26", slope([y for y in w_years if y <= "2023/24"], [num(t1[y][8]) for y in w_years if y <= "2023/24"]))

y3 = order3
seg3a = [y for y in y3 if "1986/87" <= y <= "2011/12"]
seg3b = [y for y in y3 if y >= "2012/13"]
seg3c = [y for y in y3 if y >= "2014/15"]
seg3c_np = [y for y in seg3c if y not in ("2020/21", "2021/22")]
seg3c_early = [y for y in seg3c if y <= "2023/24"]
print("trend nonfatal total 1986/87-2011/12", slope(seg3a, [num(t3e[y][6]) for y in seg3a]))
print("trend nonfatal rate 1986/87-2011/12", slope(seg3a, [num(t3e[y][10]) for y in seg3a]))
print("trend nonfatal total 2012/13-2025/26", slope(seg3b, [num(t3e[y][6]) for y in seg3b]))
print("trend nonfatal total 2014/15-2025/26", slope(seg3c, [num(t3e[y][6]) for y in seg3c]))
print("trend nonfatal total 2014/15-2025/26 excl pandemic", slope(seg3c_np, [num(t3e[y][6]) for y in seg3c_np]))
print("trend nonfatal total 2014/15-2023/24", slope(seg3c_early, [num(t3e[y][6]) for y in seg3c_early]))
print("trend nonfatal rate 2014/15-2025/26", slope(seg3c, [num(t3e[y][10]) for y in seg3c]))
print("trend nonfatal rate 2014/15-2023/24", slope(seg3c_early, [num(t3e[y][10]) for y in seg3c_early]))
print("change nonfatal 2014/15-2023/24", pct(num(t3e["2014/15"][6]), num(t3e["2023/24"][6])), "rate", pct(num(t3e["2014/15"][10]), num(t3e["2023/24"][10])))
print("change fatal 2014/15-2023/24", pct(num(t1["2014/15"][5]), num(t1["2023/24"][5])), "rate", pct(num(t1["2014/15"][8]), num(t1["2023/24"][8])))
print("change public 2014/15-2023/24", pct(num(t2["2014/15"][3]), num(t2["2023/24"][3])))
print("change nonfatal 2019/20-2025/26", pct(num(t3e["2019/20"][6]), num(t3e["2025/26"][6])))
print("change nonfatal 2014/15-2019/20", pct(num(t3e["2014/15"][6]), num(t3e["2019/20"][6])))
print("change fatal 2014/15-2019/20", pct(num(t1["2014/15"][5]), num(t1["2019/20"][5])))
print("change public 2014/15-2019/20", pct(num(t2["2014/15"][3]), num(t2["2019/20"][3])))

# public period test
def t2sum(y):
    r = t2[y]
    return num(r[3]), num(r[10]), num(r[3]) - num(r[10])
for y in ["1995/96", "1996/97", "2013/14", "2014/15", "2015/16", "2019/20", "2020/21", "2025/26"]:
    print("public", y, t2sum(y))
print("1996/97 svc share", round(num(t2["1996/97"][10]) / num(t2["1996/97"][3]) * 100, 1), "1995/96", round(num(t2["1995/96"][10]) / num(t2["1995/96"][3]) * 100, 1))
print("average svc share 96/97-13/14", round(statistics.mean(num(t2[y][10]) / num(t2[y][3]) * 100 for y in order2 if "1996/97" <= y <= "2013/14"), 1))
print("average svc share 2014/15-25/26", round(statistics.mean(num(t2[y][10]) / num(t2[y][3]) * 100 for y in order2 if y >= "2014/15"), 1))
print("average svc share 81-95/96", round(statistics.mean(num(t2[y][10]) / num(t2[y][3]) * 100 for y in order2 if y <= "1995/96"), 1))
print("nonsvc 2013/14 -> 2014/15", num(t2["2013/14"][3]) - num(t2["2013/14"][10]), num(t2["2014/15"][3]) - num(t2["2014/15"][10]))
print("svc 2013/14 -> 2014/15", num(t2["2013/14"][10]), num(t2["2014/15"][10]), pct(num(t2["2013/14"][10]), num(t2["2014/15"][10])))
wb.close(); wbs.close()
