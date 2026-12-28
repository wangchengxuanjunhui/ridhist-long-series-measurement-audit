# -*- coding: utf-8 -*-
"""Launch Gate B v2 re-review vendor calls in parallel for the HSE RIDHIST v0.2 measurement audit:
DeepSeek deepseek-v4-pro (adversarial re-review, v1 participant),
Zhipu glm-4-flash (verification re-review, new model not in v1),
ByteDance Seed-OSS-36B-Instruct via SiliconFlow (independent new vendor not in v1)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-RIDDOR长序列测量审计")
RUN = HERE / "run_gateB_vendor_ridhist.py"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_ridhist_v2_prompt_deepseek.txt",
     "gateB_ridhist_v2_deepseek_raw.json", 32000, 1800),
    ("zhipu", "zhipu", "glm-4-flash", "gateB_ridhist_v2_prompt_zhipu.txt",
     "gateB_ridhist_v2_zhipu_raw.json", 8000, 900),
    ("seed", "siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct", "gateB_ridhist_v2_prompt_seed.txt",
     "gateB_ridhist_v2_seed_raw.json", 10000, 1200),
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
