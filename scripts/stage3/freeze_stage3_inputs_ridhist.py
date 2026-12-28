# -*- coding: utf-8 -*-
"""Stage 3 entry: freeze and verify the stage 1 + stage 2 RIDHIST inputs.

Reads the stage 1 and stage 2 deliverables, re-computes their SHA-256, checks the
18 stage 2 panels and the two result files against build_meta.json and
stage2_ridhist_cache_manifest.json, checks the frozen HSE workbook hash, and
writes stage3_input_manifest.json. Exit 0 only if every assertion passes.
"""
import csv
import hashlib
import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
S1 = os.path.join(ROOT, "论文流水线", "阶段1-B-RIDDOR长序列测量审计")
S2 = os.path.join(ROOT, "论文流水线", "阶段2-B-RIDDOR长序列测量审计")
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-RIDDOR长序列测量审计")

EXPECT = {
    "results_stage2.json": "d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea",
    "verify_stage2_result.json": "c3518f0cb7e49b671e49f4815f350ffb74b03f8780de4aae3259f4e5f6bfc512",
    "stage2_ridhist_cache_manifest.json": "7fdfb8d953825f1d7d83af4a083c2527f8d2c31decbfb3f7f42ac01720ee8471",
    "hse_ridhist.xlsx": "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0",
}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


checks = []


def ck(cond, label):
    checks.append({"pass": bool(cond), "label": label})
    if not cond:
        print("FAIL:", label)


build_meta = json.load(open(os.path.join(S2, "build_meta.json"), encoding="utf-8"))
panels_meta = build_meta["panels"]

# 1. 18 panels against build_meta
panel_entries = {}
for name, meta in sorted(panels_meta.items()):
    p = os.path.join(S2, name)
    ok_exists = os.path.isfile(p)
    ck(ok_exists, "panel exists: " + name)
    if not ok_exists:
        continue
    size = os.path.getsize(p)
    digest = sha256(p)
    with open(p, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    nrows = max(0, len(rows) - 1)
    ck(size == meta["bytes"], "panel bytes match build_meta: " + name)
    ck(digest == meta["sha256"], "panel sha256 match build_meta: " + name)
    ck(nrows == meta["rows"], "panel row count match build_meta: " + name)
    panel_entries[name] = {"bytes": size, "sha256": digest, "rows": nrows}
ck(len(panel_entries) == 18, "18 stage 2 panels present")

# 2. key stage 2 files against recorded hashes and build_meta
res_path = os.path.join(S2, "results_stage2.json")
ck(sha256(res_path) == EXPECT["results_stage2.json"], "results_stage2.json hash equals recorded")
ck(os.path.getsize(res_path) == build_meta["results_stage2_bytes"], "results_stage2.json bytes equal build_meta")
ck(sha256(res_path) == build_meta["results_stage2_sha256"], "results_stage2.json hash equals build_meta")
ver_path = os.path.join(S2, "verify_stage2_result.json")
ck(sha256(ver_path) == EXPECT["verify_stage2_result.json"], "verify_stage2_result.json hash equals recorded")
man_path = os.path.join(S2, "stage2_ridhist_cache_manifest.json")
ck(sha256(man_path) == EXPECT["stage2_ridhist_cache_manifest.json"], "stage2 cache manifest hash equals recorded")
ck(sha256(man_path) == build_meta["stage2_cache_manifest_sha256"], "stage2 cache manifest hash equals build_meta")

# 3. frozen HSE workbook in both cache dirs
for label, p in [
    ("stage1 cache hse_ridhist.xlsx", os.path.join(S1, "_cache", "hse_ridhist.xlsx")),
    ("stage2 cache hse_ridhist.xlsx", os.path.join(S2, "_cache", "hse_ridhist.xlsx")),
]:
    ck(os.path.isfile(p) and sha256(p) == EXPECT["hse_ridhist.xlsx"], label + " hash equals recorded")

# 4. verify stage 2 build assertions and independent recheck
results = json.load(open(res_path, encoding="utf-8"))
verify = json.load(open(ver_path, encoding="utf-8"))
ck(results.get("assertions_failed") == 0, "stage 2 build assertions failed == 0")
ck(results.get("assertions_total", 0) == 78, "stage 2 build assertions total == 78")
ck(verify.get("all_pass") is True, "stage 2 independent verification all_pass true")
ck(verify.get("failed", 0) == 0, "stage 2 independent verification failed == 0")
ck(verify.get("checks_total") == 157 and verify.get("passed") == 157, "stage 2 independent verification 157/157")

# 5. stage 1 files and stage 2 documents
stage1_files = [
    "2026-12-28-RIDDOR长序列-可行性与查新简报.md",
    "创新性评估.md",
    "目标刊推荐.md",
    "stage1_ridhist_check.json",
    "stage1_ridhist_validation.json",
    "stage1_ridhist_lit_search.json",
    "stage1_ridhist_selection_check.json",
    "stage1_source_manifest.json",
]
stage1_entries = {}
for name in stage1_files:
    p = os.path.join(S1, name)
    ck(os.path.isfile(p), "stage 1 input exists: " + name)
    if os.path.isfile(p):
        stage1_entries[name] = {"bytes": os.path.getsize(p), "sha256": sha256(p)}

stage2_docs = ["分析计划.md", "数据字典.md", "结果.md", "独立复核记录.md", "数字对账.md"]
stage2_entries = {}
for name in stage2_docs:
    p = os.path.join(S2, name)
    ck(os.path.isfile(p), "stage 2 doc exists: " + name)
    if os.path.isfile(p):
        stage2_entries[name] = {"bytes": os.path.getsize(p), "sha256": sha256(p)}

# 6. headline counts expected from stage 2
cov = results["coverage"]
ck(cov["table1_years"] == 52, "Table 1 52 years")
ck(cov["table3_years"] == 52, "Table 3 52 years")
ck(cov["table2_years"] == 45, "Table 2 45 years")
ck(results["closure"].get("all_pass") is True or results["closure"].get("failed") == 0, "closure zero failures")

failed = [c for c in checks if not c["pass"]]
manifest = {
    "candidate": "round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit",
    "stage": "stage 3 input freeze",
    "frozen_at": "2026-12-28",
    "stage1_dir": "论文流水线/阶段1-B-RIDDOR长序列测量审计",
    "stage2_dir": "论文流水线/阶段2-B-RIDDOR长序列测量审计",
    "stage3_dir": "论文流水线/阶段3-B-RIDDOR长序列测量审计",
    "stage1_files": stage1_entries,
    "stage2_docs": stage2_entries,
    "stage2_panels": panel_entries,
    "stage2_results": {
        "results_stage2.json": {"bytes": os.path.getsize(res_path), "sha256": sha256(res_path)},
        "verify_stage2_result.json": {"bytes": os.path.getsize(ver_path), "sha256": sha256(ver_path)},
        "build_meta.json": {"bytes": os.path.getsize(os.path.join(S2, "build_meta.json")),
                            "sha256": sha256(os.path.join(S2, "build_meta.json"))},
        "stage2_ridhist_cache_manifest.json": {"bytes": os.path.getsize(man_path), "sha256": sha256(man_path)},
    },
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "all_pass": len(failed) == 0,
    "checks": checks,
}
out_path = os.path.join(S3, "stage3_input_manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)
sha_out = sha256(out_path)
print("checks_total", len(checks), "checks_failed", len(failed), "all_pass", len(failed) == 0)
print("manifest bytes", os.path.getsize(out_path), "sha256", sha_out)
sys.exit(0 if len(failed) == 0 else 1)
