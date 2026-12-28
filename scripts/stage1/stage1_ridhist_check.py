# -*- coding: utf-8 -*-
"""Stage 1 data check for round-024 P2: HSE RIDHIST 1974-2025/26 measurement audit.

Reads the frozen workbook copy in 阶段1-B-RIDDOR长序列测量审计/_cache/hse_ridhist.xlsx
and asserts the headline numbers and structural facts used in the stage 1 brief.
"""
import hashlib
import json
import re
from pathlib import Path

import openpyxl

BASE = Path(__file__).resolve().parent
PROJ = BASE.parents[2] / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
XLSX = PROJ / "_cache" / "hse_ridhist.xlsx"
OUT = PROJ / "stage1_ridhist_check.json"

checks = []


def chk(cond, name, detail=None):
    checks.append({
        "assert": name,
        "pass": bool(cond),
        "detail": None if detail is None else str(detail)[:400],
    })
    if not cond:
        print("FAIL:", name, "|", detail)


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


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- file & structure
chk(XLSX.exists(), "file exists")
chk(XLSX.stat().st_size == 256597, "file size 256,597 bytes", XLSX.stat().st_size)
chk(sha256(XLSX) == "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0",
    "sha256 matches frozen manifest hash", sha256(XLSX))

wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
chk(wb.sheetnames == ["Contents", "Guidance", "Notes", "Background information", "Table 1", "Table 2", "Table 3"],
    "seven sheets in expected order", wb.sheetnames)

contents = [str(r[0]) for r in wb["Contents"].iter_rows(values_only=True) if r and r[0]]
chk(any("19 November" in c for c in contents), "Contents states published 19 November",
    [c for c in contents if "November" in c])
chk(any("RIDHIST" in c for c in contents), "Contents title mentions RIDHIST")
chk(any("Reporting of Injuries" in c for c in contents), "Contents source line mentions Reporting of Injuries")

# ---------------------------------------------------------------- Table 1
t1_rows = [r for r in wb["Table 1"].iter_rows(values_only=True)]
t1 = {}
order_t1 = []
for r in t1_rows[8:]:
    if len(r) > 2 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        y = clean_year(r[0])
        order_t1.append(y)
        t1[y] = r
chk(len(t1) == 52, "Table 1 All industries rows = 52", len(t1))
chk(order_t1[0] == "1974" and order_t1[-1] == "2025/26", "Table 1 covers 1974 to 2025/26", (order_t1[0], order_t1[-1]))
chk(str(t1_rows[8][0]).strip() == "1974" and str(t1["2025/26"][0]).strip().startswith("2025/26p")
    and str(t1["2024/25"][0]).strip().startswith("2024/25r"),
    "Table 1 marks 2025/26 provisional p and 2024/25 revised r",
    (t1_rows[8][0], t1["2024/25"][0], t1["2025/26"][0]))


def t1v(y, i):
    return num(t1[y][i])


chk(t1v("1974", 6) == 651, "Table 1 1974 employees fatal = 651", t1v("1974", 6))
chk(num(t1["1974"][5]) is None and num(t1["1974"][7]) is None and num(t1["1974"][8]) is None,
    "Table 1 1974 workers/self-employed/rate unavailable [x]")
chk(t1v("1981", 5) == 495 and t1v("1981", 6) == 441 and t1v("1981", 7) == 54,
    "Table 1 1981 workers 495 = employees 441 + self-employed 54", (t1v("1981", 5), t1v("1981", 6), t1v("1981", 7)))
chk(t1v("1981", 8) == 2.1, "Table 1 1981 fatal rate per 100k workers = 2.1", t1v("1981", 8))
for y, v, rate in [("2011/12", 171, 0.58), ("2012/13", 150, 0.5), ("2013/14", 136, 0.45),
                   ("2014/15", 142, 0.46), ("2019/20", 113, 0.34), ("2020/21", 145, 0.44),
                   ("2021/22", 123, 0.38), ("2022/23", 136, 0.41), ("2023/24", 138, 0.42),
                   ("2024/25", 128, 0.38), ("2025/26", 126, 0.37)]:
    chk(t1v(y, 5) == v and t1v(y, 8) == rate, f"Table 1 {y} fatal workers {v} rate {rate}",
        (t1v(y, 5), t1v(y, 8)))
chk(t1v("2025/26", 6) == 86 and t1v("2025/26", 7) == 40,
    "Table 1 2025/26 employees 86 + self-employed 40 = workers 126",
    (t1v("2025/26", 6), t1v("2025/26", 7)))

