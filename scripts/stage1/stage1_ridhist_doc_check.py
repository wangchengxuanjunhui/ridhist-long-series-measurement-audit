# -*- coding: utf-8 -*-
"""Document consistency check for the stage 1 brief, innovation assessment and journal note."""
import json
import re
from pathlib import Path

PROJ = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-B-RIDDOR长序列测量审计")
BRIEF = PROJ / "2026-12-28-RIDDOR长序列-可行性与查新简报.md"
INNO = PROJ / "创新性评估.md"
JOURNAL = PROJ / "目标刊推荐.md"
OUT = PROJ / "stage1_ridhist_doc_check.json"

checks = []


def chk(cond, name, detail=None):
    checks.append({"assert": name, "pass": bool(cond),
                   "detail": None if detail is None else str(detail)[:300]})
    if not cond:
        print("FAIL:", name, "|", detail)


brief = BRIEF.read_text(encoding="utf-8")
inno = INNO.read_text(encoding="utf-8")
journal = JOURNAL.read_text(encoding="utf-8")
alltext = brief + "\n" + inno + "\n" + journal

must_brief = [
    "39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0",
    "256,597",
    "107 项断言全部通过", "23 项全部通过",
    "651", "495", "441", "54", "171", "150", "136", "142", "113", "145", "123", "136", "138", "128", "126",
    "86", "40", "−80.65%", "−74.55%", "−26.32%", "−11.27%", "1,497",
    "71", "104", "+46.48%", "86", "367", "+326.74%", "127", "120", "−5.51%",
    "336,722", "12,316", "13,175", "179,706", "20,695", "159,011", "+1,264.0%",
    "147,150", "16,568", "130,582", "155,250", "27,964", "127,286", "+5.50%", "+68.78%",
    "111,299", "22,094", "89,205", "443", "79,166", "19,910", "59,256", "314", "−28.87%", "−9.89%",
    "77,546", "18,822", "58,724", "303", "75,919", "18,047", "57,872", "292", "−2.10%", "−4.12%",
    "65,543", "51,229", "62,481", "61,406", "62,410", "59,931", "58,298", "16,929", "41,369", "203",
    "−47.62%", "−23.21%", "2019/20", "2021/22", "2014/15", "2025/26", "1974", "1985",
    "SIC 1980", "SIC 1992", "SIC 2007", "Workforce Jobs", "APS",
    "10.1093/occmed/kqs220", "10.5271/sjweh.4331", "10.1016/j.ssci.2019.05.034",
    "BMC Public Health", "Frontiers in Public Health", "Journal of Occupational Medicine and Toxicology",
    "CONDITIONAL GO",
]
missing = [s for s in must_brief if s not in brief]
chk(not missing, "brief contains all key verified values and identifiers", missing[:10])

for word, label in [
    ("；", "no semicolons in brief"),
    ("——", "no em dashes in brief"),
    ("……", "no ellipsis in brief"),
]:
    chk(word not in brief, label)
chk("……" not in inno and "；" not in inno and "——" not in inno, "no banned punctuation in innovation file")
chk("；" not in journal and "——" not in journal, "no banned punctuation in journal file")
chk("TODO" not in alltext and "待补" not in alltext and "??" not in alltext,
    "no TODO / placeholder markers in stage 1 docs")

# numbers cross-checked against JSON outputs
chk_js = json.loads((PROJ / "stage1_ridhist_check.json").read_text(encoding="utf-8"))
val_js = json.loads((PROJ / "stage1_ridhist_validation.json").read_text(encoding="utf-8"))
sel_js = json.loads((PROJ / "stage1_ridhist_selection_check.json").read_text(encoding="utf-8"))
chk(chk_js["failed"] == 0 and chk_js["total_checks"] == 107,
    "check JSON records 107 checks and 0 failures", (chk_js["passed"], chk_js["total_checks"]))
chk(val_js["failed"] == 0 and val_js["total_checks"] == 23,
    "validation JSON records 23 checks and 0 failures", (val_js["passed"], val_js["total_checks"]))
chk(sel_js["checks_failed"] == 0, "selection JSON records 0 failures",
    (sel_js["checks_passed"], sel_js["checks_total"]))
chk("35 / 40" in inno and "36/40" in inno, "innovation file states 35/40 and 36/40 target")
chk("CONDITIONAL GO" in inno, "innovation file states CONDITIONAL GO")
chk("71 条" in journal and "locked 63" in journal, "journal file carries the lock snapshot 71 / 63")

summary = {
    "total_checks": len(checks),
    "passed": sum(1 for c in checks if c["pass"]),
    "failed": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
}
OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print("TOTAL", summary["total_checks"], "PASSED", summary["passed"], "FAILED", summary["failed"])
print("OUT", OUT)
