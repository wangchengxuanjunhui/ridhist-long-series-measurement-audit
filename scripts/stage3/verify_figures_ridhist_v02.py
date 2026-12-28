#!/usr/bin/env python3
"""Independent verification of the three RIDDOR stage-3 figures and their sources.

Re-reads the frozen stage-2 panels and results_stage2.json, the generated source
CSVs, figure_captions.md and figure_sources.json, and checks raster metadata
(600 dpi, 4016 px width, TIFF LZW compression) and byte-level hashes.
Writes verify_figures_result.json next to the script.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE2 = ROOT / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
STAGE3 = ROOT / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
FIG = STAGE3 / "figures"
OUT = Path(__file__).resolve().parent / "verify_figures_result_v02.json"

checks: list[tuple[bool, str]] = []


def chk(cond: bool, label: str) -> None:
    checks.append((bool(cond), label))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


R = json.loads((STAGE2 / "results_stage2.json").read_text(encoding="utf-8"))
SOURCES = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
CAPTIONS = (FIG / "figure_captions.md").read_text(encoding="utf-8")

# 1. required files
expected_files = [
    "Figure1_RIDDOR_long_series.png", "Figure1_RIDDOR_long_series.tif", "Figure1_source.csv",
    "Figure2_LFS_coverage_counterfactual.png", "Figure2_LFS_coverage_counterfactual.tif", "Figure2_source.csv",
    "Figure3_shiftshare_robustness.png", "Figure3_shiftshare_robustness.tif", "Figure3_source.csv",
    "figure_captions.md", "figure_sources.json",
]
for name in expected_files:
    chk((FIG / name).is_file() and (FIG / name).stat().st_size > 0, f"file exists and non-empty: {name}")

# 2. manifest and hashes
chk(len(SOURCES["figures"]) == 3, "figure_sources.json lists 3 figures")
chk(SOURCES["source_results_sha256"] == sha(STAGE2 / "results_stage2.json"), "source_results_sha256 matches results_stage2.json")
chk(SOURCES["source_results_sha256"] == "d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea", "results_stage2.json sha256 equals frozen stage-2 value")
chk(SOURCES["captions_sha256"] == sha(FIG / "figure_captions.md"), "captions_sha256 matches figure_captions.md")
chk(SOURCES["generated_script_sha256"] == sha(Path(__file__).resolve().parent / "make_figures_ridhist_v02.py"), "generated_script_sha256 matches make_figures_ridhist_v02.py")

for entry in SOURCES["figures"]:
    for key in ("png", "tif"):
        m = entry[key]
        p = FIG / m["file"]
        chk(p.is_file(), f"{m['file']} exists")
        chk(m["bytes"] == p.stat().st_size, f"{m['file']} byte size matches manifest ({p.stat().st_size})")
        chk(m["sha256"] == sha(p), f"{m['file']} sha256 matches manifest")
        with Image.open(p) as im:
            chk(im.size == (m["width_px"], m["height_px"]), f"{m['file']} dimensions match manifest {im.size}")
            chk(im.size[0] == 4016, f"{m['file']} width is 4016 px (170 mm at 600 dpi)")
            dpi = im.info.get("dpi")
            chk(dpi is not None and abs(float(dpi[0]) - 600.0) < 0.01 and abs(float(dpi[1]) - 600.0) < 0.01, f"{m['file']} dpi is 600x600 ({dpi})")
            chk(im.mode == "RGB", f"{m['file']} mode is RGB ({im.mode})")
            if key == "tif":
                chk(im.info.get("compression") == "tiff_lzw", f"{m['file']} TIFF compression is LZW ({im.info.get('compression')})")
    csvp = FIG / entry["source_csv"]
    chk(entry["source_csv_sha256"] == sha(csvp), f"{entry['source_csv']} sha256 matches manifest")
    chk(entry["source_csv_bytes"] == csvp.stat().st_size, f"{entry['source_csv']} bytes match manifest")

# 3. Figure 1 source CSV vs stage-2 panels
t1 = {r["year"]: r for r in read_csv(STAGE2 / "annual_table1_fatal.csv")}
t2 = {r["year"]: r for r in read_csv(STAGE2 / "annual_table2_public.csv")}
t3 = {r["year"]: r for r in read_csv(STAGE2 / "annual_table3_nonfatal.csv")}
f1 = read_csv(FIG / "Figure1_source.csv")
chk(len(f1) == 52, "Figure1_source.csv has 52 year rows")
chk([r["year"] for r in f1] == list(t1.keys()), "Figure1_source.csv year order matches annual_table1_fatal.csv")
f1_by_year = {r["year"]: r for r in f1}
mismatch = 0
for y in t3:
    r1, r3 = f1_by_year[y], t3[y]
    if r1["table3_nonfatal_employee_total"] != r3["employee_total"]:
        mismatch += 1
    if r1["table3_rate_employee_total"] != (r3["rate_employee_total"] or ""):
        mismatch += 1
    if r1["table1_fatal_employees"] != (t1[y]["fatal_employees"] or ""):
        mismatch += 1
    if r1["table1_fatal_workers"] != (t1[y]["fatal_workers"] or ""):
        mismatch += 1
    if y in t2:
        if r1["table2_public"] != t2[y]["total_public"]:
            mismatch += 1
    else:
        if r1["table2_public"] != "":
            mismatch += 1
chk(mismatch == 0, f"Figure1_source.csv values match stage-2 annual panels (mismatches={mismatch})")
chk(f1_by_year["1974"]["table1_fatal_employees"] == "651", "Figure1 1974 employees = 651")
chk(f1_by_year["1981"]["table1_fatal_workers"] == "495", "Figure1 1981 workers = 495")
chk(f1_by_year["2025/26"]["table1_fatal_workers"] == "126", "Figure1 2025/26 workers = 126")
chk(f1_by_year["1981"]["table1_fatal_workers"] != f1_by_year["1980"]["table1_fatal_employees"], "Figure1 1981 break preserved")
chk(f1_by_year["1996/97"]["table2_public"] == "367", "Figure1 1996/97 public = 367")
chk(f1_by_year["2014/15"]["table2_public"] == "127", "Figure1 2014/15 public = 127")
chk(f1_by_year["1981"]["table3_nonfatal_employee_total"] == "12316", "Figure1 1981 non-fatal = 12,316")
chk(f1_by_year["1986/87"]["table3_nonfatal_employee_total"] == "179706", "Figure1 1986/87 non-fatal = 179,706")
chk(f1_by_year["2012/13"]["table3_nonfatal_employee_total"] == "79166", "Figure1 2012/13 non-fatal = 79,166")
chk(f1_by_year["2025/26"]["table3_nonfatal_employee_total"] == "58298", "Figure1 2025/26 non-fatal = 58,298")
chk(f1_by_year["2025/26"]["table3_rate_employee_total"] == "203", "Figure1 2025/26 rate = 203")
ivs = [r["interval_id"] for r in read_csv(STAGE2 / "comparability_intervals.csv") if r["applies_to"] == "Table1_Table3"]
chk(ivs == ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08", "I09", "I10"], "10 Table1/Table3 intervals")
expected_s = ["S" + i[1:] for i in ivs]
chk(set(f1_by_year[y]["interval_id"] for y in t3) == set(expected_s), "Figure1_source.csv interval ids cover S01-S10")
chk(f1_by_year["1980"]["interval_id"] == "S01" and f1_by_year["1981"]["interval_id"] == "S02", "Figure1_source.csv interval boundaries correct at 1981 (S01/S02)")
chk(f1_by_year["2012/13"]["interval_id"] == "S08", "Figure1_source.csv interval S08 at 2012/13")
chk(f1_by_year["2014/15"]["interval_id"] == "S10", "Figure1_source.csv interval S10 starts at 2014/15")

# 4. Figure 2 source CSV vs stage-2 panels
lfs = read_csv(STAGE2 / "external_lfs_annual_panel.csv")
f2 = read_csv(FIG / "Figure2_source.csv")
panelA = [r for r in f2 if r["panel"] == "A" and r["series"] in ("lower_bound", "upper_bound")]
chk(len(panelA) == 52, "Figure2_source.csv has 52 annual bound rows (26 years x 2)")
lfs_by_year = {r["year"]: r for r in lfs}
bad = 0
for r in panelA:
    src = lfs_by_year.get(r["year_or_scenario"])
    if src is None:
        bad += 1
        continue
    col = "coverage_indicator_lower_pct" if r["series"] == "lower_bound" else "coverage_indicator_upper_pct"
    if abs(float(src[col]) - float(r["value"])) > 1e-9:
        bad += 1
    if r["definition_or_variant"] != src["lfs_definition"]:
        bad += 1
chk(bad == 0, f"Figure2_source.csv panel A rows match external_lfs_annual_panel.csv (mismatches={bad})")
means = [r for r in f2 if r["series"] == "upper_era_mean"]
chk(len(means) == 2 and {r["value"] for r in means} == {"47.4", "46.2"}, "Figure2_source.csv era means are 47.4 and 46.2")
chk(R["external_lfs"]["summary"]["over3_era_2000_01_to_2011_12"]["ratio_upper_mean_pct"] == 47.4, "results_stage2 era mean over-3-day = 47.4")
chk(R["external_lfs"]["summary"]["over7_era_2012_13_to_2025_26"]["ratio_upper_mean_pct"] == 46.2, "results_stage2 era mean over-7-day = 46.2")
cf_rows = [r for r in f2 if r["panel"] == "B"]
chk(len(cf_rows) == 16, "Figure2_source.csv has 16 counterfactual rows (4 scenarios x 4 metrics)")
cf_src = {r["scenario_id"]: r for r in read_csv(STAGE2 / "counterfactual_bounds_panel.csv")}
cf_map = {
    "counterfactual_2011_12": "counterfactual_value",
    "observed_2012_13": "observed_baseline_value",
    "predicted_change_pct": "predicted_or_compared_change_pct",
    "residual_pct": "residual_pct",
}
bad = 0
for r in cf_rows:
    src = cf_src.get(r["year_or_scenario"])
    if src is None:
        bad += 1
        continue
    if abs(float(src[cf_map[r["series"]]]) - float(r["value"])) > 1e-9:
        bad += 1
chk(bad == 0, f"Figure2_source.csv panel B values match counterfactual_bounds_panel.csv (mismatches={bad})")
cf_vals = sorted(float(r["value"]) for r in cf_rows if r["series"] == "counterfactual_2011_12")
chk(cf_vals == [80931.3, 83780.0, 88570.1, 92933.3], f"Figure2 counterfactual bounds are 80,931.3 to 92,933.3 ({cf_vals})")
obs = {float(r["value"]) for r in cf_rows if r["series"] == "observed_2012_13"}
chk(obs == {79166.0}, "Figure2 observed 2012/13 baseline = 79,166")
resid = sorted(float(r["value"]) for r in cf_rows if r["series"] == "residual_pct")
chk(resid == [-14.81, -10.62, -5.51, -2.18], f"Figure2 residuals -2.18 to -14.81 ({resid})")

# 5. Figure 3 source CSV vs stage-2 panels
sh = read_csv(STAGE2 / "shift_share_summary_panel.csv")
sh_by_id = {r["window_id"]: r for r in sh}
f3 = read_csv(FIG / "Figure3_source.csv")
f3A = [r for r in f3 if r["panel"] == "A"]
f3B = [r for r in f3 if r["panel"] == "B"]
chk(len(f3A) == 4 and len(f3B) == 9, "Figure3_source.csv has 4 shift-share rows and 9 robustness rows")
bad = 0
for r in f3A:
    src = sh_by_id.get(r["id"])
    if src is None:
        bad += 1
        continue
    if abs(float(r["within_share_pct"]) - float(src["within_share_of_delta_pct"])) > 1e-9:
        bad += 1
    if abs(float(r["between_share_pct"]) - float(src["between_share_of_delta_pct"])) > 1e-9:
        bad += 1
    if abs(float(r["within_share_pct"]) + float(r["between_share_pct"]) + float(r["interaction_share_pct"]) - 100.0) > 1e-6:
        bad += 1
chk(bad == 0, f"Figure3_source.csv shift-share rows match stage-2 panel and sum to 100 (mismatches={bad})")
f3A_by = {r["id"]: r for r in f3A}
chk(f3A_by["W1"]["within_share_pct"] == "94.27" and f3A_by["W1"]["between_share_pct"] == "7.95", "Figure3 W1 94.27 / 7.95")
chk(f3A_by["W2"]["within_share_pct"] == "93.88" and f3A_by["W2"]["between_share_pct"] == "7.23", "Figure3 W2 93.88 / 7.23")
chk(f3A_by["W3"]["within_share_pct"] == "90.12", "Figure3 W3 within 90.12")
chk(f3A_by["W4"]["within_share_pct"] == "44.50" and f3A_by["W4"]["between_share_pct"] == "58.68", "Figure3 W4 44.50 / 58.68")
rob_panel = read_csv(STAGE2 / "robustness_summary_panel.csv")
rob_by = {r["scenario_id"]: r for r in rob_panel}
bad = 0
for r in f3B:
    src = rob_by.get(r["id"])
    if src is None:
        bad += 1
        continue
    if r["direction_consistent"] != src["direction_consistent"]:
        bad += 1
    expected_v = "1.00" if src["direction_consistent"] == "yes" else "0.58"
    if r["plotted_value"] != expected_v:
        bad += 1
chk(bad == 0, f"Figure3_source.csv robustness rows match robustness_summary_panel.csv (mismatches={bad})")
chk(sum(1 for r in f3B if r["direction_consistent"] == "yes") == 7, "Figure3 7 yes robustness checks")
chk(sum(1 for r in f3B if r["direction_consistent"] == "partial") == 2, "Figure3 2 partial robustness checks")
chk(rob_by["S3_endpoint_smoothing"]["direction_consistent"] == "partial", "Figure3 S3 is partial in stage-2 panel")
chk(rob_by["S4_counts_vs_rates"]["direction_consistent"] == "partial", "Figure3 S4 is partial in stage-2 panel")

# 6. captions content
cap_required = [
    "Figure 1", "Figure 2", "Figure 3", "1974", "2025/26", "651", "495", "126", "−74.55%", "−80.65%",
    "367", "127", "12,316", "−95.14%", "179,706", "+1,263.99%", "79,166", "−28.87%", "−23.21%",
    "47.4%", "46.2%", "40.2%", "28.5%", "80,931.3", "92,933.3", "−2.18%", "−14.81%",
    "94.27%", "93.88%", "58.68%", "27 of 29",
]
for tok in cap_required:
    chk(tok in CAPTIONS, f"figure_captions.md contains {tok}")
chk("S01 to S10" in CAPTIONS, "figure_captions.md mentions intervals S01 to S10")

failed = [c for c in checks if not c[0]]
result = {
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "passed": len(failed) == 0,
    "failed_checks": [c[1] for c in failed],
    "checks": [{"pass": c[0], "label": c[1]} for c in checks],
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks_total={len(checks)} failed={len(failed)}")
for c in failed:
    print("FAIL:", c[1])
print("wrote", OUT)
