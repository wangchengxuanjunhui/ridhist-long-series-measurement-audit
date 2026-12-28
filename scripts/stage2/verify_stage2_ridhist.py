# -*- coding: utf-8 -*-
"""Independent verification of stage 2 RIDHIST outputs.

Parses xlsx files directly through zipfile + ElementTree (no openpyxl),
recomputes closure, break percentages, counterfactuals, LFS ratios,
log-linear slopes and shift-share components, and checks all panels against
build_meta.json. Writes verify_stage2_result.json.
"""
import csv
import hashlib
import json
import math
import re
import time
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SCRIPT = Path(__file__).resolve()
BASE = SCRIPT.parents[3]
S2 = BASE / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
CACHE = S2 / "_cache"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
TAG_T = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"
CHECKS = []


def ck(name, cond, detail=None):
    ok = bool(cond)
    CHECKS.append({"name": name, "pass": ok, "detail": None if detail is None else str(detail)[:300]})
    if not ok:
        print("VERIFY FAIL:", name, "|", detail)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def col_to_idx(col):
    n = 0
    for ch in col:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def load_xlsx(path):
    z = zipfile.ZipFile(path)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    relmap = {rel.get("Id"): rel.get("Target") for rel in rels}
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        sst = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in sst.findall("m:si", NS):
            shared.append("".join((t.text or "") for t in si.iter(TAG_T)))
    out = {}
    order = []
    for sh in wb.find("m:sheets", NS):
        name = sh.get("name")
        order.append(name)
        rid = sh.get("{" + NS["r"] + "}id")
        tgt = relmap[rid]
        tgt = tgt.lstrip("/")
        if not tgt.startswith("xl/"):
            tgt = "xl/" + tgt
        root = ET.fromstring(z.read(tgt))
        sd = root.find("m:sheetData", NS)
        rows = {}
        for row in sd.findall("m:row", NS):
            rnum = int(row.get("r"))
            cells = {}
            for c in row.findall("m:c", NS):
                ref = c.get("r")
                col = re.match(r"([A-Z]+)", ref).group(1)
                t = c.get("t")
                v = c.find("m:v", NS)
                if t == "s" and v is not None:
                    val = shared[int(v.text)]
                elif t == "inlineStr":
                    is_ = c.find("m:is", NS)
                    val = "".join((tt.text or "") for tt in is_.iter(TAG_T)) if is_ is not None else ""
                elif v is not None:
                    val = v.text
                else:
                    val = None
                cells[col_to_idx(col)] = val
            rows[rnum] = cells
        maxc = max((max(c.keys()) for c in rows.values() if c), default=0) + 1
        dense = []
        for rnum in range(1, max(rows.keys()) + 1):
            cells = rows.get(rnum, {})
            dense.append([cells.get(i) for i in range(maxc)])
        out[name] = dense
    z.close()
    return order, out


