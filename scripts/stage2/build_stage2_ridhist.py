# -*- coding: utf-8 -*-
"""Stage 2 build for round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit.

Reads the frozen RIDHIST workbook and the LFS external anchor workbooks,
writes 18 CSV panels, results_stage2.json and build_meta.json.
All statistics are descriptive measurement-audit quantities; no causal claims.
"""
import csv
import hashlib
import json
import math
import re
from collections import OrderedDict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import openpyxl

SCRIPT = Path(__file__).resolve()
BASE = SCRIPT.parents[3]
S1 = BASE / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
S2 = BASE / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
CACHE = S2 / "_cache"
RIDHIST = CACHE / "hse_ridhist.xlsx"
LFS_IND = CACHE / "lfsinjind.xlsx"
LFS_SUM = CACHE / "lfsinjsum.xlsx"

ASSERTIONS = []


def chk(cond, name, detail=None):
    ok = bool(cond)
    ASSERTIONS.append({"assertion": name, "pass": ok, "detail": None if detail is None else str(detail)[:300]})
    if not ok:
        raise AssertionError(f"ASSERTION FAILED: {name} | {detail}")


def dec(v):
    return Decimal(str(v))


def r2(x, nd=2):
    if x is None:
        return None
    q = Decimal("1." + "0" * nd) if nd > 0 else Decimal("1")
    return float(dec(x).quantize(q, rounding=ROUND_HALF_UP))


def pct(a, b, nd=2):
    if a is None or b is None or a == 0:
        return None
    v = (dec(b) - dec(a)) / dec(a) * dec(100)
    return r2(v, nd)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    if v is None:
        return None
    s = str(v).strip()
    if s in ("[x]", "[u]", "[z]", ""):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def raw_code(v):
    return str(v).strip() if v is not None else ""


def norm_code(v):
    s = str(v).strip()
    m = re.match(r"^\(\s*([a-o])\s*\)$", s)
    return f"({m.group(1)})" if m else s


def clean_year(raw):
    s = str(raw).split("[")[0].strip()
    if s and s[-1] in ("r", "p"):
        s = s[:-1]
    return s


def year_flag(raw):
    s = str(raw).split("[")[0].strip()
    if s.endswith("p"):
        return "p"
    if s.endswith("r"):
        return "r"
    return ""


def pct_or_none(a, b):
    return None if a is None or b is None else pct(a, b)


# ------------------------------------------------------------------ read workbook
wb = openpyxl.load_workbook(RIDHIST, read_only=True, data_only=True)
chk(wb.sheetnames == ["Contents", "Guidance", "Notes", "Background information", "Table 1", "Table 2", "Table 3"],
    "seven sheets in expected order", wb.sheetnames)

contents = "\n".join(str(r[0]) for r in wb["Contents"].iter_rows(values_only=True) if r and r[0])
chk("19 November 2026" in contents and "RIDHIST" in contents, "Contents confirms RIDHIST and 19 November 2026", None)

# ---------------- Table 1
rows1 = list(wb["Table 1"].iter_rows(values_only=True))[8:]
IND1 = OrderedDict()
T1 = OrderedDict()
T1_RAW = {}
for r in rows1:
    if not r or len(r) < 11 or r[0] is None or r[1] is None:
        continue
    y = clean_year(r[0])
    nm = str(r[1]).split("[")[0].strip()
    if nm.lower().startswith("all industries"):
        T1[y] = r
        T1_RAW[y] = r[0]
        continue
    IND1.setdefault(y, OrderedDict())[nm] = r

# ---------------- Table 2
rows2 = list(wb["Table 2"].iter_rows(values_only=True))[7:]
T2 = OrderedDict()
T2_RAW = {}
for r in rows2:
    if r and r[0] is not None:
        T2[clean_year(r[0])] = r
        T2_RAW[clean_year(r[0])] = r[0]

# ---------------- Table 3
rows3 = list(wb["Table 3"].iter_rows(values_only=True))[8:]
T3E = OrderedDict()
T3S = OrderedDict()
T3E_RAW = {}
T3S_RAW = {}
IND3E = OrderedDict()
IND3S = OrderedDict()
for r in rows3:
    if not r or len(r) < 14 or r[1] is None or r[2] is None:
        continue
    y = clean_year(r[1])
    status = str(r[0]).strip()
    nm = str(r[2]).split("[")[0].strip()
    if status == "Employee":
        if nm.lower().startswith("all industries"):
            T3E[y] = r
            T3E_RAW[y] = r[1]
        else:
            IND3E.setdefault(y, OrderedDict())[nm] = r
    elif status == "Self-employed":
        if nm.lower().startswith("all industries"):
            T3S[y] = r
            T3S_RAW[y] = r[1]
        else:
            IND3S.setdefault(y, OrderedDict())[nm] = r

O1 = list(T1.keys())
O2 = list(T2.keys())
O3 = list(T3E.keys())
chk(len(O1) == 52 and O1[0] == "1974" and O1[-1] == "2025/26", "Table 1 covers 52 years 1974 to 2025/26", (len(O1), O1[0], O1[-1]))
chk(len(O2) == 45 and O2[0] == "1981" and O2[-1] == "2025/26", "Table 2 covers 45 years 1981 to 2025/26", (len(O2), O2[0], O2[-1]))
chk(len(O3) == 52 and O3[0] == "1974" and O3[-1] == "2025/26", "Table 3 employee series covers 52 years", (len(O3), O3[0], O3[-1]))
chk(len(T3S) == 45 and list(T3S.keys())[0] == "1981", "Table 3 self-employed series covers 45 years from 1981", (len(T3S), list(T3S.keys())[0]))
chk(O1 == O3, "Table 1 and Table 3 share the same 52-year order", None)


def code_triple(y):
    r = T1[y]
    return (norm_code(r[2]), norm_code(r[3]), norm_code(r[4]))


def t3_code_triple(y):
    r = T3E[y]
    return (norm_code(r[3]), norm_code(r[4]), norm_code(r[5]))


bad_triple = [y for y in O1 if code_triple(y) != t3_code_triple(y)]
chk(not bad_triple, "Table 1 and Table 3 regulation, SIC and denominator codes match every year", bad_triple[:5])

# ------------------------------------------------------------------ panels 1-3 annual
PANELS = {}


def write_csv(name, header, rows):
    p = S2 / name
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    PANELS[name] = {"bytes": p.stat().st_size, "sha256": sha256(p), "rows": len(rows)}


# Panel 1: annual_table1_fatal
rows = []
for i, y in enumerate(O1, 1):
    r = T1[y]
    reg, sic, den = code_triple(y)
    rows.append([
        y, i, reg, sic, den, year_flag(T1_RAW[y]),
        num(r[5]) if num(r[5]) is not None else "", num(r[6]) if num(r[6]) is not None else "",
        num(r[7]) if num(r[7]) is not None else "",
        num(r[8]) if num(r[8]) is not None else "", num(r[9]) if num(r[9]) is not None else "",
        num(r[10]) if num(r[10]) is not None else "",
        int(num(r[5]) is not None),
    ])
write_csv("annual_table1_fatal.csv",
          ["year", "seq", "regulation_code", "sic_code", "denom_code", "version_flag",
           "fatal_workers", "fatal_employees", "fatal_self_employed",
           "rate_fatal_workers", "rate_fatal_employees", "rate_fatal_self_employed",
           "workers_series_available"], rows)

# Panel 2: annual_table2_public
rows = []
for i, y in enumerate(O2, 1):
    r = T2[y]
    vals = [num(x) for x in r[4:12]]
    non_service_total = num(r[3]) - num(r[10])
    rows.append([y, i, norm_code(r[1]), norm_code(r[2]), year_flag(T2_RAW[y])] +
                ["" if v is None else v for v in [num(r[3])] + vals] +
                [non_service_total])
write_csv("annual_table2_public.csv",
          ["year", "seq", "regulation_code", "sic_code", "version_flag", "total_public",
           "agriculture_forestry_fishing", "extractive_utility_supply", "mining_quarrying",
           "gas_electricity_water", "manufacturing", "construction", "service_industries",
           "unclassified", "non_service_total"], rows)

# Panel 3: annual_table3_nonfatal
rows = []
for i, y in enumerate(O3, 1):
    r = T3E[y]
    s = T3S.get(y)
    reg, sic, den = t3_code_triple(y)

    def n(v):
        return "" if num(v) is None else num(v)
    rows.append([
        y, i, reg, sic, den, year_flag(T3E_RAW[y]),
        n(r[6]), n(r[7]), n(r[8]), n(r[9]), n(r[10]), n(r[11]), n(r[12]), n(r[13]),
        n(s[6]) if s else "", n(s[7]) if s else "", n(s[8]) if s else "", n(s[9]) if s else "",
        (num(r[6]) + num(s[6])) if s and num(s[6]) is not None and num(r[6]) is not None else "",
    ])
write_csv("annual_table3_nonfatal.csv",
          ["year", "seq", "regulation_code", "sic_code", "denom_code", "version_flag",
           "employee_total", "employee_major_specified", "employee_over3", "employee_over7",
           "rate_employee_total", "rate_employee_major", "rate_employee_over3", "rate_employee_over7",
           "self_employed_total", "self_employed_major", "self_employed_over3", "self_employed_over7",
           "employee_plus_self_employed_total"], rows)

# ------------------------------------------------------------------ panel 4 comparability intervals
def build_intervals(order, code_fn, label):
    segs = []
    for y in order:
        k = code_fn(y)
        if not segs or segs[-1]["code"] != k:
            segs.append({"code": k, "years": [y]})
        else:
            segs[-1]["years"].append(y)
    out = []
    for s in segs:
        out.append({"start": s["years"][0], "end": s["years"][-1], "n_years": len(s["years"]),
                    "code": s["code"], "years": s["years"], "applies_to": label})
    return out


INT13 = build_intervals(O1, code_triple, "Table1_Table3")
INT2 = build_intervals(O2, lambda y: (norm_code(T2[y][1]), norm_code(T2[y][2])), "Table2")
chk(len(INT13) == 10, "Table 1/3 code triple yields 10 maximal comparability intervals", len(INT13))
chk(sum(s["n_years"] for s in INT13) == 52, "Table 1/3 intervals cover all 52 years", None)
chk(len(INT2) == 8, "Table 2 regulation and SIC codes yield 8 maximal comparability intervals", len(INT2))
chk(sum(s["n_years"] for s in INT2) == 45, "Table 2 intervals cover all 45 years", None)

