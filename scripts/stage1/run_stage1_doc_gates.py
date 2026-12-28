# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the three stage 1 docs and record the log."""
import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PROJ = ROOT / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
OUTDIR = ROOT / "_src" / "round024_ridhist" / "stage1"
WC = ROOT / "_ops" / "scripts" / "writing_check.py"
GT = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
WG = Path(r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py")

DOCS = [
    "2026-12-28-RIDDOR长序列-可行性与查新简报.md",
    "创新性评估.md",
    "目标刊推荐.md",
]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


results = []
for name in DOCS:
    p = PROJ / name
    rec = {"file": name, "bytes": p.stat().st_size, "sha256": sha256(p)}
    for label, cmd in [
        ("writing_check", ["python", str(WC), str(p)]),
        ("gate_text", ["python", str(GT), str(p)]),
        ("writing_gate", ["python", str(WG), str(p)]),
    ]:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
        (OUTDIR / f"stage1_doc_{label}_{name}.log").write_text(
            (r.stdout or "") + "\n" + (r.stderr or ""), encoding="utf-8")
        rec[label] = {"exit": r.returncode}
        out = r.stdout or ""
        if label == "writing_check":
            rec[label]["pass"] = ("结论: 通过" in out) or ("\u7ed3\u8bba: \u901a\u8fc7" in out)
            m = re.search(r"\u5b57\u6570:\s*(\d+)", out)
            rec[label]["chars"] = int(m.group(1)) if m else None
        elif label == "gate_text":
            m = re.search(r"FAIL\s+(\d+)\s*/\s*WARN\s+(\d+)", out)
            rec[label]["fail"] = int(m.group(1)) if m else None
            rec[label]["warn"] = int(m.group(2)) if m else None
            rec[label]["pass"] = (m is not None and int(m.group(1)) == 0)
        else:
            m = re.search(r"AI \u7387:\s*([\d.]+)\uff08(\w+)\uff09", out)
            rec[label]["ai_rate"] = float(m.group(1)) if m else None
            rec[label]["ai_level"] = m.group(2) if m else None
            m2 = re.search(r"\u5224\u5b9a:\s*\*\*(\w+)\*\*", out)
            rec[label]["verdict"] = m2.group(1) if m2 else None
            rec[label]["pass"] = (m2 is not None and m2.group(1) == "PASS")
    results.append(rec)

summary = {
    "run_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "all_pass": all(r[k]["pass"] for r in results for k in ("writing_check", "gate_text", "writing_gate")),
    "results": results,
}
OUTDIR.joinpath("stage1_doc_gates_log.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