def dnum(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip()
    if s in ("[x]", "[u]", "[z]", ""):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def r2(x, nd=2):
    if x is None:
        return None
    q = Decimal("1." + "0" * nd)
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def pct(a, b, nd=2):
    if a is None or b is None or a == 0:
        return None
    return float(((Decimal(str(b)) - Decimal(str(a))) / Decimal(str(a)) * Decimal(100)).quantize(
        Decimal("1." + "0" * nd), rounding=ROUND_HALF_UP))


def clean_year(raw):
    s = str(raw).split("[")[0].strip()
    if s and s[-1] in ("r", "p"):
        s = s[:-1]
    return s


def flag(raw):
    s = str(raw).split("[")[0].strip()
    return "p" if s.endswith("p") else ("r" if s.endswith("r") else "")


def norm_code(v):
    s = str(v).strip()
    m = re.match(r"^\(\s*([a-o])\s*\)$", s)
    return f"({m.group(1)})" if m else s


t0 = time.time()
RES = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
VER_META = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
MAN = json.loads((S2 / "stage2_ridhist_cache_manifest.json").read_text(encoding="utf-8"))
asserts = RES["assertions"]

# ------------------------------------------------------------------ 1 files and hashes
ck("build.assertions_78_zero_fail", RES["assertions_total"] == 78 and RES["assertions_failed"] == 0,
   (RES["assertions_total"], RES["assertions_failed"]))
ck("build.all_assertions_pass", all(a["pass"] for a in asserts), None)
ck("manifest.4_files", len(MAN["files"]) == 4, len(MAN["files"]))
ck("manifest.mismatch_0", MAN["mismatches_vs_stage1"] == 0, MAN["mismatches_vs_stage1"])
ck("manifest.total_bytes", MAN["total_bytes"] == 1189296, MAN["total_bytes"])
for f in MAN["files"]:
    p = CACHE / f["name"]
    ck("manifest.file." + f["name"], p.exists() and p.stat().st_size == f["bytes"] and sha256(p) == f["sha256"], f["name"])
ck("workbook.sha", sha256(CACHE / "hse_ridhist.xlsx") == "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0", None)
ck("results.sha_matches_meta", sha256(S2 / "results_stage2.json") == VER_META["results_stage2_sha256"], None)
ck("results.bytes_matches_meta", (S2 / "results_stage2.json").stat().st_size == VER_META["results_stage2_bytes"], None)
ck("build_meta.panels_18", VER_META["panel_count"] == 18 and len(VER_META["panels"]) == 18, VER_META["panel_count"])
for pname, pm in VER_META["panels"].items():
    p = S2 / pname
    ck("panel.hash." + pname, p.exists() and p.stat().st_size == pm["bytes"] and sha256(p) == pm["sha256"], pname)

# ------------------------------------------------------------------ 2 independent parse RIDHIST
order, sheets = load_xlsx(CACHE / "hse_ridhist.xlsx")
ck("ooxml.sheet_order", order == ["Contents", "Guidance", "Notes", "Background information", "Table 1", "Table 2", "Table 3"], order)

t1_rows = sheets["Table 1"]
t1 = {}
t1_orders = []
for r in t1_rows[8:]:
    if len(r) > 10 and r[0] is not None and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        y = clean_year(r[0])
        t1[y] = r
        t1_orders.append(y)
ck("ooxml.t1_years", len(t1) == 52 and t1_orders[0] == "1974" and t1_orders[-1] == "2025/26", (len(t1), t1_orders[-1]))
ck("ooxml.t1_flags", flag(t1["2024/25"][0]) == "r" and flag(t1["2025/26"][0]) == "p", (flag(t1["2024/25"][0]), flag(t1["2025/26"][0])))
ck("ooxml.t1_1974_employees", dnum(t1["1974"][6]) == 651 and dnum(t1["1974"][5]) is None, (t1["1974"][5], t1["1974"][6]))
ck("ooxml.t1_1981_workers", dnum(t1["1981"][5]) == 495 and dnum(t1["1981"][6]) == 441 and dnum(t1["1981"][7]) == 54, None)
ck("ooxml.t1_2025_workers", dnum(t1["2025/26"][5]) == 126 and dnum(t1["2025/26"][6]) == 86 and dnum(t1["2025/26"][7]) == 40, None)
ck("ooxml.t1_rate_2025", dnum(t1["2025/26"][8]) == 0.37, t1["2025/26"][8])
ck("ooxml.t1_2014_2024_sum", sum(dnum(t1[y][5]) for y in ["2014/15", "2015/16", "2016/17", "2017/18", "2018/19", "2019/20", "2020/21", "2021/22", "2022/23", "2023/24", "2024/25"]) == 1497, None)
badw = []
for y in t1_orders:
    w, e, s = dnum(t1[y][5]), dnum(t1[y][6]), dnum(t1[y][7])
    if w is not None and e is not None and s is not None and w != e + s:
        badw.append(y)
ck("ooxml.t1_workers_sum", not badw, badw)

t2_rows = sheets["Table 2"]
t2 = {}
t2_orders = []
for r in t2_rows[7:]:
    if r and r[0] is not None:
        y = clean_year(r[0])
        t2[y] = r
        t2_orders.append(y)
ck("ooxml.t2_years", len(t2) == 45 and t2_orders[0] == "1981" and t2_orders[-1] == "2025/26", (len(t2), t2_orders[0]))
ck("ooxml.t2_1981_2025", dnum(t2["1981"][3]) == 71 and dnum(t2["2025/26"][3]) == 104, None)
ck("ooxml.t2_1996_1997", dnum(t2["1995/96"][3]) == 86 and dnum(t2["1996/97"][3]) == 367, None)
ck("ooxml.t2_2013_2014", dnum(t2["2013/14"][3]) == 291 and dnum(t2["2014/15"][3]) == 127, None)
bad2 = []
for y in t2_orders:
    tot = dnum(t2[y][3])
    parts = sum(dnum(x) for x in t2[y][4:12] if dnum(x) is not None)
    if tot != parts:
        bad2.append((y, tot, parts))
ck("ooxml.t2_closure", not bad2, bad2[:3])

t3_rows = sheets["Table 3"]
t3e, t3s = {}, {}
t3_orders = []
for r in t3_rows[8:]:
    if len(r) > 10 and r[1] is not None and r[2] is not None and str(r[2]).strip().lower().startswith("all industries"):
        y = clean_year(r[1])
        if str(r[0]).strip() == "Employee":
            t3e[y] = r
            t3_orders.append(y)
        elif str(r[0]).strip() == "Self-employed":
            t3s[y] = r
ck("ooxml.t3_years", len(t3e) == 52 and t3_orders[0] == "1974" and t3_orders[-1] == "2025/26", (len(t3e), t3_orders[0]))
ck("ooxml.t3_self_employed_45", len(t3s) == 45 and "1981" in t3s, len(t3s))
ck("ooxml.t3_1974_336722", dnum(t3e["1974"][6]) == 336722, t3e["1974"][6])
ck("ooxml.t3_1981_12316", dnum(t3e["1981"][6]) == 12316 and dnum(t3e["1981"][7]) == 12316, None)
ck("ooxml.t3_1985_13175", dnum(t3e["1985"][6]) == 13175, None)
ck("ooxml.t3_1986_87", dnum(t3e["1986/87"][6]) == 179706 and dnum(t3e["1986/87"][7]) == 20695 and dnum(t3e["1986/87"][8]) == 159011, None)
ck("ooxml.t3_1995_96", dnum(t3e["1995/96"][6]) == 147150 and dnum(t3e["1995/96"][7]) == 16568 and dnum(t3e["1995/96"][8]) == 130582, None)
ck("ooxml.t3_1996_97", dnum(t3e["1996/97"][6]) == 155250 and dnum(t3e["1996/97"][7]) == 27964 and dnum(t3e["1996/97"][8]) == 127286, None)
ck("ooxml.t3_2011_12", dnum(t3e["2011/12"][6]) == 111299 and dnum(t3e["2011/12"][7]) == 22094 and dnum(t3e["2011/12"][8]) == 89205 and dnum(t3e["2011/12"][10]) == 443, None)
ck("ooxml.t3_2012_13", dnum(t3e["2012/13"][6]) == 79166 and dnum(t3e["2012/13"][7]) == 19910 and dnum(t3e["2012/13"][9]) == 59256 and dnum(t3e["2012/13"][10]) == 314, None)
ck("ooxml.t3_2014_15", dnum(t3e["2014/15"][6]) == 75919 and dnum(t3e["2014/15"][7]) == 18047 and dnum(t3e["2014/15"][9]) == 57872, None)
ck("ooxml.t3_2025_26", dnum(t3e["2025/26"][6]) == 58298 and dnum(t3e["2025/26"][7]) == 16929 and dnum(t3e["2025/26"][9]) == 41369 and dnum(t3e["2025/26"][10]) == 203, None)
badc = []
for y in t3_orders:
    tot, mj, o3, o7 = dnum(t3e[y][6]), dnum(t3e[y][7]), dnum(t3e[y][8]), dnum(t3e[y][9])
    if y <= "1980":
        continue
    if y <= "1985":
        ok = mj == tot
    elif "1986/87" <= y <= "2011/12":
        ok = (mj is not None and o3 is not None and mj + o3 == tot)
    else:
        ok = (mj is not None and o7 is not None and mj + o7 == tot)
    if not ok:
        badc.append(y)
ck("ooxml.t3_component_closure", not badc, badc)

# independent code triples and intervals
def t1_codes(y):
    r = t1[y]
    return (norm_code(r[2]), norm_code(r[3]), norm_code(r[4]))


def t3_codes(y):
    r = t3e[y]
    return (norm_code(r[3]), norm_code(r[4]), norm_code(r[5]))


ck("ooxml.t1_t3_codes_agree", all(t1_codes(y) == t3_codes(y) for y in t1_orders), None)
# regulation/SIC/denom transition years
reg_switch = [y for i, y in enumerate(t1_orders) if i == 0 or t1_codes(y)[0] != t1_codes(t1_orders[i - 1])[0]]
sic_switch = [y for i, y in enumerate(t1_orders) if i == 0 or t1_codes(y)[1] != t1_codes(t1_orders[i - 1])[1]]
den_switch = [y for i, y in enumerate(t1_orders) if i == 0 or t1_codes(y)[2] != t1_codes(t1_orders[i - 1])[2]]
ck("ooxml.reg_switch", reg_switch == ["1974", "1981", "1986/87", "1996/97", "2012/13", "2013/14", "2014/15"], reg_switch)
ck("ooxml.sic_switch", sic_switch == ["1974", "1981", "1991/92", "2001/02", "2004/05"], sic_switch)
ck("ooxml.den_switch", den_switch == ["1974", "1981", "2004/05"], den_switch)

# recompute intervals and compare
seg = []
for y in t1_orders:
    c = t1_codes(y)
    if not seg or seg[-1]["code"] != c:
        seg.append({"code": c, "years": [y]})
    else:
        seg[-1]["years"].append(y)
ck("ooxml.intervals_10", len(seg) == 10 and sum(len(s["years"]) for s in seg) == 52, len(seg))
for i, s in enumerate(seg):
    got = RES["intervals"]["table1_table3"][i]
    ck(f"ooxml.interval.{i+1}", got["start"] == s["years"][0] and got["end"] == s["years"][-1]
       and got["n_years"] == len(s["years"]) and tuple(got["code"]) == s["code"], (got, s))
seg2 = []
for y in t2_orders:
    c = (norm_code(t2[y][1]), norm_code(t2[y][2]))
    if not seg2 or seg2[-1]["code"] != c:
        seg2.append({"code": c, "years": [y]})
    else:
        seg2[-1]["years"].append(y)
ck("ooxml.t2_intervals_8", len(seg2) == 8 and sum(len(s["years"]) for s in seg2) == 45, len(seg2))

# compare panels against independent parse
def read_csv(name):
    with open(S2 / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


p1 = read_csv("annual_table1_fatal.csv")
ck("panel1.rows_52", len(p1) == 52, len(p1))
mism1 = 0
for row, y in zip(p1, t1_orders):
    for col, idx in [("fatal_workers", 5), ("fatal_employees", 6), ("fatal_self_employed", 7),
                     ("rate_fatal_workers", 8), ("rate_fatal_employees", 9)]:
        v = dnum(t1[y][idx])
        pv = row[col]
        if (v is None and pv != "") or (v is not None and (pv == "" or abs(float(pv) - v) > 1e-9)):
            mism1 += 1
ck("panel1.values_match_ooxml", mism1 == 0, mism1)
p2 = read_csv("annual_table2_public.csv")
ck("panel2.rows_45", len(p2) == 45, len(p2))
mism2 = 0
for row, y in zip(p2, t2_orders):
    if abs(float(row["total_public"]) - dnum(t2[y][3])) > 1e-9:
        mism2 += 1
    if abs(float(row["non_service_total"]) - (dnum(t2[y][3]) - dnum(t2[y][10]))) > 1e-9:
        mism2 += 1
ck("panel2.values_match_ooxml", mism2 == 0, mism2)
p3 = read_csv("annual_table3_nonfatal.csv")
ck("panel3.rows_52", len(p3) == 52, len(p3))
mism3 = 0
for row, y in zip(p3, t3_orders):
    for col, idx in [("employee_total", 6), ("employee_major_specified", 7), ("employee_over3", 8),
                     ("employee_over7", 9), ("rate_employee_total", 10)]:
        v = dnum(t3e[y][idx])
        pv = row[col]
        if (v is None and pv != "") or (v is not None and (pv == "" or abs(float(pv) - v) > 1e-9)):
            mism3 += 1
ck("panel3.values_match_ooxml", mism3 == 0, mism3)

# recompute break %, stage 2 headline checks
ck("recompute.change_1985_1986", pct(dnum(t3e["1985"][6]), dnum(t3e["1986/87"][6])) == 1263.99, pct(dnum(t3e["1985"][6]), dnum(t3e["1986/87"][6])))
ck("recompute.change_1995_1996", pct(dnum(t3e["1995/96"][6]), dnum(t3e["1996/97"][6])) == 5.5, None)
ck("recompute.change_major_1995_1996", pct(dnum(t3e["1995/96"][7]), dnum(t3e["1996/97"][7])) == 68.78, None)
ck("recompute.change_2011_2012", pct(dnum(t3e["2011/12"][6]), dnum(t3e["2012/13"][6])) == -28.87, None)
ck("recompute.change_major_2011_2012", pct(dnum(t3e["2011/12"][7]), dnum(t3e["2012/13"][7])) == -9.89, None)
ck("recompute.change_2014_2025", pct(dnum(t3e["2014/15"][6]), dnum(t3e["2025/26"][6])) == -23.21, None)
ck("recompute.change_1980_1981", pct(dnum(t3e["1980"][6]), dnum(t3e["1981"][6])) == -95.14, None)
ck("recompute.change_public_1996", pct(dnum(t2["1995/96"][3]), dnum(t2["1996/97"][3])) == 326.74, None)
ck("recompute.change_public_2014", pct(dnum(t2["2013/14"][3]), dnum(t2["2014/15"][3])) == -56.36, None)
ck("recompute.change_public_2025", pct(dnum(t2["2014/15"][3]), dnum(t2["2025/26"][3])) == -18.11, None)
ck("recompute.fatal_employees_1974_2025", pct(dnum(t1["1974"][6]), dnum(t1["2025/26"][6])) == -86.79, None)
ck("recompute.fatal_workers_1981_2025", pct(dnum(t1["1981"][5]), dnum(t1["2025/26"][5])) == -74.55, None)
ck("recompute.fatal_mixed_1974_2025", pct(dnum(t1["1974"][6]), dnum(t1["2025/26"][5])) == -80.65, None)
ck("recompute.fatal_rate_1981_2025", pct(dnum(t1["1981"][8]), dnum(t1["2025/26"][8])) == -82.38, None)

# closure recompute at panel level
cl = read_csv("industry_closure_reconciliation.csv")
ck("closure.panel_rows_246", len(cl) == 246, len(cl))
ck("closure.panel_all_ok", all(r["closure_ok"] in ("yes", "na") for r in cl), None)
ck("closure.results_all_pass", RES["closure"]["all_pass"] is True, None)
ck("closure.t3_component_45", RES["closure"]["table3_component_closure"]["years_checked"] == 45 and RES["closure"]["table3_component_closure"]["failures"] == 0, None)

# break panel checks vs recomputation
ep = {e["episode_year"]: e for e in RES["break_episodes"]}
ck("breaks.count_15", len(ep) == 15, len(ep))
ck("breaks.1986_87_nf", ep["1986/87"]["nonfatal_total_pct_change"] == 1263.99, ep["1986/87"]["nonfatal_total_pct_change"])
ck("breaks.1996_97_nf", ep["1996/97"]["nonfatal_total_pct_change"] == 5.5 and ep["1996/97"]["nonfatal_major_pct_change"] == 68.78, ep["1996/97"])
ck("breaks.2012_13_nf", ep["2012/13"]["nonfatal_total_pct_change"] == -28.87, ep["2012/13"]["nonfatal_total_pct_change"])
ck("breaks.2014_15_pub", ep["2014/15"]["public_total_pct_change"] == -56.36, ep["2014/15"]["public_total_pct_change"])
ck("breaks.2024_25_flag", ep["2024/25"]["to_year_version_flag"] == "r" and ep["2024/25"]["nonfatal_total_pct_change"] == -3.97, ep["2024/25"])
ck("breaks.2025_26_flag", ep["2025/26"]["to_year_version_flag"] == "p" and ep["2025/26"]["nonfatal_total_pct_change"] == -2.72, ep["2025/26"])
ck("breaks.1981_nf", ep["1981"]["nonfatal_total_pct_change"] == -95.14, ep["1981"]["nonfatal_total_pct_change"])

# ------------------------------------------------------------------ 3 independent LFS parse
lfs_order, lfs_sum = load_xlsx(CACHE / "lfsinjsum.xlsx")
lfs_ind_order, lfs_ind = load_xlsx(CACHE / "lfsinjind.xlsx")
ck("lfs.sum_sheets", lfs_order == ["Cover_sheet", "Contents", "Notes", "Table-1", "Table-2", "Table-3", "Table-4", "Table-5"], lfs_order)
ck("lfs.ind_sheets", lfs_ind_order[:5] == ["Cover_sheet", "Contents", "Notes", "Guidance", "Table-1"], lfs_ind_order[:5])


def parse_lfs_sum(sheet):
    rows = lfs_sum[sheet]
    out = {}
    for r in rows[7:]:
        if len(r) > 8 and r[2] is not None:
            y = str(r[2]).split("[")[0].strip()
            out[y] = {"est": dnum(r[5]), "lo": dnum(r[6]), "hi": dnum(r[7]), "rate": dnum(r[8])}
    return out


L_ALL = parse_lfs_sum("Table-1")
L_O3 = parse_lfs_sum("Table-2")
L_O7 = parse_lfs_sum("Table-3")
ck("lfs.sum_years", len(L_ALL) == 26 and len(L_O3) == 26 and len(L_O7) == 23, (len(L_ALL), len(L_O3), len(L_O7)))
ck("lfs.2011_12_o3", L_O3["2011/12"]["est"] == 214 and L_O3["2011/12"]["lo"] == 189 and L_O3["2011/12"]["hi"] == 240, L_O3["2011/12"])
ck("lfs.2025_26_o7_est", L_O7["2025/26"]["est"] == 145 and L_O7["2025/26"]["rate"] == 430, L_O7["2025/26"])
ck("lfs.2000_01_all", L_ALL["2000/01"]["est"] == 1067 and L_ALL["2000/01"]["rate"] == 3980, L_ALL["2000/01"])
ck("lfs.2025_26_all", L_ALL["2025/26"]["est"] == 688 and L_ALL["2025/26"]["rate"] == 2060, L_ALL["2025/26"])

# ratios and counterfactual
ratios = [(y, L_O7[y]["est"] / L_O3[y]["est"]) for y in sorted(L_O7) if y in L_O3]
rmin = min(v for _, v in ratios)
rmax = max(v for _, v in ratios)
rsorted = sorted(v for _, v in ratios)
rmedian = rsorted[len(rsorted) // 2]
rrecent = (L_O7["2023/24"]["est"] + L_O7["2024/25"]["est"] + L_O7["2025/26"]["est"]) / (L_O3["2023/24"]["est"] + L_O3["2024/25"]["est"] + L_O3["2025/26"]["est"])
ck("lfs.ratio_min", r2(rmin, 4) == RES["external_lfs"]["summary"]["ratio_lfs_over7_to_over3_min"], r2(rmin, 4))
ck("lfs.ratio_max", r2(rmax, 4) == RES["external_lfs"]["summary"]["ratio_lfs_over7_to_over3_max"], r2(rmax, 4))
ck("lfs.ratio_median", r2(rmedian, 4) == RES["external_lfs"]["summary"]["ratio_lfs_over7_to_over3_median"], r2(rmedian, 4))
ck("lfs.ratio_recent", r2(rrecent, 4) == RES["external_lfs"]["summary"]["ratio_lfs_over7_to_over3_recent"], r2(rrecent, 4))
cfres = RES["counterfactual"]["threshold_2012_13"]["scenarios"]
for sid, ratio in [("CF-01", rmin), ("CF-02", rmedian), ("CF-03", rmax), ("CF-04", rrecent)]:
    cfv = 22094 + ratio * 89205
    got = [s for s in cfres if s["scenario_id"] == sid][0]
    ck("cf." + sid, abs(got["counterfactual_2011_12"] - r2(cfv, 1)) < 0.2 and got["predicted_change_pct"] == pct(111299, cfv)
       and got["residual_pct"] == pct(cfv, 79166), (got, cfv))
ck("cf.major_expected", r2(16568 / 147150 * 155250, 1) == 17480.0 and pct(16568, 27964) == 68.78, None)
ck("cf.over3_share", RES["counterfactual"]["over3_introduction_1986_87"]["new_over3_share_of_increase_pct"] == 95.48, None)
ck("cf.onr_max", RES["counterfactual"]["onr_2024_25"]["onr_max_share_of_decline_pct"] == 4.03, None)

# LFS industry parse
def lfs_section_from(sheet):
    rows = lfs_ind[sheet]
    out = {}
    for r in rows[11:]:
        if r and len(r) > 10 and r[2] is not None and str(r[2]).split("[")[0].strip() == "2023/24 - 2025/26":
            code = str(r[6]).strip()
            if str(r[3]).strip() == "Section" or code == "All":
                out[code] = {"est": dnum(r[7]), "lo": dnum(r[8]), "hi": dnum(r[9])}
    return out


I1 = lfs_section_from("Table-1")
I3 = lfs_section_from("Table-3")
ck("lfs.ind_all_616", I1["All"]["est"] == 616 and I1["All"]["lo"] == 577 and I1["All"]["hi"] == 655, I1["All"])
ck("lfs.ind_c_58_f_48", I1["C"]["est"] == 58 and I1["F"]["est"] == 48 and I1["A"]["est"] == 9, (I1["C"], I1["F"], I1["A"]))
ck("lfs.ind_o7_all_119", I3["All"]["est"] == 119 and I3["C"]["est"] == 13 and I3["F"]["est"] == 12, I3["All"])
ck("lfs.ind_suppressed", I1["B"]["est"] is None and I1["D"]["est"] is None and I1["E"]["est"] is None, None)
ck("lfs.ind_services1", sum(I1[s]["est"] for s in ["G", "H", "I", "M", "N", "O", "P", "Q", "R", "S"]) == 474, None)
ck("lfs.ind_services3", sum(I3[s]["est"] for s in ["G", "H", "O", "P", "Q"]) == 69, None)
ck("lfs.ind_ratio_all", RES["external_lfs"]["industry_3yr"]["All"]["ratio_to_lfs_over7_employee_pct"] == 50.6
   and RES["external_lfs"]["industry_3yr"]["All"]["ratio_to_lfs_over7_combined_pct"] == 52.1, None)
ck("lfs.ind_ratio_c_f", RES["external_lfs"]["industry_3yr"]["C"]["ratio_over7_pct"] == 71.3
   and RES["external_lfs"]["industry_3yr"]["F"]["ratio_over7_pct"] == 31.9, None)
ck("lfs.annual_latest", RES["external_lfs"]["summary"]["latest_2025_26"]["ratio_upper_pct"] == 40.2
   and RES["external_lfs"]["summary"]["latest_2025_26"]["ratio_lower_pct"] == 28.5
   and RES["external_lfs"]["summary"]["latest_2025_26"]["ratio_combined_pct"] == 41.4, None)

ext = read_csv("external_lfs_annual_panel.csv")
ck("ext.panel_rows_26", len(ext) == 26, len(ext))
row2526 = [r for r in ext if r["year"] == "2025/26"][0]
ck("ext.panel_2025_26", float(row2526["ratio_total_to_lfs_pct"]) == 40.2 and row2526["lfs_definition"] == "over-7-day", row2526)

# ------------------------------------------------------------------ 4 slopes
def slope(years, vals):
    xs = list(range(len(years)))
    ly = [math.log(v) for v in vals]
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ly) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    sst = sum((y - my) ** 2 for y in ly)
    ssr = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ly))
    return r2((math.exp(b) - 1) * 100, 2), r2(1 - ssr / sst, 3)


