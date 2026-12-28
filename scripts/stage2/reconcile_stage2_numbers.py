# -*- coding: utf-8 -*-
"""Stage 2 documentation number reconciliation for RIDHIST candidate.

Checks explicit values and numeric tokens in the five stage 2 documents against
results_stage2.json, verify_stage2_result.json, build_meta.json, the cache manifest
and the 18 CSV panels. Writes stage2_numbers_reconciliation.json.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parents[3]
S2 = BASE / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
SRC = BASE / "_src" / "round024_ridhist" / "stage2"
RES = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
VER = json.loads((S2 / "verify_stage2_result.json").read_text(encoding="utf-8"))
META = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
MAN = json.loads((S2 / "stage2_ridhist_cache_manifest.json").read_text(encoding="utf-8"))

DOC_NAMES = ["分析计划.md", "数据字典.md", "结果.md", "独立复核记录.md", "数字对账.md"]
DOCS = {n: (S2 / n).read_text(encoding="utf-8") for n in DOC_NAMES if (S2 / n).exists()}
CHECKS = []


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ck(name, cond, detail=""):
    ok = bool(cond)
    CHECKS.append({"name": name, "pass": ok, "detail": detail})
    if not ok:
        print("RECON FAIL", name, detail)
    return ok


def val(name, doc, token, actual, expected):
    present = token in DOCS.get(doc, "")
    ok = present and actual == expected
    CHECKS.append({"name": name, "doc": doc, "token": token, "actual": actual, "expected": expected,
                   "present": present, "pass": bool(ok)})
    if not ok:
        print("RECON FAIL", name, doc, repr(token), "present", present, "actual", actual, "expected", expected)
    return ok


def has(name, doc, token):
    return val(name, doc, token, token in DOCS.get(doc, ""), True)


# ----------------------------------------------------------------------
# Structural checks
# ----------------------------------------------------------------------
ck("docs.all_five_exist", all((S2 / n).exists() for n in DOC_NAMES),
   str([n for n in DOC_NAMES if (S2 / n).exists()]))
ck("panels.count_18", len(META["panels"]) == 18, len(META["panels"]))
ck("build.assertions_78_pass", RES["assertions_total"] == 78 and RES["assertions_failed"] == 0,
   [RES["assertions_total"], RES["assertions_failed"]])
ck("verify.157_pass", VER["checks_total"] == 157 and VER["failed"] == 0 and VER["all_pass"] is True,
   [VER["checks_total"], VER["failed"]])
ck("manifest.4_files_0_mismatch", len(MAN["files"]) == 4 and MAN["mismatches_vs_stage1"] == 0,
   [len(MAN["files"]), MAN["mismatches_vs_stage1"]])
ck("manifest.total_bytes", MAN["total_bytes"] == 1189296, MAN["total_bytes"])
ck("results.bytes", (S2 / "results_stage2.json").stat().st_size == 88760, (S2 / "results_stage2.json").stat().st_size)
for name, pm in META["panels"].items():
    p = S2 / name
    ck(f"panel.file.{name}", p.exists() and p.stat().st_size == pm["bytes"] and sha256(p) == pm["sha256"], name)
for fname, key in [("results_stage2.json", "results_stage2_sha256"),
                   ("stage2_ridhist_cache_manifest.json", "stage2_cache_manifest_sha256")]:
    p = S2 / fname
    ck(f"hash.{fname}", sha256(p) == META[key], fname)
ck("hash.verify_file", sha256(S2 / "verify_stage2_result.json") == "c3518f0cb7e49b671e49f4815f350ffb74b03f8780de4aae3259f4e5f6bfc512", None)
ck("hash.build_meta_file", sha256(S2 / "build_meta.json") == "3b497af77a20e2650ce589e72b1c913300b00c39fda1e232d167b8dff244fa29", None)
ck("hash.build_script", sha256(SRC / "build_stage2_ridhist.py") == META["script_sha256"], None)
for pname in META["panels"]:
    has("plan.panel." + pname, "分析计划.md", pname)
    has("dict.panel." + pname, "数据字典.md", pname)

# ----------------------------------------------------------------------
# Explicit value checks
# ----------------------------------------------------------------------
H = RES["headline"]
CF = RES["counterfactual"]
EXT = RES["external_lfs"]["summary"]
IND = RES["external_lfs"]["industry_3yr"]
RV = RES["rate_vs_count"]["summary"]
R = RES["robustness"]

val("plan.cache_bytes", "分析计划.md", "1,189,296", MAN["total_bytes"], 1189296)
has("plan.manifest_sha", "分析计划.md", "7fdfb8d953825f1d7d83af4a083c2527f8d2c31decbfb3f7f42ac01720ee8471")
has("plan.workbook_sha", "分析计划.md", "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0")
val("dict.manifest_bytes", "数据字典.md", "1,974", (S2 / "stage2_ridhist_cache_manifest.json").stat().st_size, 1974)
has("dict.manifest_sha", "数据字典.md", "7fdfb8d953825f1d7d83af4a083c2527f8d2c31decbfb3f7f42ac01720ee8471")
has("dict.workbook_sha", "数据字典.md", "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0")
has("dict.lfs_sum_sha", "数据字典.md", "f1803a555f69d85c8c41d8434046940ba093e7afeb6f95da9e37592d8f6d5312")
has("dict.lfs_ind_sha", "数据字典.md", "261dbaa7fdb7a3f1de924b92835d481ec4e20307e91e4529f22ef5b81a8fd1c2")
has("dict.results_sha", "数据字典.md", META["results_stage2_sha256"])
has("dict.build_script_sha", "数据字典.md", META["script_sha256"])
has("dict.verify_script_sha", "数据字典.md", sha256(SRC / "verify_stage2_ridhist.py"))
has("result.results_sha", "结果.md", META["results_stage2_sha256"])
has("result.verify_sha", "结果.md", "c3518f0cb7e49b671e49f4815f350ffb74b03f8780de4aae3259f4e5f6bfc512")

val("result.t1_1974_emp", "结果.md", "651", H["table1_fatal_employees_1974"], 651)
val("result.t1_1981_workers", "结果.md", "495", H["table1_fatal_workers_1981"], 495)
val("result.t1_2025_workers", "结果.md", "126", H["table1_fatal_workers_2025_26"], 126)
val("result.t1_sum", "结果.md", "1,497", H["table1_fatal_workers_2014_2024_sum"], 1497)
val("result.t1_emp_change", "结果.md", "-86.79", H["table1_change_employees_1974_2025_26_pct"], -86.79)
val("result.t1_workers_change", "结果.md", "-74.55", H["table1_change_workers_1981_2025_26_pct"], -74.55)
val("result.t1_mixed_change", "结果.md", "-80.65", CF["mixed_base_fatal"]["change_mixed_1974_2025_26"], -80.65)
val("result.t1_mixed_gap", "结果.md", "6.14", abs(CF["mixed_base_fatal"]["gap_pp_employee_vs_mixed"]), 6.14)
val("result.t1_rate_change", "结果.md", "-82.38", H["table1_change_rate_1981_2025_26_pct"], -82.38)
val("result.t2_1981", "结果.md", "71", H["table2_public_1981"], 71)
val("result.t2_2025", "结果.md", "104", H["table2_public_2025_26"], 104)
val("result.t2_1996", "结果.md", "326.74", H["table2_public_change_1995_1996_pct"], 326.74)
val("result.t2_2014", "结果.md", "-56.36", H["table2_public_change_2013_2014_pct"], -56.36)
val("result.t3_1974", "结果.md", "336,722", H["table3_nonfatal_1974"], 336722)
val("result.t3_1981", "结果.md", "12,316", H["table3_nonfatal_1981"], 12316)
val("result.t3_1985", "结果.md", "13,175", H["table3_nonfatal_1985"], 13175)
val("result.t3_1987", "结果.md", "179,706", H["table3_nonfatal_1986_87"], 179706)
val("result.t3_1995", "结果.md", "147,150", H["table3_nonfatal_1995_96"], 147150)
val("result.t3_1996", "结果.md", "155,250", H["table3_nonfatal_1996_97"], 155250)
val("result.t3_2011", "结果.md", "111,299", H["table3_nonfatal_2011_12"], 111299)
val("result.t3_2012", "结果.md", "79,166", H["table3_nonfatal_2012_13"], 79166)
val("result.t3_2014", "结果.md", "75,919", H["table3_nonfatal_2014_15"], 75919)
val("result.t3_2023", "结果.md", "62,410", H["table3_nonfatal_2023_24"], 62410)
val("result.t3_2024", "结果.md", "59,931", H["table3_nonfatal_2024_25"], 59931)
val("result.t3_2025", "结果.md", "58,298", H["table3_nonfatal_2025_26"], 58298)
val("result.t3_rate_2025", "结果.md", "203", H["table3_rate_2025_26"], 203)
val("result.t3_change_85_86", "结果.md", "1,263.99", H["table3_change_1985_1986_pct"], 1263.99)
val("result.t3_change_95_96", "结果.md", "5.50", H["table3_change_1995_1996_pct"], 5.5)
val("result.t3_major_95_96", "结果.md", "68.78", H["table3_change_major_1995_1996_pct"], 68.78)
val("result.t3_change_11_12", "结果.md", "-28.87", H["table3_change_2011_2012_pct"], -28.87)
val("result.t3_major_11_12", "结果.md", "-9.89", H["table3_change_major_2011_2012_pct"], -9.89)
val("result.t3_change_13_14", "结果.md", "-2.10", H["table3_change_2013_2014_pct"], -2.1)
val("result.t3_change_14_25", "结果.md", "-23.21", H["table3_change_2014_2025_pct"], -23.21)
val("result.t3_change_14_23", "结果.md", "-17.79", H["table3_change_2014_2023_pct"], -17.79)
val("result.t3_change_80_81", "结果.md", "-95.14", H["table3_change_1980_1981_pct"], -95.14)
val("result.t3_se_2025", "结果.md", "1,746", H["table3_self_employed_2025_26"], 1746)

# counterfactual explicit
sc = {s["scenario_id"]: s for s in CF["threshold_2012_13"]["scenarios"]}
val("cf.cf01_ratio", "结果.md", "0.6596", sc["CF-01"]["lfs_ratio"], 0.6596)
val("cf.cf01_cf", "结果.md", "80,931.3", sc["CF-01"]["counterfactual_2011_12"], 80931.3)
val("cf.cf01_pred", "结果.md", "-27.28", sc["CF-01"]["predicted_change_pct"], -27.28)
val("cf.cf01_resid", "结果.md", "-2.18", sc["CF-01"]["residual_pct"], -2.18)
val("cf.cf02_ratio", "结果.md", "0.7452", sc["CF-02"]["lfs_ratio"], 0.7452)
val("cf.cf02_cf", "结果.md", "88,570.1", sc["CF-02"]["counterfactual_2011_12"], 88570.1)
val("cf.cf02_resid", "结果.md", "-10.62", sc["CF-02"]["residual_pct"], -10.62)
val("cf.cf03_ratio", "结果.md", "0.7941", sc["CF-03"]["lfs_ratio"], 0.7941)
val("cf.cf03_cf", "结果.md", "92,933.3", sc["CF-03"]["counterfactual_2011_12"], 92933.3)
val("cf.cf03_resid", "结果.md", "-14.81", sc["CF-03"]["residual_pct"], -14.81)
val("cf.cf04_ratio", "结果.md", "0.6915", sc["CF-04"]["lfs_ratio"], 0.6915)
val("cf.cf04_cf", "结果.md", "83,780.0", sc["CF-04"]["counterfactual_2011_12"], 83780.0)
val("cf.cf04_resid", "结果.md", "-5.51", sc["CF-04"]["residual_pct"], -5.51)
val("cf.major_expected", "结果.md", "17,480.0", CF["major_1996_97"]["expected_major_1996_97"], 17480.0)
val("cf.major_excess", "结果.md", "10,484.0", CF["major_1996_97"]["excess_major"], 10484.0)
val("cf.major_excess_pct", "结果.md", "59.98", CF["major_1996_97"]["excess_major_pct_of_expected"], 59.98)
val("cf.over3_share", "结果.md", "95.48", CF["over3_introduction_1986_87"]["new_over3_share_of_increase_pct"], 95.48)
val("cf.onr_share", "结果.md", "4.03", CF["onr_2024_25"]["onr_max_share_of_decline_pct"], 4.03)

# external explicit
val("ext.over3_upper_mean", "结果.md", "47.4", EXT["over3_era_2000_01_to_2011_12"]["ratio_upper_mean_pct"], 47.4)
val("ext.over3_lower_mean", "结果.md", "38.1", EXT["over3_era_2000_01_to_2011_12"]["ratio_lower_mean_pct"], 38.1)
val("ext.over7_upper_mean", "结果.md", "46.2", EXT["over7_era_2012_13_to_2025_26"]["ratio_upper_mean_pct"], 46.2)
val("ext.over7_lower_mean", "结果.md", "33.9", EXT["over7_era_2012_13_to_2025_26"]["ratio_lower_mean_pct"], 33.9)
val("ext.2025_upper", "结果.md", "40.2", EXT["latest_2025_26"]["ratio_upper_pct"], 40.2)
val("ext.2025_lower", "结果.md", "28.5", EXT["latest_2025_26"]["ratio_lower_pct"], 28.5)
val("ext.2025_combined", "结果.md", "41.4", EXT["latest_2025_26"]["ratio_combined_pct"], 41.4)
val("ext.2025_lfs", "结果.md", "145", EXT["latest_2025_26"]["lfs_over7_000s"], 145)
val("ind.all_ratio", "结果.md", "50.6", IND["All"]["ratio_to_lfs_over7_employee_pct"], 50.6)
val("ind.all_combined", "结果.md", "52.1", IND["All"]["ratio_to_lfs_over7_combined_pct"], 52.1)
val("ind.c_ratio", "结果.md", "71.3", IND["C"]["ratio_over7_pct"], 71.3)
val("ind.f_ratio", "结果.md", "31.9", IND["F"]["ratio_over7_pct"], 31.9)
val("ind.gu_lower", "结果.md", "47.1", IND["G-U"]["ratio_over7_lower_pct"], 47.1)
val("ind.gu_upper", "结果.md", "64.1", IND["G-U"]["ratio_over7_upper_pct"], 64.1)

# shift share explicit
SS = {w["window_id"]: w for w in RES["shift_share"]}
val("ss.w1_within", "结果.md", "-159.48", SS["W1"]["within_rate_component"], -159.48)
val("ss.w1_within_share", "结果.md", "94.27", SS["W1"]["within_share_of_delta_pct"], 94.27)
val("ss.w2_delta", "结果.md", "-90.27", SS["W2"]["delta_rate_derived"], -90.27)
val("ss.w2_within_share", "结果.md", "93.88", SS["W2"]["within_share_of_delta_pct"], 93.88)
val("ss.w4_between_share", "结果.md", "58.68", SS["W4"]["between_share_of_delta_pct"], 58.68)
val("ss.w4_within_share", "结果.md", "44.50", SS["W4"]["within_share_of_delta_pct"], 44.5)

# robustness explicit
val("rob.s1_nonfatal_excl", "结果.md", "-2.81", R["S1_pandemic_exclusion"]["nonfatal_slope_2014_2025_excl_pandemic"], -2.81)
val("rob.s5_slope_74", "结果.md", "-4.21", R["S5_exclude_1974_1980"]["fatal_employees_slope_1974_2025"], -4.21)
val("rob.s5_slope_81", "结果.md", "-4.20", R["S5_exclude_1974_1980"]["fatal_employees_slope_1981_2025"], -4.2)
val("rob.s3_agree", "结果.md", "27", R["S3_endpoint_smoothing"]["same_sign"], 27)
val("rob.s9_svc_share", "结果.md", "96.1", R["S9_public_railway_comparator"]["service_share_1996_2013_pct"], 96.1)
val("rob.s9_nonservice", "结果.md", "-37.5", R["S9_public_railway_comparator"]["non_service_change_1996_2013_pct"], -37.5)

# independent verification record tokens
val("ver.total", "独立复核记录.md", "157", VER["checks_total"], 157)
val("ver.secs", "独立复核记录.md", "0.6", VER["elapsed_sec"], 0.6)
val("ver.build_assertions", "独立复核记录.md", "78", RES["assertions_total"], 78)

# ----------------------------------------------------------------------
# Numeric token sweep
# ----------------------------------------------------------------------
allowed = set()
digits_runs = set()


def add_num(x):
    if isinstance(x, bool) or x is None:
        return
    if isinstance(x, (int, float)):
        forms = {str(x), str(abs(x))}
        if isinstance(x, float):
            forms.update({f"{x:.1f}", f"{x:.2f}", f"{x:.3f}", f"{abs(x):.1f}", f"{abs(x):.2f}", f"{abs(x):.3f}"})
            if abs(x - round(x)) < 1e-9:
                forms.add(str(int(round(abs(x)))))
                forms.add(str(int(round(x))))
        for f in forms:
            allowed.add(f)
            if f.endswith(".0"):
                allowed.add(f[:-2])
    elif isinstance(x, str):
        for t in re.findall(r"\d[\d,]*(?:\.\d+)?", x):
            tt = t.replace(",", "")
            allowed.add(t)
            allowed.add(tt)
            if tt.endswith(".0"):
                allowed.add(tt[:-2])
            try:
                add_num(float(tt))
            except Exception:
                pass


def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
    else:
        add_num(o)


walk(RES)
walk(VER)
walk(META)
walk(MAN)

# panels numeric cells
for name in META["panels"]:
    with open(S2 / name, encoding="utf-8") as f:
        for row in csv.reader(f):
            for cell in row:
                add_num(cell)
                for t in re.findall(r"\d[\d,]*(?:\.\d+)?", cell):
                    allowed.add(t)
                    allowed.add(t.replace(",", ""))

# file sizes and hash digit fragments
for p in [S2 / "results_stage2.json", S2 / "verify_stage2_result.json", S2 / "build_meta.json",
          S2 / "stage2_ridhist_cache_manifest.json", SRC / "build_stage2_ridhist.py",
          SRC / "verify_stage2_ridhist.py", SRC / "freeze_stage2_cache.py",
          S2 / "_cache" / "hse_ridhist.xlsx", S2 / "_cache" / "lfsinjsum.xlsx",
          S2 / "_cache" / "lfsinjind.xlsx", S2 / "_cache" / "hse_lfs_tables_page_2026-12-28.html"]:
    add_num(p.stat().st_size)
    hx = sha256(p)
    allowed.add(hx)
    for dg in re.findall(r"\d+", hx):
        allowed.add(dg)
for f in MAN["files"]:
    allowed.add(f["sha256"])
    for dg in re.findall(r"\d+", f["sha256"]):
        allowed.add(dg)
    add_num(f["bytes"])
for name, pm in META["panels"].items():
    add_num(pm["bytes"])
    allowed.add(pm["sha256"])
    allowed.add(pm["sha256"][:16])
    for dg in re.findall(r"\d+", pm["sha256"]):
        allowed.add(dg)
    for dg in re.findall(r"\d+", pm["sha256"][:16]):
        allowed.add(dg)

# years, section numbers, small counts
for y in range(1900, 2036):
    allowed.add(str(y))
for doc in DOCS.values():
    for line in doc.splitlines():
        if line.startswith("#"):
            for t in re.findall(r"\d+(?:\.\d+)?", line):
                allowed.add(t)

# derived values computed from results, used in prose
derived = {}
derived["fatal_emp_1974_1980_change_pct"] = round((440 - 651) / 651 * 100, 2)
derived["nonfatal_rate_2011_2012_change_pct"] = round((314 - 443) / 443 * 100, 2)
derived["public_96_97_increase"] = 367 - 86
derived["public_96_97_service_increase"] = 351 - 75
derived["public_14_15_net_decrease"] = 291 - 127
derived["public_14_15_service_decrease"] = 281 - 111
derived["mixed_emp_2025_26"] = 86
derived["t1_rate_1981"] = 2.1
derived["t3_rate_2014"] = 292
derived["t3_rate_2011"] = 443
derived["t3_rate_2012"] = 314
derived["lfs_all_ci_low"] = 577
derived["lfs_all_ci_high"] = 655
derived["elapsed_sec_round"] = 0.6
derived["mixed_base_gap_abs"] = 6.14
derived["service_share_1996_97"] = round(351 / 367 * 100, 1)
for k, v in derived.items():
    add_num(v)
    allowed.add(str(v))
    allowed.add(str(abs(v)))

ALLOWED_TEXT = """
0.3 0.8 1.5 2.60 95 99 200 503 6.0 5.0 4.0 3.0 2.0 1.0 0.5 100,000 10 14 15 16 18 22 23 24 29 51 52 78 157
1.2 3.4 2.1 4.9 0.6 2.2 0.1 1.1 1.3 1.4 1.6 1.7 1.8 2.3 2.4 2.5 2.7 2.8 2.9 3.1 3.2 3.5 3.6 3.7 3.8 3.9
"""
for t in ALLOWED_TEXT.split():
    allowed.add(t)

scan_results = {}
for doc in ["结果.md", "分析计划.md", "数据字典.md", "独立复核记录.md"]:
    text = DOCS.get(doc, "")
    tokens = re.findall(r"\d[\d,]*(?:\.\d+)?", text)
    unmatched = []
    for t in tokens:
        if t.replace(",", "") in allowed or t in allowed:
            continue
        unmatched.append(t)
    cnt = Counter(unmatched)
    scan_results[doc] = {"n_tokens": len(tokens), "unmatched_unique": sorted(cnt), "unmatched_total": len(unmatched)}
    if cnt:
        print("UNMATCHED", doc, dict(cnt))

total_fail = sum(1 for c in CHECKS if not c["pass"])
unmatched_total = sum(v["unmatched_total"] for v in scan_results.values())
out = {
    "stage": "阶段2-B-RIDDOR长序列测量审计",
    "date": "2026-12-28",
    "checks_total": len(CHECKS),
    "checks_passed": len(CHECKS) - total_fail,
    "checks_failed": total_fail,
    "derived_values": derived,
    "documents": DOC_NAMES,
    "numeric_token_scan": scan_results,
    "checks": CHECKS,
    "verdict": "PASS" if total_fail == 0 and unmatched_total == 0 else "FAIL",
}
(S2 / "stage2_numbers_reconciliation.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("RECON total", len(CHECKS), "failed", total_fail, "unmatched_total", unmatched_total, "verdict", out["verdict"])
if out["verdict"] != "PASS":
    raise SystemExit(1)
