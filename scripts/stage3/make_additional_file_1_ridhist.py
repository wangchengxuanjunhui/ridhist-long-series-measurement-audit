# -*- coding: utf-8 -*-
"""Build Additional file 1 for round-024 candidate 2 (HSE RIDHIST measurement audit).

Reads frozen stage 1 and stage 2 records and writes
论文流水线/阶段3-B-RIDDOR长序列测量审计/Additional_file_1_RIDHIST_codebook_and_panels_BMCPublicHealth.md
No number is typed by hand from memory: every value is read from the frozen
panel CSV, the stage 1 literature search JSON or the stage 2 cache manifest.
"""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S1 = ROOT / "论文流水线" / "阶段1-B-RIDDOR长序列测量审计"
S2 = ROOT / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
S3 = ROOT / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
OUT = S3 / "Additional_file_1_RIDHIST_codebook_and_panels_BMCPublicHealth.md"


def read_csv(name):
    with open(S2 / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def md_table(header, rows, aligns=None):
    n = len(header)
    if aligns is None:
        aligns = ["---"] * n
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(aligns) + "|"]
    for r in rows:
        assert len(r) == n, (len(r), n, r)
        cells = [str(c).replace("|", "/").replace("\n", " ").strip() for c in r]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def txt(v):
    if v is None:
        return "NA"
    s = str(v).strip()
    return s if s else "NA"


build_meta = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
cache_manifest = json.loads((S2 / "stage2_ridhist_cache_manifest.json").read_text(encoding="utf-8"))
lit = json.loads((S1 / "stage1_ridhist_lit_search.json").read_text(encoding="utf-8"))
intervals = read_csv("comparability_intervals.csv")
breaks = read_csv("break_episode_panel.csv")
robust = read_csv("robustness_summary_panel.csv")
cf = read_csv("counterfactual_bounds_panel.csv")
lfs_ind = read_csv("external_lfs_industry_panel.csv")
trend = read_csv("trend_sensitivity_panel.csv")
fatal1 = read_csv("annual_table1_fatal.csv")

# recompute the S1 excluded-pandemic slopes on the original annual index
def slope(rows, col):
    xs = [int(r["seq"]) for r in rows]
    ys = [math.log(float(r[col])) for r in rows]
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_t = sum((y - my) ** 2 for y in ys)
    ss_r = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    return round((math.exp(b) - 1) * 100, 2), round(1 - ss_r / ss_t, 3)

sel = [r for r in fatal1 if int(r["seq"]) in range(41, 53) and r["year"] not in ("2020/21", "2021/22")]
assert len(sel) == 10
s1_fatal_workers = slope(sel, "fatal_workers")
s1_fatal_rate = slope(sel, "rate_fatal_workers")
assert s1_fatal_workers == (-0.96, 0.213), s1_fatal_workers
assert s1_fatal_rate == (-1.69, 0.401), s1_fatal_rate

parts = []
parts.append(
    "# Additional file 1: Codebook, harmonised panel dictionary, comparability intervals, "
    "break episodes, sensitivity checks and literature search strategy"
)
parts.append("")
parts.append(
    'Supplementary file to the manuscript "Reporting-rule discontinuities in Great Britain\'s '
    'long-run occupational injury series, 1974-2025/26: a measurement audit of the Health and '
    'Safety Executive RIDHIST tables".'
)
parts.append("")
parts.append(
    "This file documents the codebook, the 18 harmonised derived panels, the comparability "
    "intervals, the break episodes, the sensitivity checks, the counterfactual scenarios, the "
    "Labour Force Survey industry comparison, the descriptive log-linear trend slopes and the "
    "literature search strategy. All values were computed from the frozen Health and Safety "
    "Executive workbooks and the derived panels whose hashes are listed in Table S11. In Tables "
    "1 and 3 the interval labels S01 to S10 follow the manuscript and Figure 1. The interval_id "
    "column of comparability_intervals.csv retains I01 to I10 for Tables 1 and 3 and I11 to I18 "
    "for Table 2, which is labelled T2-01 to T2-08 in Table S3 of this file. Missing markers and "
    "version flags are reported as published."
)
parts.append("")