chk(pct(651, 126) == -80.65, "1974 -> 2025/26 fatal change -80.65%", pct(651, 126))
chk(pct(495, 126) == -74.55, "1981 -> 2025/26 fatal change -74.55%", pct(495, 126))
chk(pct(171, 126) == -26.32, "2011/12 -> 2025/26 fatal change -26.32%", pct(171, 126))
chk(pct(142, 126) == -11.27, "2014/15 -> 2025/26 fatal change -11.27%", pct(142, 126))

# workers = employees + self-employed whenever both numeric
mismatch = []
for y in order_t1:
    w, e, s = t1v(y, 5), t1v(y, 6), t1v(y, 7)
    if w is not None and e is not None and s is not None and w != e + s:
        mismatch.append((y, w, e, s))
chk(not mismatch, "Table 1 workers = employees + self-employed for all years with components", mismatch[:5])

# fatal workers sum 2014/15 to 2024/25
win = ["2014/15", "2015/16", "2016/17", "2017/18", "2018/19", "2019/20", "2020/21",
       "2021/22", "2022/23", "2023/24", "2024/25"]
chk(sum(t1v(y, 5) for y in win) == 1497, "Table 1 fatal workers 2014/15-2024/25 sum = 1,497",
    sum(t1v(y, 5) for y in win))
chk(sum(t1v(y, 5) for y in ["2014/15", "2015/16", "2016/17", "2017/18", "2018/19",
                            "2019/20", "2020/21", "2021/22", "2022/23", "2023/24"]) == 1369,
    "Table 1 fatal workers 2014/15-2023/24 sum = 1,369",
    sum(t1v(y, 5) for y in win[:-1]))

# regulation / classification / denominator codes in Table 1
def norm_code(v):
    s = str(v).strip()
    m = re.match(r"^\(\s*([a-o])\s*\)$", s)
    return f"({m.group(1)})" if m else s


def code_span(rows_dict, order, col):
    spans = []
    prev = None
    for y in order:
        c = norm_code(rows_dict[y][col])
        if c != prev:
            spans.append((y, c))
            prev = c
    return spans

t1_reg = code_span(t1, order_t1, 2)
chk([s[0] for s in t1_reg] == ["1974", "1981", "1986/87", "1996/97", "2012/13", "2013/14", "2014/15"],
    "Table 1 regulation codes switch at the seven period boundaries in Background Table A",
    t1_reg)
t1_sic = code_span(t1, order_t1, 3)
chk([s[0] for s in t1_sic] == ["1974", "1981", "1991/92", "2001/02", "2004/05"],
    "Table 1 industry classification codes switch at h/i/j/k/l boundaries",
    t1_sic)
t1_den = code_span(t1, order_t1, 4)
chk([s[0] for s in t1_den] == ["1974", "1981", "2004/05"],
    "Table 1 employment source codes switch at m/n/o boundaries", t1_den)
chk(all(num(t1[y][8]) is None for y in order_t1 if y in [str(x) for x in range(1974, 1981)]),
    "Table 1 fatal rate unavailable 1974-1980 [x]")

# Table 1 industry sum vs All industries (workers) for later years
t1_ind = {}
for r in t1_rows[8:]:
    if len(r) > 8 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        continue
    if len(r) > 8 and r[0] is not None and r[1] is not None:
        y = clean_year(r[0])
        w = num(r[5])
        if w is not None:
            t1_ind.setdefault(y, []).append((str(r[1]).strip(), w))
diff_hist = {}
for y in order_t1:
    tot = t1v(y, 5)
    parts = t1_ind.get(y)
    if tot is not None and parts:
        d = tot - sum(v for _, v in parts)
        diff_hist[y] = d
big = {y: d for y, d in diff_hist.items() if abs(d) > 1}
chk(not big, "Table 1 industry rows sum to All industries within 1 for every year", big)
chk(len(diff_hist) == 45 and "1974" not in diff_hist and "1981" in diff_hist,
    "Table 1 industry rows exist from 1981 (45 years checked; 1974-1980 no industry detail)",
    len(diff_hist))

# ---------------------------------------------------------------- Table 2
t2_rows = [r for r in wb["Table 2"].iter_rows(values_only=True)]
t2 = {}
for r in t2_rows[7:]:
    if r and r[0] is not None:
        t2[clean_year(r[0])] = r