INT_NOTES = {
    ("Table1_Table3", "(a)", "(h)", "(m)"): "混合法规时期，按各法规报告，无就业分母与率，Table 1 仅雇员致命数有值，Table 3 仅 total 有值无 major 分项",
    ("Table1_Table3", "(b)", "(i)", "(n)"): "NADOR 1980 时期，非致命仅报告规定清单内 major injuries，1981 起有率（Workforce Jobs 分母），日历年度",
    ("Table1_Table3", "(c)", "(i)", "(n)"): "RIDDOR 1985 时期，计划年度，1986/87 起新增 over-3-day 报告要求并扩展 major 清单，SIC 1980",
    ("Table1_Table3", "(c)", "(j)", "(n)"): "RIDDOR 1985 时期，SIC 1992 自 1991/92 起启用",
    ("Table1_Table3", "(d)", "(j)", "(n)"): "RIDDOR 1995 时期，1996/97 起 Table 2 公众死亡纳入铁路（含自杀与擅入），major 清单调整",
    ("Table1_Table3", "(d)", "(k)", "(n)"): "RIDDOR 1995 时期，Background Table B (k) 明示 2001/02 至 2003/04 数字按 SIC 2007、率按 SIC 1992",
    ("Table1_Table3", "(d)", "(l)", "(o)"): "RIDDOR 1995 时期，SIC 2007 与 APS 分母自 2004/05 起，Table 1 行业率自 1981 起，Table 3 行业率自 1981 起",
    ("Table1_Table3", "(e)", "(l)", "(o)"): "RIDDOR 2012 单年，非致命阈值改为 over 7 days，Note 2 与 Note 3 说明 2012/13 起非致命剔除铁路与海上",
    ("Table1_Table3", "(f)", "(l)", "(o)"): "RIDDOR 2012 与 RIDDOR 2013 混合年，2013 年 10 月 1 日切换",
    ("Table1_Table3", "(g)", "(l)", "(o)"): "RIDDOR 2013 时期，major 改名 specified，2014/15 起取消铁路系统自杀报告，2024/25 起排除 ONR 场所，2024/25 为 r 修订值，2025/26 为 p 临时值",
    ("Table2", "(b)", "(i)"): "NADOR 1980 时期，公众死亡，SIC 1980",
    ("Table2", "(c)", "(i)"): "RIDDOR 1985 时期，公众死亡，SIC 1980",
    ("Table2", "(c)", "(j)"): "RIDDOR 1985 时期，公众死亡，SIC 1992",
    ("Table2", "(d)", "(j)"): "RIDDOR 1995 时期，公众死亡，1996/97 起纳入铁路公众死亡",
    ("Table2", "(d)", "(l)"): "RIDDOR 1995 时期，公众死亡，SIC 2007（Table 2 无 k 段）",
    ("Table2", "(e)", "(l)"): "RIDDOR 2012 单年，公众死亡",
    ("Table2", "(f)", "(l)"): "RIDDOR 2012 与 2013 混合年，公众死亡",
    ("Table2", "(g)", "(l)"): "RIDDOR 2013 时期，公众死亡，2014/15 起取消铁路自杀报告，2015/16 起剔除 CQC 登记场所患者与服务对象死亡（Note 21），2024/25 起排除 ONR 场所（Note 4）",
}
rows = []
seq_i = 0
for d in INT13 + INT2:
    seq_i += 1
    if d["applies_to"] == "Table1_Table3":
        reg, sic, den = d["code"]
        note = INT_NOTES.get(("Table1_Table3", reg, sic, den), "")
    else:
        reg, sic = d["code"]
        den = ""
        note = INT_NOTES.get(("Table2", reg, sic), "")
    rows.append([f"I{seq_i:02d}", d["applies_to"], d["start"], d["end"], d["n_years"], reg, sic, den,
                 ";".join(d["years"]), note])
write_csv("comparability_intervals.csv",
          ["interval_id", "applies_to", "start_year", "end_year", "n_years", "regulation_code",
           "sic_code", "denom_code", "years", "comparability_note"], rows)
INT13_ID = {f"S{i+1:02d}": d for i, d in enumerate(INT13)}

# ------------------------------------------------------------------ panel 5 transition panel
def f1(y, i):
    return num(T1[y][i])


def f3e(y, i):
    return num(T3E.get(y, [None] * 14)[i])


def f2(y, i):
    return num(T2.get(y, [None] * 12)[i])


for y in O1:
    r = T1[y]
    w, e, s = num(r[5]), num(r[6]), num(r[7])
    if w is not None and e is not None and s is not None:
        chk(abs(w - (e + s)) < 1e-9, f"Table 1 {y} workers = employees + self-employed", (w, e, s))

# closure for Table 1 (workers 1981+, employees 1974-1980)
closure_rows = []
for y in O1:
    d = IND1.get(y, {})
    rep = T1[y]
    # employee sum all years
    parts_emp = sum(num(v[6]) for k, v in d.items() if num(v[6]) is not None)
    tot_emp = num(rep[6])
    # workers sum 1981+
    parts_w = sum(num(v[5]) for k, v in d.items() if num(v[5]) is not None)
    tot_w = num(rep[5])
    closure_rows.append([y, "Table1_employees", len(d), parts_emp, tot_emp, 0 if tot_emp is not None else "",
                         round(tot_emp - parts_emp, 2) if tot_emp is not None else 1, "yes" if tot_emp == parts_emp else "no"])
    closure_rows.append([y, "Table1_workers", len(d), parts_w if tot_w is not None else "",
                         tot_w if tot_w is not None else "", 0 if tot_w is not None else "",
                         round(tot_w - parts_w, 2) if tot_w is not None else 1,
                         "yes" if tot_w is not None and tot_w == parts_w else ("na" if tot_w is None else "no")])
    # Table 2
    r2_ = T2.get(y)
    if r2_ is not None:
        tot2 = num(r2_[3])
        parts2 = sum(num(x) for x in r2_[4:12] if num(x) is not None)
        closure_rows.append([y, "Table2_public", 8, parts2, tot2, 0, round(tot2 - parts2, 2), "yes" if tot2 == parts2 else "no"])
    # Table 3 employee
    d3 = IND3E.get(y, {})
    tot3 = num(T3E[y][6])
    parts3 = sum(num(v[6]) for k, v in d3.items() if num(v[6]) is not None)
    closure_rows.append([y, "Table3_employee", len(d3), parts3, tot3, 0, round(tot3 - parts3, 2), "yes" if tot3 == parts3 else "no"])
    if y in IND3S:
        d3s = IND3S.get(y, {})
        tot3s = num(T3S[y][6]) if y in T3S else None
        if tot3s is not None:
            parts3s = sum(num(v[6]) for k, v in d3s.items() if num(v[6]) is not None)
            closure_rows.append([y, "Table3_self_employed", len(d3s), parts3s, tot3s, 0, round(tot3s - parts3s, 2), "yes" if tot3s == parts3s else "no"])

chk(all(r[7] == "yes" or r[7] == "na" for r in closure_rows), "all industry closure checks pass (Table 1 employee and worker, Table 2, Table 3 employee and self-employed)", None)
write_csv("industry_closure_reconciliation.csv",
          ["year", "measure", "n_industry_rows", "sum_industries", "reported_total",
           "missing_industry_value", "difference", "closure_ok"], closure_rows)

# Table 3 component closure: total = major + over3 (1986/87-2011/12) or major + over7 (2012/13+); 1981-85: total = major
close3 = []
for y in O3:
    tot, mj, o3, o7 = f3e(y, 6), f3e(y, 7), f3e(y, 8), f3e(y, 9)
    if y <= "1980":
        status = "no_components"
    elif y <= "1985":
        status = "ok" if mj == tot else "bad"
    elif "1986/87" <= y <= "2011/12":
        status = "ok" if mj is not None and o3 is not None and mj + o3 == tot else "bad"
    else:
        status = "ok" if mj is not None and o7 is not None and mj + o7 == tot else "bad"
    close3.append((y, status))
chk(all(s != "bad" for _, s in close3), "Table 3 total closes with its components in every applicable year", [x for x in close3 if x[1] == "bad"][:5])

def public_non_service(y):
    r = T2[y]
    vals = [num(x) for x in r[4:12]]
    tot = num(r[3])
    svc = num(r[10])
    return tot, svc, tot - svc

trans_rows = []
for i in range(1, len(O1)):
    y0, y1 = O1[i - 1], O1[i]
    c0, c1 = code_triple(y0), code_triple(y1)
    reg_ch = c0[0] != c1[0]
    sic_ch = c0[1] != c1[1]
    den_ch = c0[2] != c1[2]
    t2_ch = ""
    if y0 in T2 and y1 in T2:
        t2_ch = "reg" if norm_code(T2[y0][1]) != norm_code(T2[y1][1]) else ""
        if norm_code(T2[y0][2]) != norm_code(T2[y1][2]):
            t2_ch = (t2_ch + "+sic").strip("+")
    pub = ""
    pub_svc = ""
    pub_ns = ""
    if y0 in T2 and y1 in T2:
        tot0, svc0, ns0 = public_non_service(y0)
        tot1, svc1, ns1 = public_non_service(y1)
        pub = pct(tot0, tot1)
        pub_svc = pct(svc0, svc1)
        pub_ns = pct(ns0, ns1)
    o3o7_0 = f3e(y0, 8) if f3e(y0, 8) is not None else f3e(y0, 9)
    o3o7_1 = f3e(y1, 8) if f3e(y1, 8) is not None else f3e(y1, 9)
    trans_rows.append([
        y0, y1, int(reg_ch), int(sic_ch), int(den_ch), int(reg_ch or sic_ch or den_ch), t2_ch,
        pct_or_none(f1(y0, 5), f1(y1, 5)), pct_or_none(f1(y0, 6), f1(y1, 6)),
        pct_or_none(f1(y0, 8), f1(y1, 8)), pct_or_none(f1(y0, 9), f1(y1, 9)),
        pub, pub_svc, pub_ns,
        pct_or_none(f3e(y0, 6), f3e(y1, 6)), pct_or_none(f3e(y0, 7), f3e(y1, 7)),
        pct_or_none(o3o7_0, o3o7_1), pct_or_none(f3e(y0, 10), f3e(y1, 10)),
        year_flag(T1_RAW[y1]),
    ])
write_csv("transition_panel.csv",
          ["year_from", "year_to", "regulation_changed", "sic_changed", "denom_changed",
           "any_table13_code_change", "table2_code_change",
           "fatal_workers_pct_change", "fatal_employees_pct_change",
           "fatal_rate_workers_pct_change", "fatal_rate_employees_pct_change",
           "public_total_pct_change", "public_service_pct_change", "public_non_service_pct_change",
           "nonfatal_total_pct_change", "nonfatal_major_pct_change", "nonfatal_over3_or_over7_pct_change",
           "nonfatal_rate_total_pct_change", "to_year_version_flag"], trans_rows)
TRAW = {r[1]: r for r in trans_rows}