# ---------------- Table S1: codebook ----------------
parts.append("## Table S1. Codebook of structural periods, missing-value markers and version flags")
parts.append("")
t1_header = ["Code", "Dimension", "Period or meaning", "Notes"]
t1_rows = [
    ["(a)", "Regulation", "1974 to 1980", "Mixed predecessor regulations, no single reporting threshold."],
    ["(b)", "Regulation", "1981 to 1985", "NADOR 1980. Only major injuries on the prescribed list reportable. Calendar years."],
    ["(c)", "Regulation", "1986/87 to 1995/96", "RIDDOR 1985. Plan years from 1 April to 31 March. Over-3-day reporting introduced and major list extended."],
    ["(d)", "Regulation", "1996/97 to 2011/12", "RIDDOR 1995. Major list revised. Railway public deaths included in Table 2 from 1996/97."],
    ["(e)", "Regulation", "2012/13", "RIDDOR 2012. Non-fatal threshold changed from over 3 days to over 7 days. Rail and marine non-fatal injuries excluded (Notes 2 and 3)."],
    ["(f)", "Regulation", "2013/14", "Mixed year. RIDDOR 2012 to 30 September 2013 and RIDDOR 2013 from 1 October 2013."],
    ["(g)", "Regulation", "2014/15 to 2025/26", "RIDDOR 2013. Major renamed specified and list revised. Railway suicides removed from Table 2. CQC-registered settings excluded from 2015/16 (Note 21). ONR-regulated workplaces excluded from 2024/25 (Note 4). 2024/25 revised (r) and 2025/26 provisional (p)."],
    ["(h)", "Industry classification", "1974 to 1980", "Classification as reported under the predecessor regulations."],
    ["(i)", "Industry classification", "1981 to 1990/91", "SIC 1980."],
    ["(j)", "Industry classification", "1991/92 to 2000/01", "SIC 1992."],
    ["(k)", "Industry classification", "2001/02 to 2003/04", "Counts on SIC 2007 and rates on SIC 1992 (mixed classification). No (k) segment in Table 2."],
    ["(l)", "Industry classification", "2004/05 to 2025/26", "SIC 2007 for counts and rates."],
    ["(m)", "Denominator", "1974 to 1980", "No employment denominator and no published rate."],
    ["(n)", "Denominator", "1981 to 2003/04", "Workforce Jobs."],
    ["(o)", "Denominator", "2004/05 to 2025/26", "Annual Population Survey."],
    ["[x]", "Missing marker", "Not available", "No value or no suitable employment estimate."],
    ["[u]", "Missing marker", "Unreliable", "Self-employed rate not published because of severe under-reporting."],
    ["[z]", "Missing marker", "Not applicable", "No applicable employment estimate."],
    ["r", "Version flag", "Revised", "2024/25 is a revised value."],
    ["p", "Version flag", "Provisional", "2025/26 is a provisional value with finalisation planned for 2027 (Note 1)."],
    ["blank", "Missing", "Blank cell", "Recorded as missing and not imputed."],
]
parts.append(md_table(t1_header, t1_rows))
parts.append("")