trs = {t["label"]: t for t in RES["trends"]}
y_fw = [y for y in t1_orders if y >= "1981"]
s, rq = slope(y_fw, [dnum(t1[y][5]) for y in y_fw])
ck("trend.fatal_workers_1981", s == trs["fatal_workers 1981-2025/26 all"]["slope_pct_per_year"] == -3.54 and rq == 0.929, (s, rq))
y_nf = [y for y in t3_orders if y >= "2014/15"]
s, rq = slope(y_nf, [dnum(t3e[y][6]) for y in y_nf])
ck("trend.nonfatal_2014", s == -2.28 and rq == 0.578, (s, rq))
y_nfp = [y for y in y_nf if y not in ("2020/21", "2021/22")]
s, rq = slope(y_nfp, [dnum(t3e[y][6]) for y in y_nfp])
ck("trend.nonfatal_2014_excl_pandemic", s == -2.81 and rq == 0.955, (s, rq))
s74, _ = slope(t1_orders, [dnum(t1[y][6]) for y in t1_orders])
s81, _ = slope(y_fw, [dnum(t1[y][6]) for y in y_fw])
ck("trend.excl_1974_1980", s74 == -4.21 and s81 == -4.2, (s74, s81))
ck("trend.fatal_rate_1981", trs["fatal_rate 1981-2025/26"]["slope_pct_per_year"] == -4.45, None)
ck("trend.public_1981_flat", trs["public 1981-2025/26"]["slope_pct_per_year"] == 0.1 and trs["public 1981-2025/26"]["r2"] == 0.0, None)

