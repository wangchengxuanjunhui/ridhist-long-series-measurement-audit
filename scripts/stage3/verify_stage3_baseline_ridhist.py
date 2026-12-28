# -*- coding: utf-8 -*-
"""Verify stage 3 baseline artifacts: input manifest, innovation score, key numbers,
and the stage 3 plan structure. Exit 0 only if all checks pass."""
import hashlib
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
S2 = os.path.join(ROOT, "论文流水线", "阶段2-B-RIDDOR长序列测量审计")
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-RIDDOR长序列测量审计")

checks = []


def ck(cond, label):
    checks.append({"pass": bool(cond), "label": label})
    if not cond:
        print("FAIL:", label)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


manifest_path = os.path.join(S3, "stage3_input_manifest.json")
ck(os.path.isfile(manifest_path), "stage3_input_manifest.json exists")
man = json.load(open(manifest_path, encoding="utf-8"))
ck(man["checks_failed"] == 0 and man["all_pass"] is True, "input manifest all pass")
ck(man["checks_total"] == 103, "input manifest 103 checks")
ck(len(man["stage2_panels"]) == 18, "input manifest lists 18 panels")
ck(len(man["stage1_files"]) == 8, "input manifest lists 8 stage 1 files")
ck(len(man["stage2_docs"]) == 5, "input manifest lists 5 stage 2 docs")
ck(man["stage2_results"]["results_stage2.json"]["sha256"] ==
   "d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea", "results hash recorded")

innov_path = os.path.join(S3, "创新性评估.md")
plan_path = os.path.join(S3, "阶段3_推进计划_20261228.md")
ck(os.path.isfile(innov_path), "创新性评估.md exists")
ck(os.path.isfile(plan_path), "阶段3 plan exists")
innov = open(innov_path, encoding="utf-8").read()
plan = open(plan_path, encoding="utf-8").read()

# innovation gate text
for label, pats in [("研究空白", ["研究空白"]), ("贡献一句话", ["贡献一句话"]),
                    ("最接近3篇", ["最接近的 3 篇"]), ("最笨合理基准", ["最笨合理基准"])]:
    ck(any(p in innov for p in pats), "innovation element present: " + label)
ms = re.findall(r"(?:实质自评|创新性自评|自评)[^\n]{0,60}?(\d{1,2})\s*/\s*40", innov)
ck(bool(ms), "innovation score pattern present")
ck(bool(ms) and int(ms[-1]) >= 36, "innovation self-score >= 36/40")
ck("Aims & Scope" in plan, "plan carries Aims & Scope scope mapping")

# numeric leaves of results_stage2.json
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
nums = set()


def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        nums.add(o)


walk(res)


def has_num(v, tol=0.006):
    for x in nums:
        if abs(x - v) <= tol * max(1.0, abs(v)) or abs(abs(x) - abs(v)) <= tol * max(1.0, abs(v)):
            return True
    return False


key_values = [0.6596, 0.7941, -27.28, -16.50, -28.87, -2.18, -14.81, 80931.3, 92933.3,
              0.6915, -5.51, 47.4, 38.6, 58.1, 46.2, 38.3, 52.4, 40.2, 31.9, 71.3,
              47.1, 64.1, 94.27, 93.88, 58.68, 44.50, 4.03, 1497, 59.98, 95.48,
              27, 29, -4.21, -4.20, 1263.99, 68.78, 5.50, 159011, 166531, 651, 495,
              126, 86, 80.65, 86.79, 74.55, 6.14, 17480.0, 10484.0, 16568, 27964]
missing = [v for v in key_values if not has_num(v)]
ck(not missing, "all key innovation numbers present in results_stage2.json" + ("" if not missing else ": " + str(missing)))

# key numbers actually appear in the innovation doc (formatted with comma or 2dp)
def appears(v):
    forms = {str(v), f"{abs(v)}", f"{abs(v):.2f}", f"{abs(v):,.2f}", f"{abs(v):,.1f}", f"{abs(v):.0f}", f"{abs(v):,.0f}"}
    return any(f in innov for f in forms)


must_appear = [-27.28, 16.50, 28.87, 2.18, 14.81, 80931.3, 92933.3, 47.4, 46.2, 40.2,
               31.9, 71.3, 94.27, 93.88, 58.68, 44.50, 1497, 59.98, 95.48]
missing_doc = [v for v in must_appear if not appears(v)]
ck(not missing_doc, "key stage 2 numbers appear in innovation doc" + ("" if not missing_doc else ": " + str(missing_doc)))

failed = [c for c in checks if not c["pass"]]
out = {
    "candidate": "round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit",
    "stage": "stage 3 baseline",
    "generated_at": "2026-12-28",
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "all_pass": len(failed) == 0,
    "innovation_doc_sha256": sha256(innov_path),
    "plan_doc_sha256": sha256(plan_path),
    "manifest_sha256": sha256(manifest_path),
    "checks": checks,
}
with open(os.path.join(S3, "stage3_baseline_verification.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("checks_total", len(checks), "checks_failed", len(failed), "all_pass", len(failed) == 0)
print("innovation_sha", out["innovation_doc_sha256"])
print("plan_sha", out["plan_doc_sha256"])
sys.exit(0 if len(failed) == 0 else 1)