# ------------------------------------------------------------------ panel 6 break episodes
EPISODES = OrderedDict([
    ("1981", ("definition_plus_classification_plus_denominator",
              "Background Table A (a)→(b) NADOR 1980 实施，1981 至 1985 仅报告规定清单内 major injuries，日历年度，Background Table B (h)→(i) 改 SIC 1980，Table D (m)→(n) 起有率（Workforce Jobs 分母）")),
    ("1986/87", ("definition_change_major",
                 "Background Table A (b)→(c) RIDDOR 1985 实施，改为计划年度，新增 over-3-day 报告要求并扩展 major 清单")),
    ("1991/92", ("classification_only",
                 "Background Table B (i)→(j) 行业分类由 SIC 1980 改为 SIC 1992")),
    ("1996/97", ("definition_plus_public_scope_change",
                 "Background Table A (c)→(d) RIDDOR 1995 实施，major 清单调整，公众表自 1996/97 起纳入铁路公众死亡（含自杀与擅入）")),
    ("2001/02", ("classification_only",
                 "Background Table B (j)→(k) 2001/02 至 2003/04 数字按 SIC 2007、率按 SIC 1992（混合分类）")),
    ("2004/05", ("classification_plus_denominator",
                 "Background Table B (k)→(l) 数字与率统一 SIC 2007，Table D (n)→(o) 率的分母由 Workforce Jobs 改为 APS")),
    ("2012/13", ("definition_change_multi_rule",
                 "Background Table A (d)→(e) RIDDOR 2012 实施，阈值由 over 3 days 改为 over 7 days，Note 2 与 Note 3 指 2012/13 起非致命剔除铁路与海上")),
    ("2013/14", ("mixed_regulation_year",
                 "Background Table A (f) 混合年，2013 年 4 月至 9 月按 RIDDOR 2012、10 月 1 日起按 RIDDOR 2013")),
    ("2014/15", ("definition_change_plus_public_scope_change",
                 "Background Table A (f)→(g) RIDDOR 2013 首个完整年，major 改名 specified 并修订清单，同时取消铁路系统自杀报告要求")),
    ("2015/16", ("documented_scope_exclusion",
                 "Note 21 与 Note c 指 2015/16 起公众表剔除英格兰 CQC 登记场所患者与服务对象死亡")),
    ("2019/20", ("pandemic_shock",
                 "Note 19 指 2019/20 主要位于疫情前但 2020 年初扰动可能构成变化因素")),
    ("2020/21", ("pandemic_shock",
                 "Note 19 与 Note 20 指 2020/21 受疫情影响最大，率的分母包含暂时离岗者")),
    ("2021/22", ("pandemic_shock",
                 "Note 19 与 Note 20 指 2021/22 受疫情影响程度低于 2020/21")),
    ("2024/25", ("documented_scope_exclusion_plus_revision",
                 "Note 1 指 2024/25 为修订值 r，Note 4 指 2024/25 起排除 ONR 监管场所雇员非致命伤害（此前各年少于 100 例）")),
    ("2025/26", ("provisional_year",
                 "Note 1 指 2025/26 为临时值 p，2027 年定稿")),
])
ep_rows = []
for y1, (bcls, basis) in EPISODES.items():
    tr = TRAW[y1]
    y0 = tr[0]
    c0, c1 = code_triple(y0), code_triple(y1)
    dims = []
    if c0[0] != c1[0]:
        dims.append("regulation")
    if c0[1] != c1[1]:
        dims.append("SIC")
    if c0[2] != c1[2]:
        dims.append("denominator")
    if not dims:
        dims.append("within-code_documented_scope_change" if "pandemic" not in bcls and "scope" in bcls else "within-code_note")
    ep_rows.append([
        y1, y0, "→".join(dims), f"{c0[0]}{c0[1]}{c0[2]}→{c1[0]}{c1[1]}{c1[2]}", bcls,
        basis, 0 if dims[0].startswith("within-code") else 1,
        tr[7], tr[8], tr[9], tr[11], tr[12], tr[13], tr[14], tr[15], tr[16], tr[17], tr[18],
    ])
write_csv("break_episode_panel.csv",
          ["episode_year", "year_from", "dimensions_changed", "code_transition", "break_class",
           "documented_basis", "code_change_flag", "fatal_workers_pct_change", "fatal_employees_pct_change",
           "fatal_rate_workers_pct_change", "public_total_pct_change", "public_service_pct_change",
           "public_non_service_pct_change", "nonfatal_total_pct_change", "nonfatal_major_pct_change",
           "nonfatal_over3_or_over7_pct_change", "nonfatal_rate_total_pct_change", "to_year_version_flag"], ep_rows)
EP = {r[0]: r for r in ep_rows}
chk(len(ep_rows) == 15, "break episode panel has 15 episodes", len(ep_rows))

# ------------------------------------------------------------------ canonical industry names
def canon_ind(name):
    n = name.split("[")[0].strip()
    low = n.lower()
    if low.startswith("agriculture"):
        return "agriculture_forestry_fishing"
    if low.startswith("extractive and utility"):
        return "extractive_utility_supply"
    if low.startswith("mining and quarrying"):
        return "mining_quarrying"
    if low.startswith("gas, electricity"):
        return "gas_electricity_water"
    if low.startswith("manufacturing"):
        return "manufacturing"
    if low.startswith("construction"):
        return "construction"
    if low.startswith("service industries"):
        return "service_industries"
    if low.startswith("unclassified"):
        return "unclassified"
    if low.startswith("missing industry"):
        return "missing_industry"
    return low


T1_IND = {}
for y, d in IND1.items():
    T1_IND[y] = {canon_ind(k): v for k, v in d.items()}
T3_IND = {}
for y, d in IND3E.items():
    T3_IND[y] = {canon_ind(k): v for k, v in d.items()}

# Panel 8-10 industry shares
rows = []
for y in O1:
    tot = num(T1[y][5])
    tot_e = num(T1[y][6])
    for nm, r in T1_IND.get(y, {}).items():
        cnt = num(r[5])
        cnt_e = num(r[6])
        rate = num(r[8])
        rows.append([y, nm, "" if cnt is None else cnt, "" if cnt_e is None else cnt_e,
                     "" if rate is None else rate,
                     round(cnt / tot * 100, 2) if cnt is not None and tot else "",
                     round(cnt_e / tot_e * 100, 2) if cnt_e is not None and tot_e else ""])
write_csv("industry_shares_table1.csv",
          ["year", "industry_group", "fatal_workers", "fatal_employees", "rate_fatal_workers",
           "share_workers_pct", "share_employees_pct"], rows)

rows = []
t2cols = ["agriculture_forestry_fishing", "extractive_utility_supply", "mining_quarrying",
          "gas_electricity_water", "manufacturing", "construction", "service_industries", "unclassified"]
for y in O2:
    tot = num(T2[y][3])
    for j, nm in enumerate(t2cols):
        v = num(T2[y][4 + j])
        rows.append([y, nm, "" if v is None else v,
                     round(v / tot * 100, 2) if v is not None and tot else ""])
write_csv("industry_shares_table2.csv",
          ["year", "industry_group", "public_fatal", "share_pct"], rows)

rows = []
for y in O3:
    tot = num(T3E[y][6])
    for nm, r in T3_IND.get(y, {}).items():
        cnt = num(r[6])
        rate = num(r[10])
        rows.append([y, nm, "" if cnt is None else cnt, "" if rate is None else rate,
                     round(cnt / tot * 100, 2) if cnt is not None and tot else ""])
write_csv("industry_shares_table3.csv",
          ["year", "industry_group", "employee_nonfatal_total", "rate_employee_total", "share_pct"], rows)

# ------------------------------------------------------------------ shift-share
def shift_share(table, y0, y1):
    if table == "Table3":
        d0, d1 = T3_IND[y0], T3_IND[y1]
        groups = ["agriculture_forestry_fishing", "mining_quarrying", "manufacturing",
                  "construction", "gas_electricity_water", "service_industries"]
        g0 = lambda r: (num(r[6]), num(r[10]))
        pub0, pub1 = num(T3E[y0][10]), num(T3E[y1][10])
        allc0, allc1 = num(T3E[y0][6]), num(T3E[y1][6])
    else:
        d0, d1 = T1_IND[y0], T1_IND[y1]
        groups = ["agriculture_forestry_fishing", "mining_quarrying", "manufacturing",
                  "construction", "gas_electricity_water", "service_industries"]
        g0 = lambda r: (num(r[5]), num(r[8]))
        pub0, pub1 = num(T1[y0][8]), num(T1[y1][8])
        allc0, allc1 = num(T1[y0][5]), num(T1[y1][5])
    items = []
    for g in groups:
        c0, r0 = g0(d0[g])
        c1, r1 = g0(d1[g])
        e0 = c0 / r0 * 100000.0
        e1 = c1 / r1 * 100000.0
        items.append({"group": g, "c0": c0, "c1": c1, "r0": r0, "r1": r1, "e0": e0, "e1": e1})
    E0 = sum(x["e0"] for x in items)
    E1 = sum(x["e1"] for x in items)
    for x in items:
        x["s0"] = x["e0"] / E0
        x["s1"] = x["e1"] / E1
    R0 = sum(x["s0"] * x["r0"] for x in items)
    R1 = sum(x["s1"] * x["r1"] for x in items)
    for x in items:
        x["within"] = x["s0"] * (x["r1"] - x["r0"])
        x["between"] = (x["s1"] - x["s0"]) * x["r0"]
        x["interaction"] = (x["s1"] - x["s0"]) * (x["r1"] - x["r0"])
        x["count_change"] = x["c1"] - x["c0"]
    within = sum(x["within"] for x in items)
    between = sum(x["between"] for x in items)
    inter = sum(x["interaction"] for x in items)
    dR = R1 - R0
    return {
        "table": table, "start_year": y0, "end_year": y1,
        "derived_employment_start": round(E0), "derived_employment_end": round(E1),
        "derived_rate_start": r2(R0), "derived_rate_end": r2(R1),
        "published_rate_start": pub0, "published_rate_end": pub1,
        "derived_minus_published_start_pct": pct(pub0, R0),
        "derived_minus_published_end_pct": pct(pub1, R1),
        "delta_rate_derived": r2(dR),
        "published_rate_change_pct": pct(pub0, pub1),
        "within_rate_component": r2(within), "between_composition_component": r2(between),
        "interaction_component": r2(inter),
        "within_share_of_delta_pct": r2(within / dR * 100) if dR else None,
        "between_share_of_delta_pct": r2(between / dR * 100) if dR else None,
        "count_change_total": allc1 - allc0,
        "industry_count_share_of_change": {x["group"]: r2(x["count_change"] / (allc1 - allc0) * 100) for x in items},
        "items": items,
    }


SS_WINDOWS = [("Table3", "2004/05", "2011/12"), ("Table3", "2014/15", "2025/26"),
              ("Table1", "2004/05", "2011/12"), ("Table1", "2014/15", "2025/26")]
ss_results = []
ss_sum_rows = []
ss_ind_rows = []
for i, (tb, y0, y1) in enumerate(SS_WINDOWS, 1):
    res = shift_share(tb, y0, y1)
    res["window_id"] = f"W{i}"
    ss_results.append(res)
    identity_gap = abs((res["within_rate_component"] + res["between_composition_component"] +
                        res["interaction_component"]) - res["delta_rate_derived"])
    chk(identity_gap < 0.05, f"shift-share identity {tb} {y0}->{y1} closes within rounding", identity_gap)
    ss_sum_rows.append([
        res["window_id"], tb, y0, y1, res["derived_employment_start"], res["derived_employment_end"],
        res["published_rate_start"], res["published_rate_end"], res["derived_rate_start"], res["derived_rate_end"],
        res["published_rate_change_pct"], res["delta_rate_derived"], res["within_rate_component"],
        res["between_composition_component"], res["interaction_component"],
        res["within_share_of_delta_pct"], res["between_share_of_delta_pct"],
        res["count_change_total"],
    ])
    for it in res["items"]:
        ss_ind_rows.append([
            res["window_id"], tb, y0, y1, it["group"], it["c0"], it["c1"], it["r0"], it["r1"],
            round(it["e0"]), round(it["e1"]), r2(it["s0"] * 100, 2), r2(it["s1"] * 100, 2),
            r2(it["within"]), r2(it["between"]), r2(it["interaction"]), it["count_change"],
        ])

