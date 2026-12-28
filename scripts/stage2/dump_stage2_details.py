# -*- coding: utf-8 -*-
import json
from pathlib import Path
S2 = Path(__file__).resolve().parents[3] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
r = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
print("COVERAGE", json.dumps(r["coverage"], ensure_ascii=False))
print("\nINTERVALS T13")
for s in r["intervals"]["table1_table3"]:
    print(s["interval_id"], s["start"], s["end"], s["n_years"], s["code"])
print("INTERVALS T2")
for s in r["intervals"]["table2"]:
    print(s["interval_id"], s["start"], s["end"], s["n_years"], s["code"])
print("\nBREAKS")
for e in r["break_episodes"]:
    print(e["episode_year"], e["dimensions_changed"], e["break_class"], "fatalW", e["fatal_workers_pct_change"], "pub", e["public_total_pct_change"], "nf", e["nonfatal_total_pct_change"], "nfrate", e["nonfatal_rate_total_pct_change"])
print("\nCF", json.dumps(r["counterfactual"], ensure_ascii=False))
print("\nROB S1", json.dumps(r["robustness"]["S1_pandemic_exclusion"], ensure_ascii=False))
print("ROB S2", json.dumps(r["robustness"]["S2_exclude_provisional_revised"], ensure_ascii=False))
print("ROB S5", json.dumps(r["robustness"]["S5_exclude_1974_1980"], ensure_ascii=False))
print("ROB S9", json.dumps(r["robustness"]["S9_public_railway_comparator"], ensure_ascii=False))
print("\nSS")
for s in r["shift_share"]:
    print(json.dumps(s, ensure_ascii=False))
print("\nEXT first/last", json.dumps(r["external_lfs"]["summary"], ensure_ascii=False))
print("\nTRENDS")
for t in r["trends"]:
    print(t["label"], t["window"], t["slope_pct_per_year"], t["r2"])
print("\nRV")
for i in r["rate_vs_count"]["intervals"]:
    print(i)
print("\nCLOSURE", json.dumps(r["closure"], ensure_ascii=False))
print("\nASSERT COUNT", r["assertions_total"], r["assertions_failed"])
