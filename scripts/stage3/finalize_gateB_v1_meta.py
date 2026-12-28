# -*- coding: utf-8 -*-
import hashlib
import json
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
SRC = BASE / "_src" / "round024_ridhist" / "stage3"
REC = S3 / "对抗自审_BMCPublicHealth_v1.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


logs = {}
for tag, fn in [
    ("writing_check", "writing_check_gateB_ridhist_v1_record_20261228.log"),
    ("gate_text", "gate_text_gateB_ridhist_v1_record_20261228.log"),
    ("writing_gate", "writing_gate_gateB_ridhist_v1_record_20261228.log"),
]:
    p = SRC / fn
    logs[tag] = {
        "file": fn,
        "bytes": p.stat().st_size,
        "sha256": sha(p),
        "text": p.read_text(encoding="utf-8", errors="replace")[:2000],
    }
out = {
    "generated": "2026-12-28",
    "record": {"file": REC.name, "bytes": REC.stat().st_size, "sha256": sha(REC)},
    "logs": logs,
}
(SRC / "gateB_ridhist_v1_record_gates_log.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n"
)

p = BASE / "论文流水线" / "PROGRESS.md"
t = p.read_text(encoding="utf-8")
t = t.replace(
    "五家均判 Major revision 或 Borderline。形成 P1 十四项",
    "五家 Q4 均判 Borderline，建议为四家 Major revision 与 Kimi 一家 Minor revision。形成 P1 十四项",
)
t = t.replace(
    "新建 `对抗自审_BMCPublicHealth_v1.md`（30,783 字节，SHA-256 e02e63d928a24017…",
    "新建 `对抗自审_BMCPublicHealth_v1.md`（30,838 字节，SHA-256 938424610a95d23e…",
)
p.write_text(t, encoding="utf-8", newline="\n")
print("record", REC.stat().st_size, sha(REC))
print("summary", (SRC / "gateB_ridhist_v1_record_gates_log.json").stat().st_size)
print("progress updated", "938424610a95d23e" in t)
