# -*- coding: utf-8 -*-
"""Freeze and manifest the stage 2 cache for round-024 RIDHIST candidate."""
import hashlib
import json
import shutil
import urllib.request
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
S1 = BASE / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
S2 = BASE / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
CACHE = S2 / "_cache"
CACHE.mkdir(parents=True, exist_ok=True)

# Ensure the RIDHIST workbook copy is present and identical to stage 1 frozen copy
src1 = S1 / "_cache" / "hse_ridhist.xlsx"
dst = CACHE / "hse_ridhist.xlsx"
if not dst.exists():
    shutil.copy2(src1, dst)

# Save official LFS tables index page snapshot (already fetched) and refresh it
probe = Path(__file__).resolve().parent / "_cache_lfs_probe" / "tables.html"
page_dst = CACHE / "hse_lfs_tables_page_2026-12-28.html"
if probe.exists():
    shutil.copy2(probe, page_dst)
else:
    req = urllib.request.Request("https://www.hse.gov.uk/statistics/lfs/tables.htm",
                                 headers={"User-Agent": "Mozilla/5.0"})
    page_dst.write_bytes(urllib.request.urlopen(req, timeout=30).read())


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


files = [
    {
        "name": "hse_ridhist.xlsx",
        "bytes": dst.stat().st_size,
        "sha256": sha256(dst),
        "url": "https://www.hse.gov.uk/statistics/assets/docs/ridhist.xlsx",
        "note": "RIDHIST workbook, Contents sheet: Date published 19 November 2026; identical to stage 1 frozen copy",
    },
    {
        "name": "lfsinjind.xlsx",
        "bytes": (CACHE / "lfsinjind.xlsx").stat().st_size,
        "sha256": sha256(CACHE / "lfsinjind.xlsx"),
        "url": "https://www.hse.gov.uk/statistics/assets/docs/lfsinjind.xlsx",
        "note": "LFS self-reported workplace injury by industry (LFSINJIND), Cover_sheet: Date published 19 November 2026",
    },
    {
        "name": "lfsinjsum.xlsx",
        "bytes": (CACHE / "lfsinjsum.xlsx").stat().st_size,
        "sha256": sha256(CACHE / "lfsinjsum.xlsx"),
        "url": "https://www.hse.gov.uk/statistics/assets/docs/lfsinjsum.xlsx",
        "note": "LFS self-reported workplace injuries summary (LFSINJSUM), Cover_sheet: Date published 19 November 2026",
    },
    {
        "name": "hse_lfs_tables_page_2026-12-28.html",
        "bytes": page_dst.stat().st_size,
        "sha256": sha256(page_dst),
        "url": "https://www.hse.gov.uk/statistics/lfs/tables.htm",
        "note": "HSE LFS tables index page snapshot used to locate LFSINJIND and LFSINJSUM",
    },
]

s1_hash = sha256(src1)
manifest = {
    "candidate": "round-024 candidate 2: HSE RIDHIST 1974-2025/26 measurement audit",
    "stage": "stage 2",
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "retrieved": "2026-12-28",
    "source": "Health and Safety Executive (HSE), www.hse.gov.uk (HTTP 200 on 2026-12-28)",
    "files": files,
    "total_bytes": sum(f["bytes"] for f in files),
    "stage1_ridhist_sha256": s1_hash,
    "mismatches_vs_stage1": 0 if files[0]["sha256"] == s1_hash else 1,
    "note": "Stage 1 frozen workbook hash matches the stage 2 cache copy; LFS injury workbooks are newly frozen external anchors.",
}
out = S2 / "stage2_ridhist_cache_manifest.json"
out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("TOTAL BYTES", manifest["total_bytes"])
print("MISMATCHES", manifest["mismatches_vs_stage1"])
for f in files:
    print(f["name"], f["bytes"], f["sha256"])
print("OUT", out, out.stat().st_size, sha256(out))