# ------------------------------------------------------------------ 5 rate vs count and smoothing
rv = RES["rate_vs_count"]["summary"]
ck("rv.summary", rv["fatal_agree"] == 5 and rv["fatal_flat"] == 2 and rv["nonfatal_agree"] == 5 and rv["nonfatal_disagree"] == 2
   and rv["fatal_no_rate"] == 1 and rv["nonfatal_no_rate"] == 1, rv)
ck("rv.1986_1990_nf_disagree", [i for i in RES["rate_vs_count"]["intervals"] if i["interval_id"] == "S03"][0]["nonfatal_direction"] == "disagree", None)
ck("rv.2014_2025_agree", [i for i in RES["rate_vs_count"]["intervals"] if i["interval_id"] == "S10"][0]["fatal_direction"] == "agree"
   and [i for i in RES["rate_vs_count"]["intervals"] if i["interval_id"] == "S10"][0]["nonfatal_direction"] == "agree", None)
sm = RES["robustness"]["S3_endpoint_smoothing"]
ck("smooth.27_of_29", sm["checks"] == 29 and sm["same_sign"] == 27 and len(sm["disagreements"]) == 2, sm["checks"])
ck("smooth.disagree_S05", all(d["interval_id"] == "S05" for d in sm["disagreements"]), None)