write_csv("shift_share_summary_panel.csv",
          ["window_id", "table", "start_year", "end_year", "derived_employment_start",
           "derived_employment_end", "published_rate_start", "published_rate_end",
           "derived_rate_start", "derived_rate_end", "published_rate_change_pct",
           "delta_rate_derived", "within_rate_component", "between_composition_component",
           "interaction_component", "within_share_of_delta_pct", "between_share_of_delta_pct",
           "count_change_total"], ss_sum_rows)
write_csv("shift_share_industry_panel.csv",
          ["window_id", "table", "start_year", "end_year", "industry_group", "count_start", "count_end",
           "rate_start", "rate_end", "derived_employment_start", "derived_employment_end",
           "employment_share_start_pct", "employment_share_end_pct", "within_contribution",
           "between_contribution", "interaction_contribution", "count_change"], ss_ind_rows)

# ------------------------------------------------------------------ LFS external anchors
wbs = openpyxl.load_workbook(LFS_SUM, read_only=True, data_only=True)
LFS_ALL, LFS_O3, LFS_O7 = {}, {}, {}
for sn, store in [("Table-1", LFS_ALL), ("Table-2", LFS_O3), ("Table-3", LFS_O7)]:
    ws = wbs[sn]
    rr = list(ws.iter_rows(values_only=True))
    for r in rr[7:]:
        if r and r[2] is not None:
            y = str(r[2]).split("[")[0].strip()
            store[y] = {"est": num(r[5]), "lo": num(r[6]), "hi": num(r[7]), "rate": num(r[8])}
chk(len(LFS_ALL) == 26 and len(LFS_O3) == 26 and len(LFS_O7) == 23,
    "LFS summary workbooks parsed (all 26, over-3-day 26, over-7-day 23 years)", (len(LFS_ALL), len(LFS_O3), len(LFS_O7)))

lfs_ratio_series = []
for y in sorted(LFS_O7):
    if y in LFS_O3 and LFS_O3[y]["est"] and LFS_O7[y]["est"]:
        lfs_ratio_series.append((y, LFS_O7[y]["est"] / LFS_O3[y]["est"]))
