# -*- coding: utf-8 -*-
"""Launch Gate B v1 vendor calls in parallel for the HSE RIDHIST v0.1 measurement audit.
Five vendors: DeepSeek (adversarial), Moonshot Kimi (independent adversarial), Zhipu GLM-5.3 (verification),
inclusionAI Ling (independent adversarial), Alibaba Qwen3.6 (independent adversarial)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-RIDDOR长序列测量审计")
RUN = HERE / "run_gateB_vendor_ridhist.py"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_ridhist_v1_prompt_deepseek.txt",
     "gateB_ridhist_v1_deepseek_raw.json", 32000, 1800),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_ridhist_v1_prompt_kimi.txt",
     "gateB_ridhist_v1_kimi_raw.json", 16000, 1800),
    ("glm", "siliconflow", "zai-org/GLM-5.3", "gateB_ridhist_v1_prompt_glm.txt",
     "gateB_ridhist_v1_glm_raw.json", 32000, 1800),
    ("ling", "siliconflow", "inclusionAI/Ling-flash-2.0", "gateB_ridhist_v1_prompt_ling.txt",
     "gateB_ridhist_v1_ling_raw.json", 12000, 1200),
    ("qwen", "siliconflow", "Qwen/Qwen3.6-35B-A3B", "gateB_ridhist_v1_prompt_qwen.txt",
     "gateB_ridhist_v1_qwen_raw.json", 12000, 1200),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / (f"gateB_ridhist_v1_{key}_run.log"), "w", encoding="utf-8")
    err = open(STAGE3 / (f"gateB_ridhist_v1_{key}_run.log.err"), "w", encoding="utf-8")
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
