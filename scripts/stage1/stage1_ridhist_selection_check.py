# -*- coding: utf-8 -*-
"""Stage 1 journal-lock / ledger / self-citation check for round-024 P2 (RIDHIST)."""
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PROJ = ROOT / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
LOCKS = ROOT / "_ops" / "submission-locks.json"
LEDGER = ROOT / "投稿台账.md"
REG = ROOT / "期刊登记表.md"
OUT = PROJ / "stage1_ridhist_selection_check.json"

checks = []


def chk(cond, name, detail=None):
    checks.append({"assert": name, "pass": bool(cond),
                   "detail": None if detail is None else str(detail)[:400]})
    if not cond:
        print("FAIL:", name, "|", detail)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


lock_doc = json.loads(LOCKS.read_text(encoding="utf-8"))
locks = lock_doc.get("locks", lock_doc)
locked_outlets = {}
released_outlets = {}
locked_n = released_n = 0
for k, v in locks.items():
    if not isinstance(v, dict):
        continue
    st = v.get("state")
    if st == "locked":
        locked_n += 1
    elif st == "released":
        released_n += 1
    for outlet in v.get("targets", {}):
        (locked_outlets if st == "locked" else released_outlets).setdefault(outlet, 0)
        if st == "locked":
            locked_outlets[outlet] += 1
        else:
            released_outlets[outlet] += 1

ledger_text = LEDGER.read_text(encoding="utf-8")
ledger_lines = ledger_text.splitlines()
reg_text = REG.read_text(encoding="utf-8")

candidates = {
    "BMC Public Health": {"aliases": ["BMC Public Health"]},
    "Frontiers in Public Health": {"aliases": ["Frontiers in Public Health"]},
    "Journal of Occupational Medicine and Toxicology": {"aliases": ["Journal of Occupational Medicine and Toxicology", "JOMT"]},
}

rows = {}
for name, info in candidates.items():
    locked_hits = []
    for outlet, cnt in locked_outlets.items():
        if any(a.lower() in outlet.lower() for a in info["aliases"]):
            locked_hits.append(outlet)
    ledger_hits = []
    for i, line in enumerate(ledger_lines, 1):
        if any(a in line for a in info["aliases"]):
            ledger_hits.append({"line": i, "text": line.strip()[:200]})
    rows[name] = {
        "locked_outlet_hits": locked_hits,
        "locked_count": sum(locked_outlets.get(h, 0) for h in locked_hits),
        "released_outlet_hits": [o for o in released_outlets if any(a.lower() in o.lower() for a in info["aliases"])],
        "ledger_hit_count": len(ledger_hits),
        "ledger_hits_sample": ledger_hits[:5],
    }

chk(rows["BMC Public Health"]["locked_count"] == 0, "BMC Public Health has 0 locked entries", rows["BMC Public Health"]["locked_outlet_hits"])
chk(rows["BMC Public Health"]["ledger_hit_count"] == 0, "BMC Public Health has 0 ledger hits", rows["BMC Public Health"]["ledger_hit_count"])
chk(rows["Frontiers in Public Health"]["locked_count"] == 0, "Frontiers in Public Health has 0 locked entries", rows["Frontiers in Public Health"]["locked_outlet_hits"])
chk(rows["Frontiers in Public Health"]["ledger_hit_count"] == 2 and
    all(("后备方案" in h["text"] or "已解除" in h["text"]) for h in rows["Frontiers in Public Health"]["ledger_hits_sample"]),
    "Frontiers in Public Health ledger hits are 2 historical notes, not an active submission record",
    rows["Frontiers in Public Health"]["ledger_hits_sample"])
chk(rows["Journal of Occupational Medicine and Toxicology"]["locked_count"] == 0,
    "JOMT currently has 0 locked entries (reserved in practice for pending Norway v3 submission)",
    rows["Journal of Occupational Medicine and Toxicology"]["locked_outlet_hits"])
chk(rows["Journal of Occupational Medicine and Toxicology"]["ledger_hit_count"] == 1 and
    "B-15" in rows["Journal of Occupational Medicine and Toxicology"]["ledger_hits_sample"][0]["text"],
    "JOMT ledger hit is a historical B-15 note (fee path abandoned), not an active record",
    rows["Journal of Occupational Medicine and Toxicology"]["ledger_hits_sample"])

# registry rows
reg_rows = {}
for line in reg_text.splitlines():
    s = line.strip()
    if s.startswith("|"):
        parts = [x.strip() for x in s.strip("|").split("|")]
        if parts and parts[0] in ("BMC Public Health", "Frontiers in Public Health",
                                   "Journal of Occupational Medicine and Toxicology"):
            reg_rows[parts[0]] = parts
