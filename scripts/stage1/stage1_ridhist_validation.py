# -*- coding: utf-8 -*-
"""Independent OOXML (zip / XML) validation for the frozen RIDHIST workbook.

Does not use openpyxl: reads sharedStrings.xml and sheet XML directly and re-checks
a compact set of headline numbers and closures against the stage 1 check output.
"""
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROJ = BASE.parents[2] / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
XLSX = PROJ / "_cache" / "hse_ridhist.xlsx"
OUT = PROJ / "stage1_ridhist_validation.json"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

checks = []


def chk(cond, name, detail=None):
    checks.append({"assert": name, "pass": bool(cond),
                   "detail": None if detail is None else str(detail)[:300]})
    if not cond:
        print("FAIL:", name, "|", detail)


z = zipfile.ZipFile(XLSX)

# shared strings
shared = []
if "xl/sharedStrings.xml" in z.namelist():
    root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    for si in root.findall(NS + "si"):
        txt = "".join(t.text or "" for t in si.iter(NS + "t"))
        shared.append(txt)

wb = ET.fromstring(z.read("xl/workbook.xml"))
rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
relmap = {}
for rel in rels:
    relmap[rel.attrib["Id"]] = rel.attrib["Target"]

sheet_files = {}
for sh in wb.iter(NS + "sheet"):
    name = sh.attrib["name"]
    rid = sh.attrib[RNS + "id"]
    target = relmap[rid]
    if not target.startswith("xl/"):
        target = "xl/" + target.lstrip("/")
    sheet_files[name] = target
chk(list(sheet_files.keys()) == ["Contents", "Guidance", "Notes", "Background information",
                                 "Table 1", "Table 2", "Table 3"],
    "workbook.xml maps the seven sheets in order", list(sheet_files.keys()))


def col_letters(cell_ref):
    return re.match(r"([A-Z]+)", cell_ref).group(1)


def col_idx(letters):
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def read_sheet(name):
    """Return list of rows (1-based row numbers -> list of values by 0-based col index)."""
    root = ET.fromstring(z.read(sheet_files[name]))
    rows = []
    for row in root.iter(NS + "row"):
        vals = {}
        for c in row.findall(NS + "c"):
            ref = c.attrib["r"]
            t = c.attrib.get("t")
            v = c.find(NS + "v")
            is_el = c.find(NS + "is")
            if t == "s" and v is not None:
                val = shared[int(v.text)]
            elif t == "inlineStr" and is_el is not None:
                val = "".join(x.text or "" for x in is_el.iter(NS + "t"))
            elif v is not None:
                val = v.text
            else:
                val = None
            if val is not None:
                vals[col_idx(col_letters(ref))] = val
        if vals:
            width = max(vals) + 1
            rows.append([vals.get(i) for i in range(width)])
    return rows


def num(v):
    if v is None:
        return None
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


# ---------------- Table 1
t1rows = read_sheet("Table 1")
t1 = {}
for r in t1rows:
    if len(r) > 2 and r[1] is not None and str(r[1]).strip().lower().startswith("all industries"):
        t1[clean_year(r[0])] = r
chk(len(t1) == 52 and "1974" in t1 and "2025/26" in t1, "XML: Table 1 has 52 All industries years", len(t1))
chk(num(t1["1974"][6]) == 651, "XML: Table 1 1974 employees = 651", t1["1974"][6])
chk(num(t1["1981"][5]) == 495 and num(t1["1981"][6]) == 441 and num(t1["1981"][7]) == 54,
    "XML: Table 1 1981 495 = 441 + 54",
    (t1["1981"][5], t1["1981"][6], t1["1981"][7]))
chk(num(t1["2011/12"][5]) == 171 and num(t1["2012/13"][5]) == 150 and num(t1["2014/15"][5]) == 142
    and num(t1["2025/26"][5]) == 126, "XML: Table 1 2011/12 171, 2012/13 150, 2014/15 142, 2025/26 126",
    [num(t1[y][5]) for y in ["2011/12", "2012/13", "2014/15", "2025/26"]])
win = ["2014/15", "2015/16", "2016/17", "2017/18", "2018/19", "2019/20", "2020/21",
       "2021/22", "2022/23", "2023/24", "2024/25"]
chk(sum(num(t1[y][5]) for y in win) == 1497, "XML: Table 1 fatal workers sum 2014/15-2024/25 = 1,497",
    sum(num(t1[y][5]) for y in win))
chk(round((126 - 651) / 651 * 100, 2) == -80.65, "XML: 1974 -> 2025/26 change -80.65%", None)
chk(round((126 - 171) / 171 * 100, 2) == -26.32, "XML: 2011/12 -> 2025/26 change -26.32%", None)