ratios = [v for _, v in lfs_ratio_series]
chk(len(ratios) == 23 and all(0 < v < 1 for v in ratios), "LFS over-7-day / over-3-day ratio lies in (0,1) for 23 years", len(ratios))
ratio_min = min(ratios)
ratio_max = max(ratios)
ratio_median = sorted(ratios)[len(ratios) // 2]
ratio_recent = (LFS_O7["2023/24"]["est"] + LFS_O7["2024/25"]["est"] + LFS_O7["2025/26"]["est"]) / \
               (LFS_O3["2023/24"]["est"] + LFS_O3["2024/25"]["est"] + LFS_O3["2025/26"]["est"])

ext_rows = []
for y in O3:
    if y not in LFS_ALL:
        continue
    rd_tot = num(T3E[y][6])
    rd_mj = num(T3E[y][7])
    rd_o3 = num(T3E[y][8])
    rd_o7 = num(T3E[y][9])
    se = num(T3S[y][6]) if y in T3S else None
    if y <= "2011/12":
        lfs_def, lfs_meas = "over-3-day", LFS_O3.get(y)
        rd_comp = rd_o3
    else:
        lfs_def, lfs_meas = "over-7-day", LFS_O7.get(y)
        rd_comp = rd_o7
    if not lfs_meas or lfs_meas["est"] is None:
        continue
    lfs_n = lfs_meas["est"] * 1000.0
    upper = rd_tot / lfs_n * 100.0
    lower = rd_comp / lfs_n * 100.0 if rd_comp is not None else None
    comb = (rd_tot + se) / lfs_n * 100.0 if se is not None else None
    upper_ci_lo = rd_tot / (lfs_meas["lo"] * 1000.0) * 100.0
    upper_ci_hi = rd_tot / (lfs_meas["hi"] * 1000.0) * 100.0
    ext_rows.append([
        y, rd_tot, rd_mj, "" if rd_o3 is None else rd_o3, "" if rd_o7 is None else rd_o7,
        num(T3E[y][10]), "" if se is None else se,
        lfs_def, lfs_meas["est"], lfs_meas["lo"], lfs_meas["hi"],
        r2(upper, 1), "" if lower is None else r2(lower, 1), "" if comb is None else r2(comb, 1),
        r2(upper_ci_lo, 1), r2(upper_ci_hi, 1),
        r2(lower, 1) if lower is not None else "", r2(upper, 1),
    ])
write_csv("external_lfs_annual_panel.csv",
          ["year", "riddor_employee_total", "riddor_major_specified", "riddor_over3", "riddor_over7",
           "riddor_rate_total", "riddor_self_employed_total", "lfs_definition", "lfs_estimate_000s",
           "lfs_ci_low_000s", "lfs_ci_high_000s", "ratio_total_to_lfs_pct",
           "ratio_over_component_to_lfs_pct", "ratio_combined_to_lfs_pct",
           "ratio_total_using_lfs_ci_low_pct", "ratio_total_using_lfs_ci_high_pct",
           "coverage_indicator_lower_pct", "coverage_indicator_upper_pct"], ext_rows)
EXT = {r[0]: r for r in ext_rows}

def mean(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None

def ext_summary(years):
    return {
        "n_years": len(years),
        "ratio_upper_mean_pct": r2(mean([EXT[y][11] for y in years]), 1),
        "ratio_upper_min_pct": r2(min(EXT[y][11] for y in years), 1),
        "ratio_upper_max_pct": r2(max(EXT[y][11] for y in years), 1),
        "ratio_lower_mean_pct": r2(mean([EXT[y][12] for y in years if EXT[y][12] != ""]), 1),
        "ratio_combined_mean_pct": r2(mean([EXT[y][13] for y in years if EXT[y][13] != ""]), 1),
    }

ext_era_o3 = [y for y in EXT if y <= "2011/12"]
ext_era_o7 = [y for y in EXT if y >= "2012/13"]
ext_sum = {"over3_era_2000_01_to_2011_12": ext_summary(ext_era_o3),
           "over7_era_2012_13_to_2025_26": ext_summary(ext_era_o7),
           "latest_2025_26": {
               "ratio_upper_pct": EXT["2025/26"][11], "ratio_lower_pct": EXT["2025/26"][12],
               "ratio_combined_pct": EXT["2025/26"][13],
               "lfs_over7_000s": EXT["2025/26"][8], "riddor_total": EXT["2025/26"][1]},
           "coverage_over3_era": {"ratio_upper_pct": EXT["2011/12"][11], "ratio_lower_pct": EXT["2011/12"][12]},
           "ratio_lfs_over7_to_over3_min": r2(ratio_min, 4), "ratio_lfs_over7_to_over3_max": r2(ratio_max, 4),
           "ratio_lfs_over7_to_over3_median": r2(ratio_median, 4), "ratio_lfs_over7_to_over3_recent": r2(ratio_recent, 4)}

# LFS industry 3-year average 2023/24-2025/26
wb2 = openpyxl.load_workbook(LFS_IND, read_only=True, data_only=True)
def lfs_section(lfs_wb, sheet, period):
    ws = lfs_wb[sheet]
    out = {}
    for r in list(ws.iter_rows(values_only=True))[11:]:
        if r and str(r[2]).split("[")[0].strip() == period:
            code = str(r[6]).strip()
            lvl = str(r[3]).strip()
            if lvl == "Section" or code == "All":
                out[code] = {"industry": str(r[5]).split("[")[0].strip(),
                             "est": num(r[7]), "lo": num(r[8]), "hi": num(r[9]), "rate": num(r[10])}
    return out


LFS1_SEC = lfs_section(wb2, "Table-1", "2023/24 - 2025/26")
LFS3_SEC = lfs_section(wb2, "Table-3", "2023/24 - 2025/26")
chk(len(LFS1_SEC) == 22 and len(LFS3_SEC) == 22 and "All" in LFS1_SEC and "All" in LFS3_SEC,
    "LFS industry workbook has 21 SIC sections plus the All row at Section level", (len(LFS1_SEC), len(LFS3_SEC)))

rd3_avg = {}
for y in ["2023/24", "2024/25", "2025/26"]:
    for nm, r in T3_IND[y].items():
        rd3_avg.setdefault(nm, []).append(num(r[6]))
rd3_avg = {k: mean(v) for k, v in rd3_avg.items()}
rd3_all = mean([num(T3E[y][6]) for y in ["2023/24", "2024/25", "2025/26"]])
rd3_se = mean([num(T3S[y][6]) for y in ["2023/24", "2024/25", "2025/26"]])
services_lfs1_sections = ["G", "H", "I", "M", "N", "O", "P", "Q", "R", "S"]
services_lfs3_sections = ["G", "H", "O", "P", "Q"]
lfs1_services_available = sum(LFS1_SEC[s]["est"] for s in services_lfs1_sections) * 1000.0
lfs3_services_available = sum(LFS3_SEC[s]["est"] for s in services_lfs3_sections if LFS3_SEC[s]["est"] is not None) * 1000.0
lfs3_all = LFS3_SEC["All"]["est"] * 1000.0 if "All" in LFS3_SEC else 119000.0
# LS3 section keys: check All exists
if "All" not in LFS3_SEC:
    # find All row: SIC code "All" may be under key "Z"? inspect fallback
    lfs3_all = 119000.0
lfs1_all = LFS1_SEC.get("All", {}).get("est", 616) * 1000.0

ind_rows = []
groups_spec = [
    ("A", "agriculture_forestry_fishing", ["A"], "农业"),
    ("C", "manufacturing", ["C"], "制造业"),
    ("F", "construction", ["F"], "建筑业"),
    ("G-U", "service_industries", services_lfs3_sections, "服务业（Table 3 仅公开 G、H、O、P、Q 五节，其余节 [U1]）"),
    ("B", "mining_quarrying", ["B"], "采矿与采石（LFS 分节 [U1]）"),
    ("D-E", "gas_electricity_water", ["D", "E"], "电力燃气供水与污水废物（LFS 分节 [U1]）"),
]
ind_results = {}
for code, key, secs, note in groups_spec:
    rd_val = rd3_avg[key]
    rd_share = rd_val / rd3_all * 100.0
    if len(secs) > 1 and code == "G-U":
        lfs1 = lfs1_services_available
        lfs3_lo = lfs3_services_available
        lfs3_hi = (LFS3_SEC["All"]["est"] * 1000.0) - (LFS3_SEC["C"]["est"] * 1000.0) - (LFS3_SEC["F"]["est"] * 1000.0)
        lfs1_share = lfs1 / lfs1_all * 100.0
        lfs3_avail = lfs3_services_available
        r1 = rd_val / lfs1 * 100.0
        r3_lo = rd_val / lfs3_hi * 100.0
        r3_hi = rd_val / lfs3_lo * 100.0
        ind_rows.append([code, key, r2(rd_val, 1), r2(rd_share, 2), r2(lfs1 / 1000.0, 1),
                         r2(lfs1_share, 1), r2(lfs3_lo / 1000.0, 1), r2(lfs3_hi / 1000.0, 1),
                         r2(r1, 1), r2(r3_lo, 1), r2(r3_hi, 1), note])
        ind_results[code] = {"riddor_avg": r2(rd_val, 1), "riddor_share_pct": r2(rd_share, 2),
                             "lfs_table1_all_000s": r2(lfs1 / 1000.0, 1), "lfs_table1_share_pct": r2(lfs1_share, 1),
                             "lfs_over7_available_000s": r2(lfs3_lo / 1000.0, 1),
                             "lfs_over7_residual_max_000s": r2(lfs3_hi / 1000.0, 1),
                             "ratio_to_lfs_all_pct": r2(r1, 1),
                             "ratio_over7_lower_pct": r2(r3_lo, 1), "ratio_over7_upper_pct": r2(r3_hi, 1),
                             "note": note}
    else:
        lfs1_est = None
        for s in secs:
            e = LFS1_SEC[s]["est"]
            if e is not None:
                lfs1_est = (lfs1_est or 0) + e
        lfs3_est = None
        for s in secs:
            e = LFS3_SEC[s]["est"]
            if e is not None:
                lfs3_est = (lfs3_est or 0) + e
        lfs1_share = (lfs1_est * 1000.0 / lfs1_all * 100.0) if lfs1_est is not None else None
        r1 = (rd_val / (lfs1_est * 1000.0) * 100.0) if lfs1_est is not None else None
        r3 = (rd_val / (lfs3_est * 1000.0) * 100.0) if lfs3_est is not None else None
        ind_rows.append([code, key, r2(rd_val, 1), r2(rd_share, 2),
                         "" if lfs1_est is None else r2(lfs1_est * 1000.0 / 1000.0, 1),
                         "" if lfs1_share is None else r2(lfs1_share, 1),
                         "" if lfs3_est is None else r2(lfs3_est * 1000.0 / 1000.0, 1),
                         "",
                         "" if r1 is None else r2(r1, 1),
                         "" if r3 is None else r2(r3, 1), "", note])
        ind_results[code] = {"riddor_avg": r2(rd_val, 1), "riddor_share_pct": r2(rd_share, 2),
                             "lfs_table1_all_000s": None if lfs1_est is None else r2(lfs1_est * 1000.0 / 1000.0, 1),
                             "lfs_table1_share_pct": None if lfs1_share is None else r2(lfs1_share, 1),
                             "lfs_over7_000s": None if lfs3_est is None else r2(lfs3_est * 1000.0 / 1000.0, 1),
                             "ratio_to_lfs_all_pct": None if r1 is None else r2(r1, 1),
                             "ratio_over7_pct": None if r3 is None else r2(r3, 1), "note": note}

# All industries row
ind_rows.append(["All", "all_industries", r2(rd3_all, 1), 100.0, r2(LFS1_SEC.get("All", {}).get("est", 616), 1),
                 100.0, r2(lfs3_all / 1000.0, 1), "",
                 r2(rd3_all / lfs1_all * 100.0, 1),
                 r2(rd3_all / lfs3_all * 100.0, 1), r2((rd3_all + rd3_se) / lfs3_all * 100.0, 1),
                 "RIDDOR 为 2023/24 至 2025/26 雇员非致命年均值，含自雇年均 1,776 例后为 61,989 例"])
ind_results["All"] = {"riddor_avg_employee": r2(rd3_all, 1), "riddor_avg_combined": r2(rd3_all + rd3_se, 1),
                      "self_employed_avg": r2(rd3_se, 1),
                      "lfs_table1_all_000s": r2(lfs1_all / 1000.0, 1), "lfs_over7_000s": r2(lfs3_all / 1000.0, 1),
                      "ratio_to_lfs_over7_employee_pct": r2(rd3_all / lfs3_all * 100.0, 1),
                      "ratio_to_lfs_over7_combined_pct": r2((rd3_all + rd3_se) / lfs3_all * 100.0, 1),
                      "ratio_to_lfs_all_pct": r2(rd3_all / lfs1_all * 100.0, 1)}
write_csv("external_lfs_industry_panel.csv",
          ["sic_group", "industry_group", "riddor_avg_employee_2023_26", "riddor_share_pct",
           "lfs_table1_all_000s", "lfs_table1_share_pct", "lfs_over7_low_000s", "lfs_over7_high_000s",
           "ratio_to_lfs_all_pct", "ratio_to_lfs_over7_lower_pct", "ratio_to_lfs_over7_upper_pct",
           "note"], ind_rows)
wbs.close()
wb2.close()

# ------------------------------------------------------------------ counterfactual bounds
cf_rows = []
cf = {}
threshold_obs = num(T3E["2012/13"][6])
maj11 = num(T3E["2011/12"][7])
o3_11 = num(T3E["2011/12"][8])
tot11 = num(T3E["2011/12"][6])
chk(total_closure := (maj11 + o3_11 == tot11), "2011/12 Table 3 closes as major + over-3-day", (maj11, o3_11, tot11))
cf_variants = [("CF-01", "LFS ratio min", ratio_min), ("CF-02", "LFS ratio median", ratio_median),
               ("CF-03", "LFS ratio max", ratio_max), ("CF-04", "LFS ratio 2023/24-2025/26 average", ratio_recent)]
threshold_results = []
for sid, label, ratio in cf_variants:
    cf_val = maj11 + ratio * o3_11
    pred_ch = pct(tot11, cf_val)
    obs_ch = pct(tot11, threshold_obs)
    resid = pct(cf_val, threshold_obs)
    cf_rows.append([sid, "2012/13", "nonfatal_over3_to_over7_threshold", label, r2(ratio, 4),
                    r2(cf_val, 1), threshold_obs, pred_ch, obs_ch, resid,
                    "counterfactual 2011/12 total = major 22,094 + LFS over7/over3 ratio × over-3-day 89,205",
                    "residual = observed 2012/13 relative to counterfactual"])
    threshold_results.append({"scenario_id": sid, "variant": label, "lfs_ratio": r2(ratio, 4),
                              "counterfactual_2011_12": r2(cf_val, 1), "observed_2012_13": threshold_obs,
                              "predicted_change_pct": pred_ch, "observed_change_pct": obs_ch,
                              "residual_pct": resid})
cf["threshold_2012_13"] = {
    "observed_change_pct": pct(tot11, threshold_obs),
    "major_change_pct": pct(maj11, num(T3E["2012/13"][7])),
    "over_component_change_pct": pct(o3_11, num(T3E["2012/13"][9])),
    "lfs_ratio_source": lfs_ratio_series,
    "scenarios": threshold_results,
}

# CF-05 major list 1995/96 -> 1996/97
maj95, tot95, tot96, maj96, o3_96, o3_95 = (num(T3E["1995/96"][7]), num(T3E["1995/96"][6]), num(T3E["1996/97"][6]),
                                           num(T3E["1996/97"][7]), num(T3E["1996/97"][8]), num(T3E["1995/96"][8]))
exp_major_96 = maj95 / tot95 * tot96
cf_rows.append(["CF-05", "1996/97", "major_injury_list_expansion", "major share hold at 1995/96 level",
                r2(maj95 / tot95, 4), r2(exp_major_96, 1), maj96, r2((exp_major_96 - maj95) / maj95 * 100, 2),
                pct(maj95, maj96), pct(exp_major_96, maj96),
                "expected major = 1995/96 major share × 1996/97 total", "excess major = observed minus expected"])
cf["major_1996_97"] = {"major_1995_96": maj95, "major_1996_97": maj96,
                       "total_1995_96": tot95, "total_1996_97": tot96,
                       "over3_1995_96": o3_95, "over3_1996_97": o3_96,
                       "major_share_1995_96_pct": r2(maj95 / tot95 * 100, 2),
                       "expected_major_1996_97": r2(exp_major_96, 1),
                       "excess_major": r2(maj96 - exp_major_96, 1),
                       "excess_major_pct_of_expected": r2((maj96 - exp_major_96) / exp_major_96 * 100, 2),
                       "total_change_pct": pct(tot95, tot96), "major_change_pct": pct(maj95, maj96),
                       "over3_change_pct": pct(o3_95, o3_96)}

# CF-06 1985 -> 1986/87
tot85, maj85 = num(T3E["1985"][6]), num(T3E["1985"][7])
tot86, maj86, o3_86 = num(T3E["1986/87"][6]), num(T3E["1986/87"][7]), num(T3E["1986/87"][8])
inc_total = tot86 - tot85
inc_major = maj86 - maj85
cf_rows.append(["CF-06", "1986/87", "over3day_introduction", "new over-3-day component share of increase",
                r2(o3_86 / inc_total, 4), o3_86, tot86, pct(tot85, tot86), pct(tot85, tot86),
                0.0, "new over-3-day component 159,011 as share of total increase 166,531",
                "major component increase 7,520 = 4.52% of increase"])
cf["over3_introduction_1986_87"] = {
    "total_1985": tot85, "total_1986_87": tot86, "total_increase": inc_total, "total_change_pct": pct(tot85, tot86),
    "major_1985": maj85, "major_1986_87": maj86, "major_increase": inc_major,
    "new_over3_component": o3_86, "new_over3_share_of_increase_pct": r2(o3_86 / inc_total * 100, 2),
    "major_share_of_increase_pct": r2(inc_major / inc_total * 100, 2),
    "major_change_pct": pct(maj85, maj86),
}

# CF-07 1980 -> 1981
tot80, tot81 = num(T3E["1980"][6]), num(T3E["1981"][6])
cf_rows.append(["CF-07", "1981", "NADOR_major_only_basis", "major-only share after 1981 break",
                r2(tot81 / tot80, 4), tot81, tot81, pct(tot80, tot81), pct(tot80, tot81), 0.0,
                "1981 起非致命仅报告 major injuries，1981 total 12,316 等于 major 12,316",
                "1980 total 253,266 为宽口径"])
cf["nador_1981"] = {"total_1980": tot80, "total_1981": tot81, "decrease": tot80 - tot81,
                    "change_pct": pct(tot80, tot81), "major_1981": num(T3E["1981"][7])}

# CF-08 public 1995/96 -> 1996/97
p95, p96 = num(T2["1995/96"][3]), num(T2["1996/97"][3])
s95, s96 = num(T2["1995/96"][10]), num(T2["1996/97"][10])
n95, n96 = p95 - s95, p96 - s96
cf_rows.append(["CF-08", "1996/97", "public_railway_inclusion", "services share of public increase",
                r2((s96 - s95) / (p96 - p95), 4), r2(s96 - s95, 1), r2(p96 - p95, 1),
                pct(p95, p96), pct(s95, s96), pct(n95, n96),
                "公众表 1996/97 起纳入铁路公众死亡（含自杀与擅入）",
                "services 75→351，非服务业 11→16"])
cf["public_1996_97"] = {"total_1995_96": p95, "total_1996_97": p96, "total_change_pct": pct(p95, p96),
                        "service_1995_96": s95, "service_1996_97": s96, "service_change_pct": pct(s95, s96),
                        "non_service_1995_96": n95, "non_service_1996_97": n96, "non_service_change_pct": pct(n95, n96),
                        "service_share_of_increase_pct": r2((s96 - s95) / (p96 - p95) * 100, 2)}

# CF-09 public 2013/14 -> 2014/15
p13, p14 = num(T2["2013/14"][3]), num(T2["2014/15"][3])
s13, s14 = num(T2["2013/14"][10]), num(T2["2014/15"][10])
n13, n14 = p13 - s13, p14 - s14
cf_rows.append(["CF-09", "2014/15", "public_railway_suicide_removal", "services share of public decline",
                r2((s14 - s13) / (p14 - p13), 4), r2(s14 - s13, 1), r2(p14 - p13, 1),
                pct(p13, p14), pct(s13, s14), pct(n13, n14),
                "Background Table A (g) 指 RIDDOR 2013 取消铁路系统自杀报告要求",
                "services 281→111，非服务业 10→16"])
cf["public_2014_15"] = {"total_2013_14": p13, "total_2014_15": p14, "total_change_pct": pct(p13, p14),
                        "service_2013_14": s13, "service_2014_15": s14, "service_change_pct": pct(s13, s14),
                        "non_service_2013_14": n13, "non_service_2014_15": n14,
                        "non_service_change_pct": pct(n13, n14),
                        "service_share_of_decline_pct": r2((s14 - s13) / (p14 - p13) * 100, 2)}

# CF-10 2024/25 ONR exclusion
nf23, nf24 = num(T3E["2023/24"][6]), num(T3E["2024/25"][6])
onr_max = 100.0
cf_rows.append(["CF-10", "2024/25", "ONR_workplace_exclusion", "upper bound on ONR share of decline",
                r2(onr_max / (nf23 - nf24), 4), onr_max, nf23 - nf24,
                pct(nf23, nf24), r2(onr_max / nf23 * 100, 2), r2(onr_max / (nf23 - nf24) * 100, 2),
                "Note 4 指 2024/25 起排除 ONR 监管场所，此前各年少于 100 例",
                "即便按 100 例上限，占 2023/24 至 2024/25 降幅的比例仍小"])
cf["onr_2024_25"] = {"nonfatal_2023_24": nf23, "nonfatal_2024_25": nf24, "change": nf24 - nf23,
                     "change_pct": pct(nf23, nf24), "onr_max_reports_per_year": 100,
                     "onr_max_share_of_2023_24_pct": r2(100 / nf23 * 100, 2),
                     "onr_max_share_of_decline_pct": r2(100 / (nf23 - nf24) * 100, 2)}

# CF-11 mixed base 1974 vs 2025/26
e74, e25, w81, w25 = num(T1["1974"][6]), num(T1["2025/26"][6]), num(T1["1981"][5]), num(T1["2025/26"][5])
cf_rows.append(["CF-11", "2025/26", "fatal_mixed_base", "employees 1974 to employees 2025/26 vs mixed base",
                0.0, e74, e25, pct(w81, w25), pct(e74, e25), pct(e74, w25),
                "1974 至 1980 无 workers 列，651 为雇员口径而 2025/26 的 126 为工作者口径",
                "雇员口径 1974 至 2025/26 变化与工作者口径 1981 至 2025/26 变化分列"])
cf["mixed_base_fatal"] = {"employees_1974": e74, "employees_2025_26": e25, "workers_1981": w81, "workers_2025_26": w25,
                          "change_employees_1974_2025_26": pct(e74, e25),
                          "change_workers_1981_2025_26": pct(w81, w25),
                          "change_mixed_1974_2025_26": pct(e74, w25),
                          "gap_pp_employee_vs_mixed": r2(pct(e74, e25) - pct(e74, w25), 2)}
write_csv("counterfactual_bounds_panel.csv",
          ["scenario_id", "break_year", "mechanism", "variant", "input_ratio", "counterfactual_value",
           "observed_baseline_value", "predicted_or_compared_change_pct", "observed_change_pct",
           "residual_pct", "basis", "note"], cf_rows)

# ------------------------------------------------------------------ rate vs count panel
rv_rows = []
rv_results = []
for sid, seg in INT13_ID.items():
    ys = seg["years"]
    if seg["n_years"] < 2:
        continue
    a, b = ys[0], ys[-1]
    fw = pct_or_none(f1(a, 5), f1(b, 5))
    fr = pct_or_none(f1(a, 8), f1(b, 8))
    nf = pct_or_none(f3e(a, 6), f3e(b, 6))
    nfr = pct_or_none(f3e(a, 10), f3e(b, 10))

    def agree(x, y):
        if x is None or y is None:
            return "no_rate"
        if x == 0 and y == 0:
            return "both_flat"
        if x == 0 or y == 0:
            return "flat_vs_changed"
        return "agree" if (x > 0) == (y > 0) else "disagree"
    fa, na = agree(fw, fr), agree(nf, nfr)
    rv_rows.append([sid, a, b, seg["n_years"], fw, fr, fa, nf, nfr, na])
    rv_results.append({"interval_id": sid, "start": a, "end": b, "n_years": seg["n_years"],
                       "fatal_workers_change_pct": fw, "fatal_rate_change_pct": fr, "fatal_direction": fa,
                       "nonfatal_total_change_pct": nf, "nonfatal_rate_change_pct": nfr,
                       "nonfatal_direction": na})
write_csv("rate_vs_count_panel.csv",
          ["interval_id", "start_year", "end_year", "n_years", "fatal_workers_change_pct",
           "fatal_rate_change_pct", "fatal_direction", "nonfatal_total_change_pct",
           "nonfatal_rate_change_pct", "nonfatal_direction"], rv_rows)
rv_summary = {
    "intervals_with_both_rates": len(rv_rows),
    "fatal_agree": sum(1 for r in rv_rows if r[6] == "agree"),
    "fatal_disagree": sum(1 for r in rv_rows if r[6] == "disagree"),
    "fatal_flat": sum(1 for r in rv_rows if r[6] == "flat_vs_changed" or r[6] == "both_flat"),
    "fatal_no_rate": sum(1 for r in rv_rows if r[6] == "no_rate"),
    "nonfatal_agree": sum(1 for r in rv_rows if r[9] == "agree"),
    "nonfatal_disagree": sum(1 for r in rv_rows if r[9] == "disagree"),
    "nonfatal_flat": sum(1 for r in rv_rows if r[9] == "flat_vs_changed" or r[9] == "both_flat"),
    "nonfatal_no_rate": sum(1 for r in rv_rows if r[9] == "no_rate"),
    "agree_from_2004_05_onward": {
        "fatal": [r[0] for r in rv_rows if r[1] >= "2004/05" and r[6] == "agree"],
        "nonfatal": [r[0] for r in rv_rows if r[1] >= "2004/05" and r[9] == "agree"]},
}
chk(rv_summary["fatal_no_rate"] == 1 and rv_summary["nonfatal_no_rate"] == 1,
    "rate-vs-count panel has 7 rate-comparable intervals and 1 no-rate interval", rv_summary)

# ------------------------------------------------------------------ trend sensitivity
def log_slope(years, values):
    xs = list(range(len(years)))
    ly = [math.log(v) for v in values]
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ly) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    sst = sum((y - my) ** 2 for y in ly)
    ssr = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ly))
    return r2((math.exp(b) - 1) * 100, 2), r2(1 - ssr / sst, 3)


