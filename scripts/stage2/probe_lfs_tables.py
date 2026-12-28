# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

out = Path(__file__).resolve().parent / "_cache_lfs_probe"
out.mkdir(exist_ok=True)
for name, u in [("tables", "https://www.hse.gov.uk/statistics/lfs/tables.htm")]:
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    s = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    (out / (name + ".html")).write_text(s, encoding="utf-8")
    print("URL", u, len(s))
    for h, t in re.findall(r'href="([^"]+)"[^>]*>([^<]{0,200})', s):
        txt = " ".join(t.split())
        if "xlsx" in h.lower() or "injur" in (h + txt).lower() or "lfs" in h.lower():
            print(h[:160], "|", txt[:110])