chk(len(t2) == 45, "Table 2 rows = 45 (1981 to 2025/26)", len(t2))
ky2 = list(t2.keys())
chk(ky2[0] == "1981" and ky2[-1] == "2025/26", "Table 2 covers 1981 to 2025/26", (ky2[0], ky2[-1]))
chk(num(t2["1981"][3]) == 71 and num(t2["2025/26"][3]) == 104,
    "Table 2 public fatal 1981 = 71, 2025/26 = 104", (t2["1981"][3], t2["2025/26"][3]))
chk(pct(71, 104) == 46.48, "public fatal 1981 -> 2025/26 change +46.48%", pct(71, 104))
chk(num(t2["1995/96"][3]) == 86 and num(t2["1996/97"][3]) == 367,
    "Table 2 public fatal 1995/96 = 86, 1996/97 = 367 (railway public deaths added)",
    (t2["1995/96"][3], t2["1996/97"][3]))
chk(pct(86, 367) == 326.74, "public fatal 1995/96 -> 1996/97 change +326.74%", pct(86, 367))
chk(num(t2["2014/15"][3]) == 127 and num(t2["2015/16"][3]) == 120,
    "Table 2 public fatal 2014/15 = 127, 2015/16 = 120 (CQC deaths removed)",
    (t2["2014/15"][3], t2["2015/16"][3]))
chk(pct(127, 120) == -5.51, "public fatal 2014/15 -> 2015/16 change -5.51%", pct(127, 120))
t2_bad = []
for y, r in t2.items():
    total = num(r[3])
    vals = [num(x) for x in r[4:] if num(x) is not None]
    if total is not None and vals and sum(vals) != total:
        t2_bad.append((y, total, sum(vals)))
chk(not t2_bad, "Table 2 industry columns sum exactly to total in all 45 years", t2_bad[:5])

# ---------------------------------------------------------------- Table 3
t3_rows = [r for r in wb["Table 3"].iter_rows(values_only=True)]
t3 = {}
for r in t3_rows[8:]:
    if len(r) > 8 and r[0] is not None and str(r[0]).strip() == "Employee" and r[2] is not None \
            and str(r[2]).strip().lower().startswith("all industries"):
        t3[clean_year(r[1])] = r
chk(len(t3) == 52, "Table 3 employee All industries rows = 52", len(t3))
k3 = list(t3.keys())
chk(k3[0] == "1974" and k3[-1] == "2025/26", "Table 3 covers 1974 to 2025/26", (k3[0], k3[-1]))


def t3v(y, i):
    return num(t3[y][i])


chk(t3v("1974", 6) == 336722, "Table 3 1974 non-fatal = 336,722", t3v("1974", 6))
chk(t3v("1981", 6) == 12316 and t3v("1985", 6) == 13175, "Table 3 1981 = 12,316 and 1985 = 13,175",
    (t3v("1981", 6), t3v("1985", 6)))
chk(t3v("1986/87", 6) == 179706 and t3v("1986/87", 7) == 20695 and t3v("1986/87", 8) == 159011,
    "Table 3 1986/87 total 179,706 = major 20,695 + over-3-day 159,011",
    (t3v("1986/87", 6), t3v("1986/87", 7), t3v("1986/87", 8)))
chk(round((179706 - 13175) / 13175 * 100.0, 1) == 1264.0,
    "1985 -> 1986/87 non-fatal change +1,264.0% (1 dp)", round((179706 - 13175) / 13175 * 100.0, 1))
chk(t3v("1995/96", 6) == 147150 and t3v("1995/96", 7) == 16568 and t3v("1995/96", 8) == 130582,
    "Table 3 1995/96 total 147,150 = 16,568 major + 130,582 over-3-day",
    (t3v("1995/96", 6), t3v("1995/96", 7), t3v("1995/96", 8)))
chk(t3v("1996/97", 6) == 155250 and t3v("1996/97", 7) == 27964 and t3v("1996/97", 8) == 127286,
    "Table 3 1996/97 total 155,250 = 27,964 major + 127,286 over-3-day",
    (t3v("1996/97", 6), t3v("1996/97", 7), t3v("1996/97", 8)))
chk(pct(147150, 155250) == 5.5, "1995/96 -> 1996/97 total change +5.50%", pct(147150, 155250))
chk(pct(16568, 27964) == 68.78, "1995/96 -> 1996/97 major change +68.78%", pct(16568, 27964))
chk(t3v("2011/12", 6) == 111299 and t3v("2011/12", 7) == 22094 and t3v("2011/12", 8) == 89205
    and t3v("2011/12", 10) == 443, "Table 3 2011/12 total 111,299, major 22,094, over-3-day 89,205, rate 443",
    (t3v("2011/12", 6), t3v("2011/12", 7), t3v("2011/12", 8), t3v("2011/12", 10)))