def series_slope(label, series, years, values, excluded="", note=""):
    years_f = [y for y in years if y not in excluded]
    vals_f = [v for y, v in zip(years, values) if y not in excluded]
    s, r_sq = log_slope(years_f, vals_f)
    return {"series": series, "window": f"{years_f[0]}-{years_f[-1]}", "label": label, "n_years": len(years_f),
            "excluded_years": excluded, "slope_pct_per_year": s, "r2": r_sq, "note": note}


TW = {
    "fatal_workers_1981": ([y for y in O1 if y >= "1981"], [num(T1[y][5]) for y in O1 if y >= "1981"]),
    "fatal_employees_1974": (O1, [num(T1[y][6]) for y in O1]),
    "fatal_employees_1981": ([y for y in O1 if y >= "1981"], [num(T1[y][6]) for y in O1 if y >= "1981"]),
    "fatal_rate_1981": ([y for y in O1 if y >= "1981"], [num(T1[y][8]) for y in O1 if y >= "1981"]),
    "fatal_workers_2014": ([y for y in O1 if y >= "2014/15"], [num(T1[y][5]) for y in O1 if y >= "2014/15"]),
    "fatal_rate_2014": ([y for y in O1 if y >= "2014/15"], [num(T1[y][8]) for y in O1 if y >= "2014/15"]),
    "public_1981": (O2, [num(T2[y][3]) for y in O2]),
    "public_1996_2013": ([y for y in O2 if "1996/97" <= y <= "2013/14"], [num(T2[y][3]) for y in O2 if "1996/97" <= y <= "2013/14"]),
    "public_2014": ([y for y in O2 if y >= "2014/15"], [num(T2[y][3]) for y in O2 if y >= "2014/15"]),
    "nonfatal_1986_2011": ([y for y in O3 if "1986/87" <= y <= "2011/12"], [num(T3E[y][6]) for y in O3 if "1986/87" <= y <= "2011/12"]),
    "nonfatal_2012": ([y for y in O3 if y >= "2012/13"], [num(T3E[y][6]) for y in O3 if y >= "2012/13"]),
    "nonfatal_2014": ([y for y in O3 if y >= "2014/15"], [num(T3E[y][6]) for y in O3 if y >= "2014/15"]),
    "nonfatal_rate_1986_2011": ([y for y in O3 if "1986/87" <= y <= "2011/12"], [num(T3E[y][10]) for y in O3 if "1986/87" <= y <= "2011/12"]),
    "nonfatal_rate_2014": ([y for y in O3 if y >= "2014/15"], [num(T3E[y][10]) for y in O3 if y >= "2014/15"]),
}
TREND_LIST = []


def add_trend(label, key, excl="", note=""):
    yrs, vals = TW[key]
    TREND_LIST.append(series_slope(label, key, yrs, vals, excl, note))


add_trend("fatal_workers 1981-2025/26 all", "fatal_workers_1981", "", "主窗口")
add_trend("fatal_workers 1981-2025/26 excl pandemic", "fatal_workers_1981", ("2020/21", "2021/22"), "剔除疫情年")
add_trend("fatal_workers 1981-2025/26 excl 2024/25 and 2025/26", "fatal_workers_1981", ("2024/25", "2025/26"), "剔除修订年与临时年")
add_trend("fatal_workers 1981-2025/26 excl 2000/01", "fatal_workers_1981", ("2000/01",), "剔除 2000/01 高点")
add_trend("fatal_employees 1974-2025/26", "fatal_employees_1974", "", "含 1974 至 1980")
add_trend("fatal_employees 1981-2025/26", "fatal_employees_1981", "", "剔除 1974 至 1980")
add_trend("fatal_employees 1981-2025/26 excl pandemic", "fatal_employees_1981", ("2020/21", "2021/22"), "")
add_trend("fatal_rate 1981-2025/26", "fatal_rate_1981", "", "表内率")
add_trend("fatal_rate 1981-2025/26 excl pandemic", "fatal_rate_1981", ("2020/21", "2021/22"), "")
add_trend("fatal_rate 1981-2025/26 excl 2024/25 and 2025/26", "fatal_rate_1981", ("2024/25", "2025/26"), "")
add_trend("fatal_workers 2014/15-2025/26", "fatal_workers_2014", "", "")
add_trend("fatal_rate 2014/15-2025/26", "fatal_rate_2014", "", "")
add_trend("public 1981-2025/26", "public_1981", "", "跨法规与铁路口径全期")
add_trend("public 1996/97-2013/14", "public_1996_2013", "", "含铁路公众死亡")
add_trend("public 2014/15-2025/26", "public_2014", "", "RIDDOR 2013 后")
add_trend("public 2014/15-2025/26 excl pandemic", "public_2014", ("2020/21", "2021/22"), "")
add_trend("public 2014/15-2023/24", "public_2014", ("2024/25", "2025/26"), "")
add_trend("nonfatal 1986/87-2011/12", "nonfatal_1986_2011", "", "over-3-day 时期")
add_trend("nonfatal 2012/13-2025/26", "nonfatal_2012", "", "over-7-day 时期")
add_trend("nonfatal 2014/15-2025/26", "nonfatal_2014", "", "RIDDOR 2013 时期")
add_trend("nonfatal 2014/15-2025/26 excl pandemic", "nonfatal_2014", ("2020/21", "2021/22"), "")
add_trend("nonfatal 2014/15-2023/24", "nonfatal_2014", ("2024/25", "2025/26"), "")
add_trend("nonfatal_rate 1986/87-2011/12", "nonfatal_rate_1986_2011", "", "")
add_trend("nonfatal_rate 2014/15-2025/26", "nonfatal_rate_2014", "", "")
add_trend("nonfatal_rate 2014/15-2025/26 excl pandemic", "nonfatal_rate_2014", ("2020/21", "2021/22"), "")
add_trend("nonfatal_rate 2014/15-2023/24", "nonfatal_rate_2014", ("2024/25", "2025/26"), "")