# ------------------------------------------------------------------ 6 shift-share independent recompute
def get_industry(sheet, status, year, name_prefix):
    for r in sheet:
        if len(r) > 10 and r[1] is not None and clean_year(r[1]) == year and str(r[0]).strip() == status:
            nm = str(r[2]).split("[")[0].strip().lower()
            if nm.startswith(name_prefix):
                return r
    return None


def shift_recompute(y0, y1):
    groups = ["agriculture", "mining and quarrying", "manufacturing", "construction",
              "gas, electricity", "service industries"]
    items = []
    for g in groups:
        r0 = get_industry(t3_rows[8:], "Employee", y0, g)
        r1 = get_industry(t3_rows[8:], "Employee", y1, g)
        c0, rr0 = dnum(r0[6]), dnum(r0[10])
        c1, rr1 = dnum(r1[6]), dnum(r1[10])
        e0, e1 = c0 / rr0 * 100000.0, c1 / rr1 * 100000.0
        items.append([c0, c1, rr0, rr1, e0, e1])
    E0 = sum(x[4] for x in items)
    E1 = sum(x[5] for x in items)
    R0 = sum(x[4] / E0 * x[2] for x in items)
    R1 = sum(x[5] / E1 * x[3] for x in items)
    within = sum(x[4] / E0 * (x[3] - x[2]) for x in items)
    between = sum((x[5] / E1 - x[4] / E0) * x[2] for x in items)
    inter = sum((x[5] / E1 - x[4] / E0) * (x[3] - x[2]) for x in items)
    return r2(R0), r2(R1), r2(within), r2(between), r2(inter)