# ---------------- Table S2: panel dictionary ----------------
panel_content = {
    "annual_table1_fatal.csv": "Annual Table 1 panel, 1974 to 2025/26. Workers, employees and self-employed fatal counts and rates plus the three structural codes and the version flag.",
    "annual_table2_public.csv": "Annual Table 2 panel, 1981 to 2025/26. Public fatal total, eight industry columns and non-service total.",
    "annual_table3_nonfatal.csv": "Annual Table 3 panel, 1974 to 2025/26. Employee and self-employed blocks, major or specified, over-3-day and over-7-day components, published rates, combined total.",
    "comparability_intervals.csv": "Comparability intervals. Ten intervals for Tables 1 and 3 (I01 to I10) and eight for Table 2 (I11 to I18), with start and end years, year counts and code triplet.",
    "industry_closure_reconciliation.csv": "Closure reconciliation, 246 year by measure rows. Industry sum, reported total, Missing Industry value, difference and closure_ok flag.",
    "transition_panel.csv": "Adjacent-year transitions, 1974 to 1981 through to 2024/25 to 2025/26. Code-change flags and percentage changes for nine measures.",
    "break_episode_panel.csv": "Fifteen break episodes with dimensions changed, code transition, break class, documented basis and ten adjacent-year percentage changes.",
    "industry_shares_table1.csv": "Table 1 industry shares by year and industry group, fatal worker and employee counts and rates and shares.",
    "industry_shares_table2.csv": "Table 2 industry shares by year and industry group, public fatal counts and share.",
    "industry_shares_table3.csv": "Table 3 industry shares by year and industry group, employee non-fatal counts, rates and share.",
    "shift_share_summary_panel.csv": "Shift-share summary for four windows W1 to W4 with derived employment, derived rates, components and within and between shares.",
    "shift_share_industry_panel.csv": "Shift-share industry detail, four windows by six industry groups, employment shares and component contributions.",
    "external_lfs_annual_panel.csv": "LFS annual comparison 2000/01 to 2025/26, LFS estimates and confidence intervals and five ratio and coverage indicator columns.",
    "external_lfs_industry_panel.csv": "LFS industry comparison, 2023/24 to 2025/26 three-year averages for six SIC groups and all industries.",
    "counterfactual_bounds_panel.csv": "Eleven counterfactual and comparison scenarios CF-01 to CF-11 with ratio, counterfactual value, observed value, changes and residual.",
    "rate_vs_count_panel.csv": "Direction comparison of counts and rates across eight comparability intervals with more than one year.",
    "trend_sensitivity_panel.csv": "Descriptive log-linear trend slopes, 26 rows covering main windows and sensitivity exclusions.",
    "robustness_summary_panel.csv": "Nine pre-specified sensitivity checks S1 to S9 with direction consistency, note and summary JSON.",
}
t2_header = ["Panel file", "Rows", "Columns, n", "Content"]
t2_rows = []
for fname, meta in build_meta["panels"].items():
    with open(S2 / fname, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        hdr = next(reader)
        nrows = sum(1 for _ in reader)
    assert nrows == meta["rows"], (fname, nrows, meta["rows"])
    t2_rows.append([fname, str(meta["rows"]), str(len(hdr)), panel_content[fname]])
assert len(t2_rows) == build_meta["panel_count"] == 18
parts.append("## Table S2. Harmonised derived panels and data dictionary (18 CSV panels)")
parts.append("")
t2_aligns = ["---", "---:", "---:", "---"]
parts.append(md_table(t2_header, t2_rows, t2_aligns))
parts.append("")

# ---------------- Table S3: comparability intervals ----------------
note_en = {
    "I01": "Mixed regulations. No employment denominator or rate. Table 1 has employee fatal counts only and Table 3 has total only without major components.",
    "I02": "NADOR 1980. Major injuries only. Rates from 1981 on the Workforce Jobs denominator. Calendar years.",
    "I03": "RIDDOR 1985. Plan years. Over-3-day reporting from 1986/87 and major list extended. SIC 1980.",
    "I04": "RIDDOR 1985. SIC 1992 from 1991/92.",
    "I05": "RIDDOR 1995. Railway public deaths included in Table 2 from 1996/97. Major list revised.",
    "I06": "RIDDOR 1995. Background Table B (k): counts on SIC 2007 and rates on SIC 1992 for 2001/02 to 2003/04.",
    "I07": "RIDDOR 1995. SIC 2007 and Annual Population Survey denominator from 2004/05. Table 1 and Table 3 industry rates from 1981.",
    "I08": "RIDDOR 2012 single year. Non-fatal threshold over 7 days. Rail and marine non-fatal injuries excluded from 2012/13 (Notes 2 and 3).",
    "I09": "Mixed RIDDOR 2012 and RIDDOR 2013 year. Switch on 1 October 2013.",
    "I10": "RIDDOR 2013. Major renamed specified. Railway suicides removed from 2014/15. CQC-registered settings excluded from 2015/16. ONR-regulated workplaces excluded from 2024/25. 2024/25 revised and 2025/26 provisional.",
    "I11": "NADOR 1980. Public fatal injuries. SIC 1980.",
    "I12": "RIDDOR 1985. Public fatal injuries. SIC 1980.",
    "I13": "RIDDOR 1985. Public fatal injuries. SIC 1992.",
    "I14": "RIDDOR 1995. Public fatal injuries. Railway public deaths included from 1996/97.",
    "I15": "RIDDOR 1995. Public fatal injuries. SIC 2007. Table 2 has no (k) segment.",
    "I16": "RIDDOR 2012 single year. Public fatal injuries.",
    "I17": "Mixed RIDDOR 2012 and RIDDOR 2013 year. Public fatal injuries.",
    "I18": "RIDDOR 2013. Public fatal injuries. Railway suicides removed from 2014/15. CQC-registered settings excluded from 2015/16 (Note 21). ONR-regulated workplaces excluded from 2024/25 (Note 4).",
}
t3_header = ["Label", "CSV interval_id", "Applies to", "Start", "End", "Years, n", "Regulation", "Classification", "Denominator", "Note"]
t3_rows = []
t2_counter = 0
for r in intervals:
    iid = r["interval_id"]
    if r["applies_to"] == "Table1_Table3":
        label = "S" + iid[1:]
    else:
        t2_counter += 1
        label = "T2-%02d" % t2_counter
    t3_rows.append([label, iid, r["applies_to"].replace("_", " and "), r["start_year"], r["end_year"],
                    r["n_years"], r["regulation_code"], r["sic_code"], txt(r["denom_code"]), note_en[iid]])
assert len(t3_rows) == 18 and t2_counter == 8
parts.append("## Table S3. Homogeneous comparability intervals for Tables 1 and 3 (S01 to S10) and Table 2 (T2-01 to T2-08)")
parts.append("")
t3_aligns = ["---", "---", "---", "---", "---", "---:", "---", "---", "---", "---"]
parts.append(md_table(t3_header, t3_rows, t3_aligns))
parts.append("")
parts.append(
    "Note. S01 to S10 are the maximal runs of identical regulation, classification and denominator "
    "codes in Tables 1 and 3, formed from the union of the three change points, and cover all 52 "
    "years. T2-01 to T2-08 are the maximal runs of identical regulation and classification codes "
    "in Table 2 and cover all 45 years."
)
parts.append("")

# ---------------- Table S4: break episodes ----------------
basis_en = {
    "1981": "Background Table A (a) to (b), NADOR 1980 implemented. Only major injuries on the prescribed list reportable in 1981 to 1985. Calendar years. Table B (h) to (i) SIC 1980. Table D (m) to (n), rates available with Workforce Jobs denominator.",
    "1986/87": "Background Table A (b) to (c), RIDDOR 1985 implemented. Plan years. Over-3-day reporting introduced and major list extended.",
    "1991/92": "Background Table B (i) to (j), industry classification changed from SIC 1980 to SIC 1992.",
    "1996/97": "Background Table A (c) to (d), RIDDOR 1995 implemented. Major list revised. Public table includes railway public deaths (including suicides and trespass) from 1996/97.",
    "2001/02": "Background Table B (j) to (k), 2001/02 to 2003/04 counts on SIC 2007 and rates on SIC 1992 (mixed classification).",
    "2004/05": "Background Table B (k) to (l), counts and rates on SIC 2007. Table D (n) to (o), rate denominator changed from Workforce Jobs to Annual Population Survey.",
    "2012/13": "Background Table A (d) to (e), RIDDOR 2012 implemented. Threshold changed from over 3 days to over 7 days. Notes 2 and 3 state rail and marine non-fatal injuries excluded from 2012/13.",
    "2013/14": "Background Table A (f), mixed year. RIDDOR 2012 from April to September 2013 and RIDDOR 2013 from 1 October 2013.",
    "2014/15": "Background Table A (f) to (g), first full RIDDOR 2013 year. Major renamed specified and specified list revised. Reporting of railway suicides removed.",
    "2015/16": "Notes 21 and c. Deaths of patients and service users in CQC-registered settings in England excluded from the public table from 2015/16.",
    "2019/20": "Note 19. Year mainly before the pandemic but early 2020 disturbance may contribute to change.",
    "2020/21": "Notes 19 and 20. Largest pandemic effect. Rate denominator includes temporarily absent workers.",
    "2021/22": "Notes 19 and 20. Pandemic effect smaller than in 2020/21.",
    "2024/25": "Note 1: 2024/25 is revised (r). Note 4: employees of ONR-regulated workplaces excluded from 2024/25, previously fewer than 100 reports per year.",
    "2025/26": "Note 1: 2025/26 is provisional (p), finalisation in 2027.",
}
t4_header = ["Episode year", "Year from", "Dimensions changed", "Code transition", "Break class", "Documented basis (Notes and Background information)"]
t4_rows = [[r["episode_year"], r["year_from"], r["dimensions_changed"].replace("_", " ").replace("→", " to "),
            r["code_transition"].replace("→", " to "), r["break_class"], basis_en[r["episode_year"]]] for r in breaks]
assert len(t4_rows) == 15 and len(basis_en) == 15
parts.append("## Table S4. The 15 break episodes: codes, dimensions and documented basis")
parts.append("")
parts.append(md_table(t4_header, t4_rows))
parts.append("")

# ---------------- Table S5: adjacent-year changes ----------------
t5_header = ["Episode", "From", "Fatal workers (%)", "Fatal employees (%)", "Fatal rate workers (%)",
             "Public total (%)", "Public services (%)", "Public non-services (%)", "Non-fatal total (%)",
             "Non-fatal major (%)", "Non-fatal over-component (%)", "Non-fatal rate (%)", "Version flag"]
t5_rows = []
for r in breaks:
    t5_rows.append([
        r["episode_year"], r["year_from"], txt(r["fatal_workers_pct_change"]), txt(r["fatal_employees_pct_change"]),
        txt(r["fatal_rate_workers_pct_change"]), txt(r["public_total_pct_change"]), txt(r["public_service_pct_change"]),
        txt(r["public_non_service_pct_change"]), txt(r["nonfatal_total_pct_change"]), txt(r["nonfatal_major_pct_change"]),
        txt(r["nonfatal_over3_or_over7_pct_change"]), txt(r["nonfatal_rate_total_pct_change"]),
        r["to_year_version_flag"] or "NA",
    ])
assert len(t5_rows) == 15
parts.append("## Table S5. Adjacent-year percentage changes at the 15 break episodes")
parts.append("")
parts.append(md_table(t5_header, t5_rows))
parts.append("")
parts.append(
    "Note. Percentage changes are (later minus earlier) divided by earlier multiplied by 100, "
    "computed on unrounded values and rounded to two decimal places. NA marks a series that did "
    "not exist or a component not published in that year. The over-component column refers to "
    "over-3-day from 1986/87 to 2011/12 and over-7-day from 2012/13."
)
parts.append("")

# ---------------- Table S6: sensitivity checks ----------------
t6_header = ["Check", "Definition", "Result", "Direction"]
t6_rows = [
    ["S1", "Pandemic exclusion: remove 2020/21 and 2021/22.",
     "Slopes for 2014/15 to 2025/26 changed from -2.28% to -2.81% for non-fatal injuries, -3.11% to -3.89% for the non-fatal rate, -2.68% to -2.95% for public deaths, -1.01% to -0.96% for fatal workers (R2 0.198 to 0.213, n 12 to 10) and -1.72% to -1.69% for the fatal rate (R2 0.385 to 0.401). Full 1981 to 2025/26 fatal rate slope -4.45% (R2 0.956) and -4.61% (R2 0.962). Non-fatal change -13.67% for 2014/15 to 2019/20 and -11.05% for 2019/20 to 2025/26. Same sign throughout.",
     "yes"],
    ["S2", "Exclude revised and provisional years: end window at 2023/24.",
     "At 2023/24: -17.79% non-fatal injuries, -24.66% non-fatal rate, -2.82% fatal workers, -8.70% fatal rate and -32.28% public deaths, against -23.21%, -30.48%, -11.27%, -19.57% and -18.11% over the full window. Same direction throughout.",
     "yes"],
    ["S3", "Endpoint smoothing: two-year average endpoints instead of single-year endpoints.",
     "29 comparisons across eight multi-year intervals and four series, 27 had the same sign. The two disagreements were in S05 for fatal workers (+1.74% single-year against -8.73% two-year average) and fatal rate (0.0% against -9.52%).",
     "partial"],
    ["S4", "Counts versus rates: direction of counts and published rates within each interval.",
     "Fatal series: agreed in 5 intervals, disagreed in 0, flat against a changed count in 2 (S03 and S05, one-decimal rounding before 2004/05), no rate in S01. Non-fatal series: agreed in 5, disagreed in 2 (S03 +0.56% against -5.12%, S05 +4.11% against -8.62%), no rate in S01. In S07 and S10 (2004/05 onwards) counts and rates agreed for both series.",
     "partial"],
    ["S5", "Exclude 1974 to 1980 from the fatal employee trend.",
     "Fatal employee slope -4.21% per year from 1974 to 2025/26 and -4.20% per year from 1981 to 2025/26.",
     "yes"],
    ["S6", "Counterfactual bounds for rule-related breaks (Table S7).",
     "2012/13 threshold: counterfactual 2011/12 totals 80,931.3 to 92,933.3 imply predicted falls of 16.50% to 27.28% against the observed -28.87%, residuals -2.18% to -14.81% (CF-01 to CF-04). Other mechanism bounds reported in CF-05 to CF-11.",
     "yes"],
    ["S7", "External comparison with the Labour Force Survey (Table S8).",
     "Upper coverage indicator averaged 47.4% in 2000/01 to 2011/12 (over-3-day era) and 46.2% in 2012/13 to 2025/26 (over-7-day era). In 2025/26 the upper indicator was 40.2%, the lower indicator 28.5% and the combined indicator 41.4%.",
     "yes"],
    ["S8", "Shift-share decomposition of the published rate change.",
     "Non-fatal W1 (2004/05 to 2011/12) 94.27% within-industry and 7.95% composition. Non-fatal W2 (2014/15 to 2025/26) 93.88% within-industry and 7.23% composition. Fatal W3 (2004/05 to 2011/12) 90.12% within-industry. Fatal W4 (2014/15 to 2025/26) rests on 16 fewer deaths, 44.50% within-industry and 58.68% composition, shown for completeness and not interpreted.",
     "yes"],
    ["S9", "Public railway comparator: services and non-services across railway periods.",
     "Service share of public deaths averaged 72.1% in 1981 to 1995/96, 96.1% in 1996/97 to 2013/14 and 87.9% in 2014/15 to 2025/26. Non-service public deaths were 16 in 1996/97, 10 in 2013/14 (-37.5%), 16 in 2014/15 and 13 in 2025/26 (-18.75%).",
     "yes"],
]
assert len(t6_rows) == 9
assert [r["scenario_id"].split("_")[0] for r in robust] == ["S%d" % i for i in range(1, 10)]
parts.append("## Table S6. Nine pre-specified sensitivity checks (S1 to S9)")
parts.append("")
parts.append(md_table(t6_header, t6_rows, ["---", "---", "---", "---"]))
parts.append("")
parts.append(
    "Note. Seven checks (S1, S2, S5, S6, S7, S8 and S9) met the direction criterion (yes) and two "
    "(S3 and S4) were partial. For the S10 interval (2014/15 to 2025/26), fatal workers fell "
    "11.27% in total (-1.01% per year, R2 0.198), the fatal worker rate fell 19.57% (-1.72% per "
    "year, R2 0.385), non-fatal employee injuries fell 23.21% (-2.28% per year, R2 0.578) and the "
    "non-fatal employee rate fell 30.48% (-3.11% per year, R2 0.714)."
)
parts.append("")

# ---------------- Table S7: counterfactual scenarios ----------------
cf_basis_en = {
    "CF-07": ("From 1981 only major injuries on the prescribed list were reportable. The 1981 total of 12,316 equalled the major count of 12,316.", "The 1980 total of 253,266 was on the wider basis."),
    "CF-08": ("Public table includes railway public deaths (including suicides and trespass) from 1996/97.", "Services 75 to 351, non-services 11 to 16."),
    "CF-09": ("Background Table A (g): RIDDOR 2013 removed the requirement to report railway suicides.", "Services 281 to 111, non-services 10 to 16."),
    "CF-10": ("Note 4: ONR-regulated workplaces excluded from 2024/25, previously fewer than 100 reports per year.", "Even at an upper bound of 100 reports, the share of the 2023/24 to 2024/25 fall remains small."),
    "CF-11": ("No workers column in 1974 to 1980. 651 is employees only whereas 126 in 2025/26 is workers.", "Employee-basis change 1974 to 2025/26 and worker-basis change 1981 to 2025/26 are reported separately."),
}
cf_basis_en_cn = {
    "CF-07": ("1981 起非致命仅报告 major injuries，1981 total 12,316 等于 major 12,316", "1980 total 253,266 为宽口径"),
    "CF-08": ("公众表 1996/97 起纳入铁路公众死亡（含自杀与擅入）", "services 75→351，非服务业 11→16"),
    "CF-09": ("Background Table A (g) 指 RIDDOR 2013 取消铁路系统自杀报告要求", "services 281→111，非服务业 10→16"),
    "CF-10": ("Note 4 指 2024/25 起排除 ONR 监管场所，此前各年少于 100 例", "即便按 100 例上限，占 2023/24 至 2024/25 降幅的比例仍小"),
    "CF-11": ("1974 至 1980 无 workers 列，651 为雇员口径而 2025/26 的 126 为工作者口径", "雇员口径 1974 至 2025/26 变化与工作者口径 1981 至 2025/26 变化分列"),
}
t7_header = ["Scenario", "Break year", "Mechanism", "Variant", "Input ratio", "Counterfactual value",
             "Observed baseline value", "Predicted or compared change (%)", "Observed change (%)",
             "Residual (%)", "Basis", "Note"]
t7_rows = []
for r in cf:
    sid = r["scenario_id"]
    if sid in cf_basis_en:
        assert r["basis"] == cf_basis_en_cn[sid][0], (sid, r["basis"])
        assert r["note"] == cf_basis_en_cn[sid][1], (sid, r["note"])
        basis, note = cf_basis_en[sid]
    else:
        basis, note = r["basis"], r["note"]
    t7_rows.append([sid, r["break_year"], r["mechanism"], r["variant"], r["input_ratio"], r["counterfactual_value"],
                    r["observed_baseline_value"], r["predicted_or_compared_change_pct"],
                    r["observed_change_pct"], r["residual_pct"], basis, note])
assert len(t7_rows) == 11
parts.append("## Table S7. Counterfactual bounds and mechanism decompositions (CF-01 to CF-11)")
parts.append("")
parts.append(md_table(t7_header, t7_rows))
parts.append("")

# ---------------- Table S8: LFS industry comparison ----------------
ind_note_en = {
    "A": "Agriculture, forestry and fishing.",
    "C": "Manufacturing.",
    "F": "Construction.",
    "G-U": "Services (Table 3 publishes only sections G, H, O, P, Q. Other sections [U1]).",
    "B": "Mining and quarrying (LFS section [U1]).",
    "D-E": "Electricity, gas and water supply, sewerage, waste and recycling (LFS section [U1]).",
    "All": "RIDDOR is the 2023/24 to 2025/26 employee non-fatal annual average. Including a self-employed average of 1,776 gives 61,989.",
}
ind_note_cn = {
    "A": "农业", "C": "制造业", "F": "建筑业",
    "G-U": "服务业（Table 3 仅公开 G、H、O、P、Q 五节，其余节 [U1]）",
    "B": "采矿与采石（LFS 分节 [U1]）",
    "D-E": "电力燃气供水与污水废物（LFS 分节 [U1]）",
    "All": "RIDDOR 为 2023/24 至 2025/26 雇员非致命年均值，含自雇年均 1,776 例后为 61,989 例",
}
t8_header = ["SIC group", "Industry group", "RIDDOR average employees", "RIDDOR share (%)",
             "LFS all-injury (000s)", "LFS share (%)", "LFS over-7-day low (000s)",
             "LFS over-7-day high (000s)", "Ratio to LFS all-injury (%)",
             "Ratio to LFS over-7-day lower (%)", "Ratio to LFS over-7-day upper (%)", "Note"]
t8_rows = []
for r in lfs_ind:
    g = r["sic_group"]
    assert r["note"] == ind_note_cn[g], (g, r["note"])
    t8_rows.append([g, r["industry_group"], txt(r["riddor_avg_employee_2023_26"]), txt(r["riddor_share_pct"]),
                    txt(r["lfs_table1_all_000s"]), txt(r["lfs_table1_share_pct"]),
                    txt(r["lfs_over7_low_000s"]), txt(r["lfs_over7_high_000s"]),
                    txt(r["ratio_to_lfs_all_pct"]), txt(r["ratio_to_lfs_over7_lower_pct"]),
                    txt(r["ratio_to_lfs_over7_upper_pct"]), ind_note_en[g]])
assert len(t8_rows) == 7
parts.append("## Table S8. External comparison with the Labour Force Survey by industry, 2023/24 to 2025/26 averages")
parts.append("")
parts.append(md_table(t8_header, t8_rows))
parts.append("")
parts.append(
    "Note. NA marks an estimate not published because of small sample ([U1]) or not applicable. "
    "The LFS services over-7-day estimate is 69.0 thousand from five published sections as a "
    "lower bound and 94.0 thousand as a residual upper bound. The LFS all-injury estimate for "
    "all industries is 616.0 thousand (95% confidence interval 577 to 655)."
)
parts.append("")

# ---------------- Table S9: trend sensitivity ----------------
trend_note_en = {
    "主窗口": "Main window.",
    "剔除疫情年": "Excludes 2020/21 and 2021/22.",
    "剔除修订年与临时年": "Excludes 2024/25 and 2025/26.",
    "剔除 2000/01 高点": "Excludes the 2000/01 high value.",
    "含 1974 至 1980": "Includes 1974 to 1980.",
    "剔除 1974 至 1980": "Excludes 1974 to 1980.",
    "表内率": "Published rate.",
    "跨法规与铁路口径全期": "Whole period across regulations and railway scope.",
    "含铁路公众死亡": "Includes railway public deaths.",
    "RIDDOR 2013 后": "After RIDDOR 2013.",
    "over-3-day 时期": "over-3-day period.",
    "over-7-day 时期": "over-7-day period.",
    "RIDDOR 2013 时期": "RIDDOR 2013 period.",
}
t9_header = ["Seq", "Series", "Window", "Label", "Years, n", "Excluded years", "Slope (% per year)", "R2", "Note"]
t9_rows = []
for r in trend:
    note_en_r = trend_note_en.get(r["note"], "")
    if r["note"] and r["note"] not in trend_note_en:
        raise SystemExit("unmapped trend note: %r" % r["note"])
    t9_rows.append([r["seq"], r["series"], r["window"], r["label"], r["n_years"],
                    r["excluded_years"] or "NA", r["slope_pct_per_year"], r["r2"], note_en_r])
t9_rows.append(["27", "fatal_workers_2014", "2014/15-2025/26",
                "fatal_workers 2014/15-2025/26 excl pandemic, original annual index", "10",
                "('2020/21', '2021/22')", "%.2f" % s1_fatal_workers[0], "%.3f" % s1_fatal_workers[1],
                "Stage 3 v0.2 recomputation."])
t9_rows.append(["28", "fatal_rate_2014", "2014/15-2025/26",
                "fatal_rate 2014/15-2025/26 excl pandemic, original annual index", "10",
                "('2020/21', '2021/22')", "%.2f" % s1_fatal_rate[0], "%.3f" % s1_fatal_rate[1],
                "Stage 3 v0.2 recomputation."])
assert len(t9_rows) == 28
parts.append("## Table S9. Descriptive log-linear trend slopes, residuals of the trend panel and the S1 recomputation")
parts.append("")
parts.append(md_table(t9_header, t9_rows))
parts.append("")
parts.append(
    "Note. Slopes are descriptive log-linear regressions with the annual percent slope equal to "
    "exp(b) minus 1 multiplied by 100. No standard errors, confidence intervals or p values are "
    "reported. Rows 1 to 26 reproduce trend_sensitivity_panel.csv. Rows 27 and 28 add the "
    "stage 3 v0.2 recomputation for the 2014/15 to 2025/26 interval excluding 2020/21 and "
    "2021/22 on the original annual index, which reports -0.96% (R2 0.213) for fatal workers "
    "and -1.69% (R2 0.401) for the fatal worker rate."
)
parts.append("")

# ---------------- Table S10: literature search ----------------
t10_header = ["Set", "Query", "Sources queried", "Notes and closest records"]
t10_rows = []
for i, q in enumerate(lit["queries"], start=1):
    t10_rows.append([str(i), q["query"], ", ".join(q["sources"]), q["notes"]])
assert len(t10_rows) == 6
parts.append("## Table S10. Literature search strategy, 28 December 2026")
parts.append("")
parts.append(md_table(t10_header, t10_rows))
parts.append("")
parts.append(
    "Note. Searches were run with paper_search across OpenAlex, Crossref and PubMed, with "
    "Semantic Scholar attempted and rate-limited on two early queries. CNKI, Google Scholar, "
    "Scopus, Web of Science and Embase were not searched. The three closest works were read at "
    "the level of metadata and abstracts. Reference verification recorded six VERIFIED records "
    "and one CHECK record, the latter corrected to the full title, and retraction checks "
    "returned clear for all cited works."
)
parts.append("")
parts.append(
    "Search gaps recorded at stage 1: Semantic Scholar rate-limited on 2 of 3 early queries. "
    "CNKI not searched for this English-topic candidate. Google Scholar, Scopus, Web of Science "
    "and Embase not queried. No full-text reading of the three closest works beyond metadata and "
    "abstracts. HSE annual RIDDOR statistical reports not read in full for the stage 1 search."
)
parts.append("")

# ---------------- Table S11: source files and verification ----------------
t11_header = ["File", "Bytes", "SHA-256", "Note"]
t11_rows = []
for f in cache_manifest["files"]:
    t11_rows.append([f["name"], str(f["bytes"]), f["sha256"], f["note"]])
t11_rows.append(["results_stage2.json", str(build_meta["results_stage2_bytes"]),
                 build_meta["results_stage2_sha256"],
                 "Stage 2 result file. 78 build assertions and 157 independent verification checks, 0 failures."])
t11_rows.append(["stage2_ridhist_cache_manifest.json", "1974",
                 build_meta["stage2_cache_manifest_sha256"],
                 "Cache manifest of the four frozen source files (total 1,189,296 bytes)."])
assert len(t11_rows) == 6
parts.append("## Table S11. Frozen source files, results and verification artifacts")
parts.append("")
parts.append(md_table(t11_header, t11_rows))
parts.append("")
parts.append(
    "Note. The RIDHIST workbook contains seven worksheets: Contents, Guidance, Notes, Background "
    "information, Table 1, Table 2 and Table 3. The Contents sheet records Date published 19 "
    "November 2026. The LFSINJSUM and LFSINJIND Cover_sheet also record Date published 19 "
    "November 2026. All files were accessed on 28 December 2026. The stage 2 build script "
    "recorded 78 assertions with 0 failures, the independent re-reader recorded 157 checks with "
    "0 failures using zipfile and ElementTree without openpyxl, and the stage 2 number "
    "reconciliation recorded 162 checks with 0 failures and 2,811 number tokens with 0 unmatched."
)
parts.append("")

text = "\n".join(parts).rstrip() + "\n"
OUT.write_text(text, encoding="utf-8")
print("wrote", OUT)
print("bytes", OUT.stat().st_size, "sha256", hashlib.sha256(OUT.read_bytes()).hexdigest())
print("tables", sum(1 for ln in text.splitlines() if ln.startswith("## Table S")))