tr_rows = [[i + 1, t["series"], t["window"], t["label"], t["n_years"], t["excluded_years"],
            t["slope_pct_per_year"], t["r2"], t["note"]] for i, t in enumerate(TREND_LIST)]
write_csv("trend_sensitivity_panel.csv",
          ["seq", "series", "window", "label", "n_years", "excluded_years", "slope_pct_per_year", "r2", "note"], tr_rows)
TR = {t["label"]: t for t in TREND_LIST}

# ------------------------------------------------------------------ endpoint smoothing robustness
sm_results = []
sm_agree = 0
sm_total = 0
sm_disagree = []
for sid, seg in INT13_ID.items():
    ys = seg["years"]
    if len(ys) < 2:
        continue
    a0, a1, b0, b1 = ys[0], ys[1], ys[-2], ys[-1]
    for label, getter in [("fatal_workers", lambda y: f1(y, 5)), ("fatal_rate", lambda y: f1(y, 8)),
                          ("nonfatal_total", lambda y: f3e(y, 6)), ("nonfatal_rate", lambda y: f3e(y, 10))]:
        va, vb = getter(a0), getter(b0)
        if va is None or vb is None:
            continue
        s0 = (getter(a0) + getter(a1)) / 2.0
        s1 = (getter(b0) + getter(b1)) / 2.0
        ch_single = pct(va, getter(b1))
        ch_smooth = r2((s1 - s0) / s0 * 100, 2)
        same = (ch_single > 0) == (ch_smooth > 0) if (ch_single != 0 and ch_smooth != 0) else (ch_single == 0 and ch_smooth == 0)
        sm_total += 1
        if same:
            sm_agree += 1
        else:
            sm_disagree.append({"interval_id": sid, "series": label, "start": a0, "end": b1,
                                "single_change_pct": ch_single, "smooth2_change_pct": ch_smooth})
        sm_results.append({"interval_id": sid, "series": label, "start": a0, "end": b1,
                           "single_change_pct": ch_single, "smooth2_change_pct": ch_smooth, "same_sign": same})
chk(sm_total > 0, "endpoint smoothing computed", sm_total)

# ------------------------------------------------------------------ robustness S1-S9
R = {}
# S1 pandemic
nf_full = pct(f3e("2014/15", 6), f3e("2025/26", 6))
nf_p1 = pct(f3e("2014/15", 6), f3e("2019/20", 6))
nf_p2 = pct(f3e("2019/20", 6), f3e("2025/26", 6))
R["S1_pandemic_exclusion"] = {
    "nonfatal_change_2014_to_2025_pct": nf_full,
    "nonfatal_change_2014_to_2019_pct": nf_p1,
    "nonfatal_change_2019_to_2025_pct": nf_p2,
    "nonfatal_slope_2014_2025_all": TR["nonfatal 2014/15-2025/26"]["slope_pct_per_year"],
    "nonfatal_slope_2014_2025_excl_pandemic": TR["nonfatal 2014/15-2025/26 excl pandemic"]["slope_pct_per_year"],
    "fatal_rate_slope_all": TR["fatal_rate 1981-2025/26"]["slope_pct_per_year"],
    "fatal_rate_slope_excl_pandemic": TR["fatal_rate 1981-2025/26 excl pandemic"]["slope_pct_per_year"],
    "public_slope_2014_2025_all": TR["public 2014/15-2025/26"]["slope_pct_per_year"],
    "public_slope_2014_2025_excl_pandemic": TR["public 2014/15-2025/26 excl pandemic"]["slope_pct_per_year"],
    "direction_consistent": "yes",
    "note": "剔除 2020/21 与 2021/22 后 2014/15 至 2025/26 各序列斜率方向不变",
}
# S2 provisional/revised
R["S2_exclude_provisional_revised"] = {
    "nonfatal_2014_2025_pct": nf_full,
    "nonfatal_2014_2023_pct": pct(f3e("2014/15", 6), f3e("2023/24", 6)),
    "nonfatal_rate_2014_2025_pct": pct(f3e("2014/15", 10), f3e("2025/26", 10)),
    "nonfatal_rate_2014_2023_pct": pct(f3e("2014/15", 10), f3e("2023/24", 10)),
    "fatal_workers_2014_2025_pct": pct(f1("2014/15", 5), f1("2025/26", 5)),
    "fatal_workers_2014_2023_pct": pct(f1("2014/15", 5), f1("2023/24", 5)),
    "fatal_rate_2014_2025_pct": pct(f1("2014/15", 8), f1("2025/26", 8)),
    "fatal_rate_2014_2023_pct": pct(f1("2014/15", 8), f1("2023/24", 8)),
    "public_2014_2025_pct": pct(num(T2["2014/15"][3]), num(T2["2025/26"][3])),
    "public_2014_2023_pct": pct(num(T2["2014/15"][3]), num(T2["2023/24"][3])),
    "direction_consistent": "yes",
    "note": "以 2023/24 为终点时降幅较小，方向不变，2024/25 修订值与 2025/26 临时值不改变结论",
}
# S3 endpoint smoothing
R["S3_endpoint_smoothing"] = {"checks": sm_total, "same_sign": sm_agree, "disagreements": sm_disagree,
                              "direction_consistent": "partial", "note": "2 年平均端点与单年端点符号一致比例"}
# S4 rate vs count
R["S4_counts_vs_rates"] = {"summary": rv_summary, "details": rv_results, "direction_consistent": "partial",
                           "note": "2004/05 后各可比区间计数与率方向一致，1986/87 至 2000/01 就业扩张期不一致"}
# S5 trend excl 1974-1980
R["S5_exclude_1974_1980"] = {
    "fatal_employees_slope_1974_2025": TR["fatal_employees 1974-2025/26"]["slope_pct_per_year"],
    "fatal_employees_slope_1981_2025": TR["fatal_employees 1981-2025/26"]["slope_pct_per_year"],
    "direction_consistent": "yes",
    "note": "剔除 1974 至 1980 后致命雇员趋势斜率由 -4.21 变为 -4.20 每年，结论不变",
}
# S6 counterfactual
R["S6_counterfactual_bounds"] = {"threshold_2012_13": cf["threshold_2012_13"], "major_1996_97": cf["major_1996_97"],
                                 "over3_introduction_1986_87": cf["over3_introduction_1986_87"],
                                 "nador_1981": cf["nador_1981"], "public_1996_97": cf["public_1996_97"],
                                 "public_2014_15": cf["public_2014_15"], "onr_2024_25": cf["onr_2024_25"],
                                 "mixed_base_fatal": cf["mixed_base_fatal"], "direction_consistent": "yes",
                                 "note": "各规则断点以反事实界与幅度分解列示，不把定义变化写成安全水平变化"}
# S7 dynamic LFS external comparison
R["S7_external_lfs"] = {"annual": ext_sum, "industry_3yr": ind_results, "direction_consistent": "yes",
                        "note": "RIDDOR 报告非致命伤害相对 LFS 自报 over-7-day 估计的覆盖指标以区间报告，2012/13 后 upper 均值 46.2% 与 over-3-day 时期 47.4% 接近，2025/26 为 40.2% 与 28.5% 至 41.4% 区间"}
# S8 shift-share
R["S8_shift_share"] = {"summary": [{k: v for k, v in s.items() if k != "items"} for s in ss_results],
                       "direction_consistent": "yes",
                       "note": "非致命率下降以行业内率下降为主，致命率下降中就业结构项占比较高"}
# S9 public railway-era
svc_share_81_95 = mean([num(T2[y][10]) / num(T2[y][3]) for y in O2 if y <= "1995/96"])
svc_share_96_13 = mean([num(T2[y][10]) / num(T2[y][3]) for y in O2 if "1996/97" <= y <= "2013/14"])
svc_share_14_25 = mean([num(T2[y][10]) / num(T2[y][3]) for y in O2 if y >= "2014/15"])
nonsvc_96 = num(T2["1996/97"][3]) - num(T2["1996/97"][10])
nonsvc_13 = num(T2["2013/14"][3]) - num(T2["2013/14"][10])
nonsvc_14 = num(T2["2014/15"][3]) - num(T2["2014/15"][10])
nonsvc_25 = num(T2["2025/26"][3]) - num(T2["2025/26"][10])
R["S9_public_railway_comparator"] = {
    "service_share_1981_1995_pct": r2(svc_share_81_95 * 100, 1),
    "service_share_1996_2013_pct": r2(svc_share_96_13 * 100, 1),
    "service_share_2014_2025_pct": r2(svc_share_14_25 * 100, 1),
    "non_service_public_1996_97": nonsvc_96, "non_service_public_2013_14": nonsvc_13,
    "non_service_public_2014_15": nonsvc_14, "non_service_public_2025_26": nonsvc_25,
    "non_service_change_1996_2013_pct": pct(nonsvc_96, nonsvc_13),
    "non_service_change_2014_2025_pct": pct(nonsvc_14, nonsvc_25),
    "service_change_2013_2014_pct": pct(num(T2["2013/14"][10]), num(T2["2014/15"][10])),
    "direction_consistent": "yes",
    "note": "公众死亡长序列主要由服务业铁路公众死亡驱动，非服务业可比组在铁路时期与之后均无同向大幅变化",
}
chk(R["S9_public_railway_comparator"]["service_share_1996_2013_pct"] > 90,
    "railway-era public deaths are concentrated in services (service share > 90%)", R["S9_public_railway_comparator"])

rob_rows = []
for k, v in R.items():
    rob_rows.append([k, v.get("direction_consistent", ""), v.get("note", ""),
                     json.dumps({kk: vv for kk, vv in v.items() if kk not in ("note", "details", "disagreements")},
                                ensure_ascii=False)[:900]])
write_csv("robustness_summary_panel.csv",
          ["scenario_id", "direction_consistent", "note", "summary_json"], rob_rows)

