# -*- coding: utf-8 -*-
"""Collect Gate B v1 vendor replies for the HSE RIDHIST measurement audit into text files and a meta JSON."""
import hashlib
import json
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-RIDDOR长序列测量审计")
KEYS = ["deepseek", "kimi", "glm", "ling", "qwen"]
LABELS = {
    "deepseek": "deepseek-v4-pro (DeepSeek, adversarial)",
    "kimi": "Kimi-K2.6 via SiliconFlow (Moonshot, independent adversarial)",
    "glm": "GLM-5.3 via SiliconFlow (Zhipu, verification and adversarial)",
    "ling": "Ling-flash-2.0 via SiliconFlow (inclusionAI, independent adversarial)",
    "qwen": "Qwen3.6-35B-A3B via SiliconFlow (Alibaba, independent adversarial)",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    meta = {}
    for key in KEYS:
        raw = STAGE3 / f"gateB_ridhist_v1_{key}_raw.json"
        if not raw.exists():
            meta[key] = {"ok": False, "error": "raw file missing"}
            print(key, "MISSING raw")
            continue
        d = json.loads(raw.read_text(encoding="utf-8"))
        ok = bool(d.get("ok"))
        text = d.get("text") or ""
        text_file = STAGE3 / f"gateB_ridhist_v1_{key}_text.txt"
        if ok and text:
            text_file.write_text(text, encoding="utf-8", newline="\n")
        item = {
            "label": LABELS[key],
            "provider": d.get("provider"),
            "model": d.get("model"),
            "ok": ok,
            "finish_reason": d.get("finish_reason"),
            "elapsed_sec": d.get("elapsed_sec"),
            "requested_at": d.get("requested_at"),
            "usage": d.get("usage"),
            "error": d.get("error"),
            "text_file": text_file.name if (ok and text) else None,
            "text_chars": len(text),
            "text_bytes": len(text.encode("utf-8")),
            "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest() if text else None,
            "text_lines": len(text.splitlines()) if text else 0,
            "prompt_file": d.get("prompt_file"),
            "prompt_chars": d.get("prompt_chars"),
            "prompt_sha256": d.get("prompt_sha256"),
            "raw_file": raw.name,
            "raw_bytes": raw.stat().st_size,
            "raw_sha256": sha(raw),
        }
        meta[key] = item
        print(key, "ok" if ok else "FAIL", d.get("model"), "chars", len(text), "elapsed", d.get("elapsed_sec"),
              "finish", d.get("finish_reason"), "err", (d.get("error") or "")[:120])
    (STAGE3 / "gateB_ridhist_v1_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2),
                                                       encoding="utf-8", newline="\n")
    print("saved meta")


if __name__ == "__main__":
    main()