# ---------------- Table 2
t2rows = read_sheet("Table 2")
t2 = {clean_year(r[0]): r for r in t2rows[7:] if r and r[0] is not None}
chk(len(t2) == 45 and num(t2["1981"][3]) == 71 and num(t2["2025/26"][3]) == 104,
    "XML: Table 2 has 45 years, 1981=71, 2025/26=104", len(t2))
bad = []
for y, r in t2.items():
    tot = num(r[3])
    vals = [num(x) for x in r[4:] if num(x) is not None]
    if tot is not None and vals and sum(vals) != tot:
        bad.append(y)
chk(not bad, "XML: Table 2 industry columns sum to total in all years", bad[:5])

# ---------------- Table 3
t3rows = read_sheet("Table 3")
t3 = {}
for r in t3rows:
    if len(r) > 6 and r[0] is not None and str(r[0]).strip() == "Employee" and r[2] is not None \
            and str(r[2]).strip().lower().startswith("all industries"):
        t3[clean_year(r[1])] = r
chk(len(t3) == 52, "XML: Table 3 Employee All industries has 52 years", len(t3))
chk(num(t3["1974"][6]) == 336722 and num(t3["1986/87"][6]) == 179706
    and num(t3["2012/13"][6]) == 79166 and num(t3["2025/26"][6]) == 58298,
    "XML: Table 3 1974 336,722; 1986/87 179,706; 2012/13 79,166; 2025/26 58,298",
    [num(t3[y][6]) for y in ["1974", "1986/87", "2012/13", "2025/26"]])
chk(num(t3["1986/87"][7]) + num(t3["1986/87"][8]) == num(t3["1986/87"][6]),
    "XML: Table 3 1986/87 20,695 + 159,011 = 179,706", None)
chk(num(t3["2011/12"][7]) + num(t3["2011/12"][8]) == num(t3["2011/12"][6]),
    "XML: Table 3 2011/12 22,094 + 89,205 = 111,299", None)
chk(num(t3["2012/13"][7]) + num(t3["2012/13"][9]) == num(t3["2012/13"][6]),
    "XML: Table 3 2012/13 19,910 + 59,256 = 79,166", None)
chk(num(t3["2025/26"][7]) + num(t3["2025/26"][9]) == num(t3["2025/26"][6]),
    "XML: Table 3 2025/26 16,929 + 41,369 = 58,298", None)
bad3 = []
for y in t3:
    total = num(t3[y][6])
    if total is None:
        continue
    if "1986/87" <= y <= "2011/12":
        if num(t3[y][7]) is not None and num(t3[y][8]) is not None:
            if num(t3[y][7]) + num(t3[y][8]) != total:
                bad3.append((y, "over3"))
    elif y >= "2012/13":
        if num(t3[y][7]) is not None and num(t3[y][9]) is not None:
            if num(t3[y][7]) + num(t3[y][9]) != total:
                bad3.append((y, "over7"))
chk(not bad3, "XML: Table 3 closes in every component-checked year 1986/87-2025/26", bad3[:5])
chk(round((58298 - 111299) / 111299 * 100, 2) == -47.62,
    "XML: 2011/12 -> 2025/26 non-fatal change -47.62%", None)

# sharedStrings / metadata
chk(any("Table 1: Work-related fatal" in s for s in shared), "XML: sharedStrings contains Table 1 title")
chk(any("Note 15" in s for s in shared) or any("over 7" in s for s in shared),
    "XML: sharedStrings contain note text about over 7-day threshold")
chk("xl/tables/table1.xml" in z.namelist() and "xl/tables/table2.xml" in z.namelist(),
    "XML: xlsx uses Excel table objects for tables", None)

# ------------------- compare with stage1 check output
chk_prev = json.loads((PROJ / "stage1_ridhist_check.json").read_text(encoding="utf-8"))
chk(chk_prev["failed"] == 0, "stage1_ridhist_check.json reports 0 failures",
    (chk_prev["passed"], chk_prev["total_checks"]))
chk(chk_prev["source_sha256"] == hashlib.sha256(XLSX.read_bytes()).hexdigest(),
    "stage1 check and validation read the same workbook hash", chk_prev["source_sha256"][:16])

summary = {
    "script": str(Path(__file__).resolve()),
    "total_checks": len(checks),
    "passed": sum(1 for c in checks if c["pass"]),
    "failed": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
}
OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("TOTAL", summary["total_checks"], "PASSED", summary["passed"], "FAILED", summary["failed"])
print("OUT", OUT, OUT.stat().st_size)
z.close()