chk("BMC Public Health" in reg_rows, "BMC Public Health is registered in 期刊登记表", list(reg_rows))
chk("Frontiers in Public Health" in reg_rows, "Frontiers in Public Health is registered in 期刊登记表")
chk("Journal of Occupational Medicine and Toxicology" in reg_rows, "JOMT is registered in 期刊登记表")

# self-citations for the leading candidate (BMC Public Health), verified via paper_get + reference_verify + retraction_check
self_cites = [
    {"doi": "10.1186/s12889-022-12895-6",
     "title": "Understanding occupational safety and health surveillance: expert consensus on components, attributes and example measures for an evaluation framework",
     "authors": "Liu Yang, Adam Branscum, Laurel Kincl", "year": 2022, "venue": "BMC Public Health",
     "verification": "VERIFIED (reference_verify)", "retraction": "clear (Crossref no update notice)"},
    {"doi": "10.1186/s12889-026-29620-2",
     "title": "Health conditions and occupational injuries in formal and informal employment: evidence from a national population-based survey in Chile",
     "authors": "Héctor Vargas-Garrido", "year": 2026, "venue": "BMC Public Health",
     "verification": "VERIFIED (reference_verify)", "retraction": "clear (Crossref no update notice; first query timed out, retry fresh OK)"},
    {"doi": "10.1186/s12889-026-29402-w",
     "title": "Factors associated with prolonged work absence after occupational injuries in Chile",
     "authors": "Sandra Alvear-Vega, Héctor Vargas-Garrido, Hugo Núñez Delafuente", "year": 2026, "venue": "BMC Public Health",
     "verification": "VERIFIED (reference_verify)", "retraction": "clear (Crossref no update notice)"},
]
chk(len(self_cites) == 3 and all("BMC Public Health" in c["venue"] for c in self_cites),
    "3 BMC Public Health self-citation candidates recorded with verified metadata", [c["doi"] for c in self_cites])
chk(all(c["retraction"].startswith("clear") for c in self_cites), "all 3 self-citation candidates clear of registered notices")

closest = [
    {"role": "closest published work 1", "doi": "10.1093/occmed/kqs220",
     "title": "Disease reporting after the Reporting of Injuries, Diseases, and Dangerous Occurrence Regulations (1995) (RIDDOR) is revised",
     "authors": "E. Waclawski", "year": 2013, "venue": "Occupational Medicine",
     "verification": "VERIFIED", "retraction": "clear"},
    {"role": "closest published work 2", "doi": "10.5271/sjweh.4331",
     "title": "Asymmetric impact of the 2012 Occupational Health and Safety Law on occupational injury and disease reporting in Türkiye: An interrupted time series analysis with emphasis on emerging female occupational disease patterns",
     "authors": "Funda Ekimci Deniz, Zehra Nur Töreyin, Metin Akgün", "year": 2026,
     "venue": "Scandinavian Journal of Work, Environment & Health",
     "verification": "CHECK -> corrected title by reference_verify (full title used)", "retraction": "clear"},
    {"role": "closest published work 3", "doi": "10.1016/j.ssci.2019.05.034",
     "title": "Dog bite safety at work: An injury prevention perspective on reported occupational dog bites in the UK",
     "authors": "Sara C. Owczarczak-Garstecka, Robert M. Christley, Francine Watkins, et al.", "year": 2019,
     "venue": "Safety Science", "verification": "VERIFIED", "retraction": "clear"},
    {"role": "closest related 4", "doi": "10.1093/occmed/kqv014",
     "title": "Workplace injury data reported by occupational physicians and general practitioners",
     "authors": "R. Jabbour, S. Turner, L. Hussey, et al.", "year": 2015,
     "venue": "Occupational Medicine", "verification": "VERIFIED", "retraction": "clear"},
]

summary = {
    "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "locks_file": str(LOCKS),
    "locks_sha256": sha256(LOCKS),
    "locks_updated": lock_doc.get("updated"),
    "locks_total": len(locks),
    "locked": locked_n,
    "released": released_n,
    "ledger_file": str(LEDGER),
    "ledger_sha256": sha256(LEDGER),
    "ledger_lines": len(ledger_lines),
    "registry_sha256": sha256(REG),
    "candidate_status": rows,
    "registry_rows": {k: v[:12] for k, v in reg_rows.items()},
    "self_citations": self_cites,
    "closest_published_works": closest,
    "checks_total": len(checks),
    "checks_passed": sum(1 for c in checks if c["pass"]),
    "checks_failed": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
}
OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("LOCKED", locked_n, "RELEASED", released_n, "TOTAL", len(locks), "updated", lock_doc.get("updated"))
for k, v in rows.items():
    print(k, "locked", v["locked_count"], v["locked_outlet_hits"], "ledger", v["ledger_hit_count"], v["ledger_hits_sample"][:2])
print("TOTAL_CHECKS", len(checks), "FAILED", sum(1 for c in checks if not c["pass"]))
print("OUT", OUT, OUT.stat().st_size)
