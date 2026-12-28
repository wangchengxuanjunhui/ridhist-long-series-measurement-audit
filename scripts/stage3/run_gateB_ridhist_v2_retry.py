# -*- coding: utf-8 -*-
"""Retry Gate B v2 vendor calls after first attempt issues:
DeepSeek hit max_tokens (finish=length, reasoning consumed 31,660 of 32,000 tokens) -> retry with 64,000 max_tokens.
Zhipu glm-4-flash returned an incomplete short reply (no severity list / P0_REMAINS) -> retry with explicit format prompt."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-RIDDOR长序列测量审计")
RUN = HERE / "run_gateB_vendor_ridhist.py"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_ridhist_v2_prompt_deepseek.txt",
     "gateB_ridhist_v2_deepseek_raw.json", 64000, 1800),
    ("zhipu_r2", "zhipu", "glm-4-flash", "gateB_ridhist_v2_prompt_zhipu_r2.txt",
     "gateB_ridhist_v2_zhipu_raw.json", 8000, 900),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / (f"gateB_ridhist_v2_{key}_run.log"), "w", encoding="utf-8")
    err = open(STAGE3 / (f"gateB_ridhist_v2_{key}_run.log.err"), "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(RUN), prov, model, str(HERE / pf), str(STAGE3 / out), str(mt), str(to),
                          "0.2"], stdout=log, stderr=err, cwd=str(STAGE3))
    procs.append((key, p, log, err))
    print("started", key, prov, model, flush=True)
for key, p, log, err in procs:
    rc = p.wait()
    log.close()
    err.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)
