# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the 5 Stage 2 RIDHIST docs."""
import hashlib
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
S2 = os.path.join(ROOT, "论文流水线", "阶段2-B-RIDDOR长序列测量审计")
WRITING_CHECK = os.path.join(ROOT, "_ops", "scripts", "writing_check.py")
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
OUTDIR = HERE

docs = ["分析计划.md", "数据字典.md", "结果.md", "独立复核记录.md", "数字对账.md"]
log = {"task": "round-024 candidate 2 (HSE RIDHIST 1974-2025/26) stage 2", "generated": "2026-12-28", "docs": {}}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


for d in docs:
    p = os.path.join(S2, d)
    entry = {"bytes": os.path.getsize(p), "sha256": sha256(p)}
    for name, cmd in [
        ("writing_check", [sys.executable, WRITING_CHECK, p]),
        ("gate_text", [sys.executable, GATE_TEXT, p]),
        ("writing_gate", [sys.executable, WRITING_GATE, p]),
    ]:
        env = dict(os.environ)
        env["PYTHONIOENCODING"] = "utf-8"
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        out = r.stdout + r.stderr
        entry[name] = {"returncode": r.returncode, "tail": out[-3000:]}
        with open(os.path.join(OUTDIR, f"{name}_{d[:-3]}_20261228.txt"), "w", encoding="utf-8") as f:
            f.write(out)
        if name == "writing_check":
            entry[name]["passed"] = r.returncode == 0 and "通过" in out
        elif name == "gate_text":
            m = re.search(r"FAIL (\d+) / WARN (\d+)", out)
            entry[name]["fail"] = int(m.group(1)) if m else None
            entry[name]["warn"] = int(m.group(2)) if m else None
            entry[name]["passed"] = bool(m and int(m.group(1)) == 0)
        elif name == "writing_gate":
            m = re.search(r"AI 率: ([\d.]+)", out)
            entry[name]["ai_rate"] = float(m.group(1)) if m else None
            entry[name]["verdict"] = ("PASS" if "判定: **PASS**" in out
                                      else ("PASS_WITH_WARN" if "判定: **PASS_WITH_WARN**" in out else "FAIL"))
            entry[name]["passed"] = entry[name]["verdict"] in ("PASS", "PASS_WITH_WARN")
    log["docs"][d] = entry
    print(d, {k: (v.get("passed"), v.get("fail"), v.get("warn"), v.get("ai_rate"), v.get("verdict"), v.get("returncode"))
              for k, v in entry.items() if isinstance(v, dict)})

log["all_passed"] = all(v.get("passed") for doc in log["docs"].values() for v in doc.values() if isinstance(v, dict))
with open(os.path.join(S2, "stage2_gates_log.json"), "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUTDIR, "stage2_gates_log.json"), "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
print("all passed:", log["all_passed"])
if not log["all_passed"]:
    raise SystemExit(1)