chk(t3v("2012/13", 6) == 79166 and t3v("2012/13", 7) == 19910 and t3v("2012/13", 9) == 59256
    and t3v("2012/13", 10) == 314, "Table 3 2012/13 total 79,166, major 19,910, over-7-day 59,256, rate 314",
    (t3v("2012/13", 6), t3v("2012/13", 7), t3v("2012/13", 9), t3v("2012/13", 10)))
chk(pct(111299, 79166) == -28.87, "2011/12 -> 2012/13 total change -28.87%", pct(111299, 79166))
chk(pct(22094, 19910) == -9.89, "2011/12 -> 2012/13 major change -9.89%", pct(22094, 19910))
chk(t3v("2013/14", 6) == 77546 and t3v("2013/14", 7) == 18822 and t3v("2013/14", 9) == 58724
    and t3v("2013/14", 10) == 303, "Table 3 2013/14 total 77,546, major 18,822, over-7-day 58,724, rate 303",
    (t3v("2013/14", 6), t3v("2013/14", 7), t3v("2013/14", 9), t3v("2013/14", 10)))
chk(t3v("2014/15", 6) == 75919 and t3v("2014/15", 7) == 18047 and t3v("2014/15", 9) == 57872
    and t3v("2014/15", 10) == 292, "Table 3 2014/15 total 75,919, specified 18,047, over-7-day 57,872, rate 292",
    (t3v("2014/15", 6), t3v("2014/15", 7), t3v("2014/15", 9), t3v("2014/15", 10)))
chk(pct(77546, 75919) == -2.1, "2013/14 -> 2014/15 total change -2.10%", pct(77546, 75919))
chk(pct(18822, 18047) == -4.12, "2013/14 -> 2014/15 major/specified change -4.12%", pct(18822, 18047))
for y, v in [("2019/20", 65543), ("2020/21", 51229), ("2021/22", 62481), ("2022/23", 61406),
             ("2023/24", 62410), ("2024/25", 59931), ("2025/26", 58298)]:
    chk(t3v(y, 6) == v, f"Table 3 {y} non-fatal total {v}", t3v(y, 6))
chk(t3v("2025/26", 7) == 16929 and t3v("2025/26", 9) == 41369 and t3v("2025/26", 10) == 203,
    "Table 3 2025/26 specified 16,929, over-7-day 41,369, rate 203",
    (t3v("2025/26", 7), t3v("2025/26", 9), t3v("2025/26", 10)))
chk(pct(111299, 58298) == -47.62, "2011/12 -> 2025/26 non-fatal change -47.62%", pct(111299, 58298))
chk(pct(75919, 58298) == -23.21, "2014/15 -> 2025/26 non-fatal change -23.21%", pct(75919, 58298))

# closure: total == major + over-3-day (1986/87-2011/12), total == major for 1981-1985,
#          total == major + over-7-day (2012/13 onward)
close_bad = []
for y in k3:
    total = t3v(y, 6)
    if total is None:
        continue
    if y in [str(x) for x in range(1981, 1986)]:
        if t3v(y, 7) != total:
            close_bad.append((y, "1981-85 major!=total", total, t3v(y, 7)))
    elif "1986/87" <= y <= "2011/12" and y not in ("2001/02",):
        if t3v(y, 7) is not None and t3v(y, 8) is not None and t3v(y, 7) + t3v(y, 8) != total:
            close_bad.append((y, "major+over3", total, t3v(y, 7) + t3v(y, 8)))
    elif y >= "2012/13":
        if t3v(y, 7) is not None and t3v(y, 9) is not None and t3v(y, 7) + t3v(y, 9) != total:
            close_bad.append((y, "major+over7", total, t3v(y, 7) + t3v(y, 9)))
chk(not close_bad, "Table 3 total closes with its reported components in every applicable year", close_bad[:5])
chk(t3v("1986/87", 8) is not None and t3v("2011/12", 8) is not None and t3v("2011/12", 9) is None,
    "over-3-day column populated through 2011/12, over-7-day from 2012/13")

# Table 3 code transitions
t3_reg = code_span(t3, k3, 3)
chk([s[0] for s in t3_reg] == ["1974", "1981", "1986/87", "1996/97", "2012/13", "2013/14", "2014/15"],
    "Table 3 regulation codes switch at the seven boundaries", t3_reg)
t3_sic = code_span(t3, k3, 4)
chk([s[0] for s in t3_sic] == ["1974", "1981", "1991/92", "2001/02", "2004/05"],
    "Table 3 industry classification codes switch at h/i/j/k/l boundaries", t3_sic)
