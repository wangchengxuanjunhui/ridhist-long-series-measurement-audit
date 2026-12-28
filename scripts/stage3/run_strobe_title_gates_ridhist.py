# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the round-024 stage-3
STROBE checklist v1, independent Title Page and the round record."""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round024_ridhist" / "stage3"
WC = ROOT / "_ops" / "scripts" / "writing_check.py"
GT = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
WG = Path(r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    p = subprocess.run(cmd, capture_output=True, env=env)
    return p.returncode, p.stdout.decode("utf-8", errors="replace"), p.stderr.decode("utf-8", errors="replace")


def main():
    jobs = sys.argv[1:]
    if not jobs:
        raise SystemExit("usage: run_strobe_title_gates_ridhist.py tag=file [tag=file ...]")
    out = SRC / "strobe_title_gates_log.json"
    summary = {"generated": "2026-12-28", "items": []}
    if out.exists():
        try:
            old = json.loads(out.read_text(encoding="utf-8"))
            summary["items"] = old.get("items", [])
        except Exception:  # noqa: BLE001
            pass
    for job in jobs:
        tag, rel = job.split("=", 1)
        f = ROOT / rel
        logs = {}
        rc1, o1, e1 = run([sys.executable, str(WC), str(f)])
        lp = SRC / f"writing_check_{tag}_20261228.log"
        lp.write_text(o1 + (("\n[stderr]\n" + e1) if e1 else ""), encoding="utf-8")
        logs["writing_check"] = {"rc": rc1, "log": lp.name, "bytes": lp.stat().st_size,
                                 "sha256": sha(lp), "text": o1.strip()[:500]}
        rc2, o2, e2 = run([sys.executable, str(GT), str(f)])
        lp = SRC / f"gate_text_{tag}_20261228.log"
        lp.write_text(o2 + (("\n[stderr]\n" + e2) if e2 else ""), encoding="utf-8")
        m = re.search(r"FAIL (\d+) / WARN (\d+)", o2)
        logs["gate_text"] = {"rc": rc2, "log": lp.name, "bytes": lp.stat().st_size,
                             "sha256": sha(lp), "text": o2.strip()[:500],
                             "fail": int(m.group(1)) if m else None,
                             "warn": int(m.group(2)) if m else None}
        rc3, o3, e3 = run([sys.executable, str(WG), str(f), "--json"])
        lp = SRC / f"writing_gate_{tag}_20261228.log"
        lp.write_text(o3 + (("\n[stderr]\n" + e3) if e3 else ""), encoding="utf-8")
        wg_info = None
        try:
            d = json.loads(o3.strip())
            r = d[0] if isinstance(d, list) else d
            findings = r.get("findings", [])
            by_rule = {}
            for it in findings:
                by_rule[it.get("rule")] = by_rule.get(it.get("rule"), 0) + 1
            wg_info = {
                "level": r.get("level"),
                "reason": r.get("reason"),
                "chars": r.get("chars"),
                "ai_score": (r.get("ai") or {}).get("ai_score"),
                "ai_risk": (r.get("ai") or {}).get("risk"),
                "findings_by_rule": by_rule,
                "findings_total": len(findings),
            }
        except Exception as exc:  # noqa: BLE001
            wg_info = {"parse_error": str(exc), "raw": o3.strip()[:400]}
        logs["writing_gate"] = {"rc": rc3, "log": lp.name, "bytes": lp.stat().st_size,
                                "sha256": sha(lp), "info": wg_info}
        item = {"tag": tag, "file": rel, "bytes": f.stat().st_size, "sha256": sha(f), "logs": logs}
        summary["items"] = [it for it in summary["items"] if it.get("tag") != tag]
        summary["items"].append(item)
        print("===", tag, "===")
        print("writing_check rc", rc1, o1.strip()[:500])
        print("gate_text rc", rc2, o2.strip()[:500])
        print("writing_gate rc", rc3, json.dumps(wg_info, ensure_ascii=False)[:500])
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
