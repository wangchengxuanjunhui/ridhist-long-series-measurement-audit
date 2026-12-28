# -*- coding: utf-8 -*-
import re, sys, urllib.request

urls = [
    "https://www.hse.gov.uk/statistics/lfs/index.htm",
    "https://www.hse.gov.uk/statistics/lfs/lfsinjind.htm",
]
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        s = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
        print("URL", u, len(s))
        for m in re.findall(r'href="([^"]+)"[^>]*>([^<]{0,120})', s):
            t = (m[0] + " " + m[1]).lower()
            if "injur" in t or "xlsx" in m[0].lower() or "lfs" in m[0].lower():
                print("  ", m[0][:140], "|", m[1].strip()[:80])
    except Exception as e:
        print("ERR", u, repr(e))
