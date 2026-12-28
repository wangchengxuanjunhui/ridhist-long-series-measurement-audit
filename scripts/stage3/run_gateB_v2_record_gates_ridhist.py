# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the Gate B v2 record document."""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round024_ridhist" / "stage3"
S3 = ROOT / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
WC = ROOT / "_ops" / "scripts" / "writing_check.py"
GT = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
WG = Path(r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py")
RECORD = S3 / "对抗自审_BMCPublicHealth_v2.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    p = subprocess.run(cmd, capture_output=True, env=env)
    return p.returncode, p.stdout.decode("utf-8", errors="replace"), p.stderr.decode("utf-8", errors="replace")


def main():
    f = RECORD
    out = SRC / "gateB_ridhist_v2_record_gates_log.json"
    summary = {"generated": "2026-12-28", "record": {"file": f.name, "bytes": f.stat().st_size, "sha256": sha(f)},
               "logs": {}}
    rc1, o1, e1 = run([sys.executable, str(WC), str(f)])
    lp = SRC / "writing_check_gateB_ridhist_v2_record_20261228.log"
    lp.write_text(o1 + (("\n[stderr]\n" + e1) if e1 else ""), encoding="utf-8", newline="\n")
    summary["logs"]["writing_check"] = {"file": lp.name, "rc": rc1, "bytes": lp.stat().st_size,
                                        "sha256": sha(lp), "text": o1.strip()[:400]}
    rc2, o2, e2 = run([sys.executable, str(GT), str(f)])
    lp = SRC / "gate_text_gateB_ridhist_v2_record_20261228.log"
    lp.write_text(o2 + (("\n[stderr]\n" + e2) if e2 else ""), encoding="utf-8", newline="\n")
    m = re.search(r"FAIL (\d+) / WARN (\d+)", o2)
    summary["logs"]["gate_text"] = {"file": lp.name, "rc": rc2, "bytes": lp.stat().st_size,
                                    "sha256": sha(lp), "text": o2.strip()[:600],
                                    "fail": int(m.group(1)) if m else None,
                                    "warn": int(m.group(2)) if m else None}
    rc3, o3, e3 = run([sys.executable, str(WG), str(f), "--json"])
    lp = SRC / "writing_gate_gateB_ridhist_v2_record_20261228.log"
    lp.write_text(o3 + (("\n[stderr]\n" + e3) if e3 else ""), encoding="utf-8", newline="\n")
    try:
        d = json.loads(o3.strip())
        r = d[0] if isinstance(d, list) else d
        wg_info = {"level": r.get("level"), "reason": r.get("reason"), "chars": r.get("chars"),
                   "ai_score": (r.get("ai") or {}).get("ai_score"),
                   "ai_risk": (r.get("ai") or {}).get("risk"),
                   "findings_total": len(r.get("findings", []))}
    except Exception as exc:  # noqa: BLE001
        wg_info = {"parse_error": str(exc), "raw": o3.strip()[:400]}
    summary["logs"]["writing_gate"] = {"file": lp.name, "rc": rc3, "bytes": lp.stat().st_size,
                                       "sha256": sha(lp), "info": wg_info}
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print("writing_check rc", rc1, o1.strip()[:300])
    print("gate_text rc", rc2, o2.strip()[:500])
    print("writing_gate rc", rc3, json.dumps(wg_info, ensure_ascii=False)[:500])


if __name__ == "__main__":
    main()