for w in RES["shift_share"]:
    y0, y1 = w["start_year"], w["end_year"]
    if w["table"] == "Table1":
        continue
    R0, R1, wi, be, it = shift_recompute(y0, y1)
    ck(f"ss.{w['window_id']}.recompute", abs(R0 - w["derived_rate_start"]) < 0.02 and abs(R1 - w["derived_rate_end"]) < 0.02
       and abs(wi - w["within_rate_component"]) < 0.02 and abs(be - w["between_composition_component"]) < 0.02
       and abs(it - w["interaction_component"]) < 0.02, (R0, R1, wi, be, it))
    ck(f"ss.{w['window_id']}.identity", abs((w["within_rate_component"] + w["between_composition_component"] + w["interaction_component"]) - w["delta_rate_derived"]) < 0.05, None)
ck("ss.within_dominant", all(abs(w["within_share_of_delta_pct"]) > 90 for w in RES["shift_share"] if w["window_id"] in ("W1", "W2", "W3")), None)
ck("ss.w4_between_larger", RES["shift_share"][3]["between_share_of_delta_pct"] > RES["shift_share"][3]["within_share_of_delta_pct"], None)

# robustness S9 independent
svc96 = dnum(t2["1996/97"][10]) / dnum(t2["1996/97"][3])
ck("rob.S9.service_share", r2(svc96 * 100, 1) == 95.6 and RES["robustness"]["S9_public_railway_comparator"]["service_share_1996_2013_pct"] == 96.1, None)
ck("rob.S9.nonservice", RES["robustness"]["S9_public_railway_comparator"]["non_service_change_1996_2013_pct"] == -37.5
   and RES["robustness"]["S9_public_railway_comparator"]["non_service_change_2014_2025_pct"] == -18.75, None)
ck("rob.S4.counts", RES["robustness"]["S4_counts_vs_rates"]["summary"]["fatal_agree"] == 5, None)
ck("rob.S6.threshold", RES["robustness"]["S6_counterfactual_bounds"]["threshold_2012_13"]["scenarios"][0]["residual_pct"] == -2.18, None)
ck("rob.S7.note", "46.2" in RES["robustness"]["S7_external_lfs"]["note"], None)

# ------------------------------------------------------------------ write result
elapsed = round(time.time() - t0, 1)
failed = sum(1 for c in CHECKS if not c["pass"])
out = {
    "script": "verify_stage2_ridhist.py",
    "script_sha256": sha256(SCRIPT),
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "elapsed_sec": elapsed,
    "checks_total": len(CHECKS),
    "passed": len(CHECKS) - failed,
    "failed": failed,
    "all_pass": failed == 0,
    "checks": CHECKS,
}
vp = S2 / "verify_stage2_result.json"
vp.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("VERIFY TOTAL", len(CHECKS), "PASSED", len(CHECKS) - failed, "FAILED", failed, "ELAPSED", elapsed)
print("OUT", vp, vp.stat().st_size, sha256(vp))