t3_den = code_span(t3, k3, 5)
chk([s[0] for s in t3_den] == ["1974", "1981", "2004/05"],
    "Table 3 employment source codes switch at m/n/o boundaries", t3_den)

# self-employed component in Table 3 exists from 1981
se = [clean_year(r[1]) for r in t3_rows[8:] if r and str(r[0]).strip() == "Self-employed"]
chk(len(set(se)) >= 40 and "1981" in se and "2025/26" in se,
    "Table 3 self-employed series exists from 1981 onwards", len(set(se)))

# ---------------------------------------------------------------- Background & Notes text
bg = [r for r in wb["Background information"].iter_rows(values_only=True)]
bg_map = {}
for r in bg:
    if r and r[0] is not None and re.match(r"\(\s*[a-o]\s*\)", str(r[0]).strip()):
        code = str(r[0]).strip()
        code = "(" + code.strip("() ").replace(" ", "") + ")"
        bg_map.setdefault(code, []).append([str(x) if x is not None else "" for x in r[:4]])
for code, period in [("(a)", "1974-1980"), ("(b)", "1981-1985"), ("(c)", "1986/87-1995/96"),
                     ("(d)", "1996/97-2011/12"), ("(e)", "2012/13"), ("(f)", "2013/14"),
                     ("(g)", "2014/15 - date")]:
    rows_ = bg_map.get(code, [])
    chk(rows_ and period.replace(" ", "") in rows_[0][1].replace(" ", ""),
        f"Background Table A {code} covers {period}", rows_[:1])
chk(any("7 days" in x for x in bg_map.get("(e)", [[""]])[0]), "(e) row states over 7 days threshold")
chk(any("1st October 2013" in x for x in bg_map.get("(f)", [[""]])[0]),
    "(f) row states RIDDOR 2013 introduced 1 October 2013")
for code, sic in [("(h)", "1974"), ("(i)", "SIC 1980"), ("(j)", "SIC 1992"), ("(l)", "SIC 2007")]:
    rows_ = bg_map.get(code, [])
    chk(rows_ and any(sic in x for x in rows_[0]), f"Background Table B {code} mentions {sic}", rows_[:1])
chk(any("Workforce Jobs" in x for x in bg_map.get("(n)", [[""]])[0]),
    "Background Table D (n) mentions Workforce Jobs")
chk(any("Annual Population Survey" in x or "APS" in x for x in bg_map.get("(o)", [[""]])[0]),
    "Background Table D (o) mentions Annual Population Survey / APS")

notes = "\n".join(str(r[1]) for r in wb["Notes"].iter_rows(values_only=True) if len(r) > 1 and r[1])
for sub, label in [
    ("Figures for 2025/26 are at this stage provisional", "Note 1 provisional 2025/26"),
    ("Data for 2012/13 and later excludes non-fatal injuries to employees on railways", "Note 2 excludes railway non-fatal injuries"),
    ("excludes non-fatal injuries to employees in workplaces enforced by the Office for Nuclear Regulation", "Note 4 excludes ONR workplaces from 2024/25"),
    ("The criteria for reporting has changed during this period", "Note 5 reporting criteria changed over time"),
    ("The total number of reported non-fatal injuries is the sum of the number of major/specified injuries and the number of over-3-day/over-7-day injuries", "Note 13 total = major/specified + over-3/7-day"),
    ("changed the threshold for reporting non-fatal injuries from over 3-days absence to over 7-days absence", "Note 15 threshold changed from over 3 to over 7 days"),
    ("great care needs to be taken when comparing estimates of non-fatal injury over time", "Note 16 caution comparing non-fatal injuries"),
    ("Rates of non-fatal injury in table 3 are presented for employees only", "Note 17 non-fatal rates employees only"),
    ("affected by the impacts of the coronavirus pandemic", "Note 19 pandemic impacts 2020/21 and 2021/22"),
    ("excludes deaths to 'patients and service users'", "Note 21 CQC deaths excluded from 2015/16"),
]:
    chk(sub.lower() in notes.lower(), label, None)

wb.close()

summary = {
    "script": str(Path(__file__).resolve()),
    "source_workbook": str(XLSX),
    "source_sha256": sha256(XLSX),
    "total_checks": len(checks),
    "passed": sum(1 for c in checks if c["pass"]),
    "failed": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
}
OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("TOTAL", summary["total_checks"], "PASSED", summary["passed"], "FAILED", summary["failed"])
print("OUT", OUT, OUT.stat().st_size)
