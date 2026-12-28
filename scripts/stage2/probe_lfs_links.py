# -*- coding: utf-8 -*-
import re, urllib.request

u = "https://www.hse.gov.uk/statistics/lfs/index.htm"
req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
s = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
for h, t in re.findall(r'href="([^"]+)"[^>]*>([^<]{0,160})', s):
    print(h[:160], "|", " ".join(t.split())[:100])