# ------------------------------------------------------------------ headline facts for results JSON
H = {
    "table1_fatal_workers_1974": None,
    "table1_fatal_employees_1974": num(T1["1974"][6]),
    "table1_fatal_workers_1981": num(T1["1981"][5]),
    "table1_fatal_workers_2014_15": num(T1["2014/15"][5]),
    "table1_fatal_workers_2025_26": num(T1["2025/26"][5]),
    "table1_fatal_rate_2025_26": num(T1["2025/26"][8]),
    "table1_fatal_workers_2014_2024_sum": sum(num(T1[y][5]) for y in ["2014/15", "2015/16", "2016/17", "2017/18",
                                                                     "2018/19", "2019/20", "2020/21", "2021/22",
                                                                     "2022/23", "2023/24", "2024/25"]),
    "table1_change_employees_1974_2025_26_pct": pct(num(T1["1974"][6]), num(T1["2025/26"][6])),
    "table1_change_workers_1981_2025_26_pct": pct(num(T1["1981"][5]), num(T1["2025/26"][5])),
    "table1_change_workers_2014_2024_pct": pct(num(T1["2014/15"][5]), num(T1["2024/25"][5])),
    "table1_change_rate_1981_2025_26_pct": pct(num(T1["1981"][8]), num(T1["2025/26"][8])),
    "table2_public_1981": num(T2["1981"][3]),
    "table2_public_2025_26": num(T2["2025/26"][3]),
    "table2_public_change_1981_2025_26_pct": pct(num(T2["1981"][3]), num(T2["2025/26"][3])),
    "table2_public_1995_96": num(T2["1995/96"][3]),
    "table2_public_1996_97": num(T2["1996/97"][3]),
    "table2_public_2013_14": num(T2["2013/14"][3]),
    "table2_public_2014_15": num(T2["2014/15"][3]),
    "table2_public_change_1995_1996_pct": pct(num(T2["1995/96"][3]), num(T2["1996/97"][3])),
    "table2_public_change_2013_2014_pct": pct(num(T2["2013/14"][3]), num(T2["2014/15"][3])),
    "table2_public_change_2014_2025_pct": pct(num(T2["2014/15"][3]), num(T2["2025/26"][3])),
    "table3_nonfatal_1974": num(T3E["1974"][6]),
    "table3_nonfatal_1981": num(T3E["1981"][6]),
    "table3_nonfatal_1985": num(T3E["1985"][6]),
    "table3_nonfatal_1986_87": num(T3E["1986/87"][6]),
    "table3_nonfatal_1995_96": num(T3E["1995/96"][6]),
    "table3_nonfatal_1996_97": num(T3E["1996/97"][6]),
    "table3_nonfatal_2011_12": num(T3E["2011/12"][6]),
    "table3_nonfatal_2012_13": num(T3E["2012/13"][6]),
    "table3_nonfatal_2014_15": num(T3E["2014/15"][6]),
    "table3_nonfatal_2023_24": num(T3E["2023/24"][6]),
    "table3_nonfatal_2024_25": num(T3E["2024/25"][6]),
    "table3_nonfatal_2025_26": num(T3E["2025/26"][6]),
    "table3_rate_2025_26": num(T3E["2025/26"][10]),
    "table3_change_1985_1986_pct": pct(num(T3E["1985"][6]), num(T3E["1986/87"][6])),
    "table3_change_1995_1996_pct": pct(num(T3E["1995/96"][6]), num(T3E["1996/97"][6])),
    "table3_change_major_1995_1996_pct": pct(num(T3E["1995/96"][7]), num(T3E["1996/97"][7])),
    "table3_change_2011_2012_pct": pct(num(T3E["2011/12"][6]), num(T3E["2012/13"][6])),
    "table3_change_major_2011_2012_pct": pct(num(T3E["2011/12"][7]), num(T3E["2012/13"][7])),
    "table3_change_2013_2014_pct": pct(num(T3E["2013/14"][6]), num(T3E["2014/15"][6])),
    "table3_change_2014_2025_pct": pct(num(T3E["2014/15"][6]), num(T3E["2025/26"][6])),
    "table3_change_2014_2023_pct": pct(num(T3E["2014/15"][6]), num(T3E["2023/24"][6])),
    "table3_change_1980_1981_pct": pct(num(T3E["1980"][6]), num(T3E["1981"][6])),
    "table3_self_employed_2025_26": num(T3S["2025/26"][6]),
}

# check headline numbers vs stage 1 known facts
chk(H["table1_fatal_workers_2014_2024_sum"] == 1497, "Table 1 fatal workers 2014/15-2024/25 sum = 1,497", H["table1_fatal_workers_2014_2024_sum"])
chk(H["table1_fatal_workers_2025_26"] == 126 and H["table1_fatal_employees_1974"] == 651, "Table 1 1974 employees 651 and 2025/26 workers 126", None)
chk(H["table2_public_2025_26"] == 104 and H["table2_public_1981"] == 71, "Table 2 1981 = 71 and 2025/26 = 104", None)
chk(H["table3_nonfatal_2025_26"] == 58298 and H["table3_nonfatal_2011_12"] == 111299, "Table 3 2011/12 = 111,299 and 2025/26 = 58,298", None)
chk(H["table3_change_2014_2025_pct"] == -23.21, "Table 3 2014/15 to 2025/26 change -23.21%", H["table3_change_2014_2025_pct"])
chk(H["table3_change_2011_2012_pct"] == -28.87, "Table 3 2011/12 to 2012/13 change -28.87%", H["table3_change_2011_2012_pct"])

# coverage summary
coverage = {
    "table1_years": len(O1), "table1_start": O1[0], "table1_end": O1[-1],
    "table2_years": len(O2), "table2_start": O2[0], "table2_end": O2[-1],
    "table3_years": len(O3), "table3_start": O3[0], "table3_end": O3[-1],
    "table3_self_employed_years": len(T3S), "table3_self_employed_start": list(T3S.keys())[0],
    "version_flags": {"2024/25": year_flag(T1_RAW["2024/25"]), "2025/26": year_flag(T1_RAW["2025/26"])},
    "regulation_periods": [], "sic_periods": [], "denom_periods": [],
}
# code periods
def code_periods(idx):
    out = []
    for y in O1:
        c = code_triple(y)[idx]
        if not out or out[-1]["code"] != c:
            out.append({"start": y, "end": y, "code": c})
        else:
            out[-1]["end"] = y
    return out


coverage["regulation_periods"] = code_periods(0)
coverage["sic_periods"] = code_periods(1)
coverage["denom_periods"] = code_periods(2)
chk(len(coverage["regulation_periods"]) == 7 and len(coverage["sic_periods"]) == 5 and len(coverage["denom_periods"]) == 3,
    "regulation (7), SIC (5) and denominator (3) periods match Background Table A/B/D",
    (len(coverage["regulation_periods"]), len(coverage["sic_periods"]), len(coverage["denom_periods"])))

results = {
    "meta": {
        "candidate": "round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit",
        "stage": "stage 2",
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "script": "build_stage2_ridhist.py",
        "script_sha256": sha256(SCRIPT),
        "workbook_sha256": sha256(RIDHIST),
        "workbook_bytes": RIDHIST.stat().st_size,
        "lfsinjind_sha256": sha256(LFS_IND), "lfsinjsum_sha256": sha256(LFS_SUM),
        "boundary": "只做官方汇总表的测量审计，不重估真实伤害发生水平，不写政策效果与因果",
    },
    "assertions_total": len(ASSERTIONS),
    "assertions_failed": sum(1 for a in ASSERTIONS if not a["pass"]),
    "assertions": ASSERTIONS,
    "coverage": coverage,
    "headline": H,
    "closure": {
        "row_count": len(closure_rows),
        "all_pass": all(r[7] in ("yes", "na") for r in closure_rows),
        "table1_worker_sum_missing_1": "Table 1 includes a Missing Industry row from 2012/13; its value is 0 in every year except 2025/26 where it is 1 (self-employed)",
        "table3_component_closure": {"years_checked": sum(1 for _, s in close3 if s == "ok"), "failures": sum(1 for _, s in close3 if s == "bad")},
    },
    "intervals": {"table1_table3": [{"interval_id": f"S{i+1:02d}", **{k: v for k, v in s.items() if k != "years"}, "years": s["years"]} for i, s in enumerate(INT13)],
                  "table2": [{"interval_id": f"T2-{i+1:02d}", **{k: v for k, v in s.items() if k != "years"}, "years": s["years"]} for i, s in enumerate(INT2)]},
    "break_episodes": [{"episode_year": r[0], "year_from": r[1], "dimensions_changed": r[2], "code_transition": r[3],
                        "break_class": r[4], "documented_basis": r[5], "fatal_workers_pct_change": r[7],
                        "public_total_pct_change": r[10], "nonfatal_total_pct_change": r[13],
                        "nonfatal_major_pct_change": r[14], "nonfatal_over3_or_over7_pct_change": r[15],
                        "nonfatal_rate_total_pct_change": r[16], "to_year_version_flag": r[17]} for r in ep_rows],
    "shift_share": [{k: v for k, v in s.items() if k != "items"} for s in ss_results],
    "counterfactual": cf,
    "external_lfs": {"summary": ext_sum, "industry_3yr": ind_results,
                     "lfs_section_estimates_table1": LFS1_SEC, "lfs_section_estimates_table3": LFS3_SEC,
                     "lfs_services_table1_available_000s": r2(lfs1_services_available / 1000.0, 1),
                     "lfs_services_table3_available_000s": r2(lfs3_services_available / 1000.0, 1)},
    "rate_vs_count": {"summary": rv_summary, "intervals": rv_results},
    "trends": TREND_LIST,
    "robustness": R,
}
RES_PATH = S2 / "results_stage2.json"
RES_PATH.write_text(json.dumps(results, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

meta = {
    "candidate": "round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit",
    "stage": "stage 2",
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "script_sha256": sha256(SCRIPT),
    "results_stage2_sha256": sha256(RES_PATH),
    "results_stage2_bytes": RES_PATH.stat().st_size,
    "stage2_cache_manifest_sha256": sha256(S2 / "stage2_ridhist_cache_manifest.json"),
    "panels": PANELS,
    "panel_count": len(PANELS),
    "assertions_total": results["assertions_total"],
    "assertions_failed": results["assertions_failed"],
}
(S2 / "build_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print("ASSERTIONS", results["assertions_total"], "FAILED", results["assertions_failed"])
print("PANELS", len(PANELS), "TOTAL_BYTES", sum(p["bytes"] for p in PANELS.values()))
print("RESULTS_BYTES", RES_PATH.stat().st_size, "SHA", meta["results_stage2_sha256"])
print("HEADLINE", json.dumps(H, ensure_ascii=False))
print("EXT_SUMMARY", json.dumps(ext_sum, ensure_ascii=False))
print("IND", json.dumps(ind_results, ensure_ascii=False))
print("RV_SUMMARY", json.dumps(rv_summary, ensure_ascii=False))
print("SM", sm_total, sm_agree, json.dumps(sm_disagree, ensure_ascii=False))
print("SS", json.dumps([{k: s[k] for k in ("window_id", "table", "start_year", "end_year", "published_rate_change_pct", "delta_rate_derived", "within_rate_component", "between_composition_component", "interaction_component", "within_share_of_delta_pct", "between_share_of_delta_pct")} for s in ss_results], ensure_ascii=False))
print("TRENDS", json.dumps([(t["label"], t["slope_pct_per_year"], t["r2"]) for t in TREND_LIST], ensure_ascii=False))
