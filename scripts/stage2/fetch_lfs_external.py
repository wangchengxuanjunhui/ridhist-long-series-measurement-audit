# -*- coding: utf-8 -*-
"""Download HSE LFS injury-by-industry and summary workbooks as external anchor."""
import hashlib, json, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROJ = BASE.parents[2] / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
CACHE = PROJ / "_cache"
CACHE.mkdir(parents=True, exist_ok=True)

files = {
    "hse_ridhist.xlsx": "https://www.hse.gov.uk/statistics/assets/docs/ridhist.xlsx",
    "lfsinjind.xlsx": "https://www.hse.gov.uk/statistics/assets/docs/lfsinjind.xlsx",
    "lfsinjsum.xlsx": "https://www.hse.gov.uk/statistics/assets/docs/lfsinjsum.xlsx",
}
manifest = {}
for name, url in files.items():
    dst = CACHE / name
    if not dst.exists():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=40).read()
            dst.write_bytes(data)
            print("downloaded", name, len(data))
        except Exception as e:
            print("download failed", name, repr(e))
            continue
    data = dst.read_bytes()
    manifest[name] = {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "url": url,
    }
print(json.dumps(manifest, ensure_ascii=False, indent=2))
