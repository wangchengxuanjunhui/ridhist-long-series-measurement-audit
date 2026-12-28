# -*- coding: utf-8 -*-
"""Create Manuscript_draft_v0.2.md from v0.1 by in-place line edits.

Keeps v0.1 untouched, preserves the 305-line body layout (so STROBE line anchors
remain valid) and appends two reference entries (lines 306-307).
Applies the 14 P1 items and adopted P2 items from 对抗自审_BMCPublicHealth_v1.md.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
SRC = ROOT / "_src" / "round024_ridhist" / "stage3"
V01 = S3 / "Manuscript_draft_v0.1.md"
V02 = S3 / "Manuscript_draft_v0.2.md"
BAK = SRC / "Manuscript_draft_v0.1_backup_20261228.md"

lines = V01.read_text(encoding="utf-8").splitlines()
assert len(lines) == 305, len(lines)

if not BAK.exists():
    BAK.write_bytes(V01.read_bytes())

CH = {}

CH[5] = (
    "**Background:** The Health and Safety Executive (HSE) publishes RIDHIST, a series of reported work-related "
    "injuries in Great Britain from 1974 to 2025/26 whose reporting rules, industry classifications and employment "
    "denominators changed several times. We audited the published tables to separate discontinuities that coincide "
    "with rule changes from change within constant-definition intervals."
)

CH[7] = (
    "**Methods:** We analysed the frozen RIDHIST workbook published on 19 November 2026, with 52 annual records (1974 "
    "to 2025/26; 2025/26 provisional) in Table 1 (fatal workers), 45 (1981 to 2025/26) in Table 2 (fatal public) and "
    "52 employee plus 45 self-employed records in Table 3 (non-fatal). We coded the regulation, classification and "
    "denominator periods, checked arithmetic closure of every industry row, listed 15 break episodes and defined ten "
    "homogeneous intervals for Tables 1 and 3 and eight for Table 2. We compared the series with Labour Force Survey "
    "(LFS) self-reported injury estimates using coverage overlap indicators, bounded the 2012/13 threshold change, "
    "decomposed rate change into within-industry and composition components and ran nine sensitivity checks."
)

CH[9] = (
    "**Results:** Of 246 closure rows, 239 were evaluable and all passed. In crude first-to-last comparisons, fatal "
    "injuries to employees fell from 651 in 1974 to 86 in 2025/26 (-86.79%) and fatal workers from 495 in 1981 to "
    "126 in 2025/26 (-74.55%); the mixed comparison (651 to 126, -80.65%) spans two definitions, and in S10 (2014/15 "
    "to 2025/26) fatal workers fell 11.27%. Reported non-fatal employee injuries fell 95.14% in 1981, rose 1,263.99% "
    "in 1986/87 when over-3-day reporting began (new component 95.48% of the increase), and fell 28.87% in 2012/13. "
    "Counterfactual 2011/12 values of 80,931.3 to 92,933.3 imply predicted falls of 16.50% to 27.28%, or 57% to 94% "
    "of the observed fall. The upper coverage indicator averaged 47.4% and 46.2% in the over-3-day and over-7-day "
    "periods, and the lower indicator 38.1% and 33.9%. Within S10, the non-fatal rate fell 30.48%, with 93.88% "
    "accounted for by within-industry rates in a descriptive decomposition."
)

CH[11] = (
    "**Conclusions:** The long series is punctuated by reporting-rule discontinuities, while change within "
    "constant-definition intervals is smaller. Long-term statements should be confined to comparable intervals and "
    "quote the definitional basis."
)

CH[17] = (
    "Official statistics on reported work-related injuries are used to set prevention priorities, to evaluate "
    "regulation and to describe long-term change in workplace safety. Their interpretation depends on the measurement "
    "system behind them, including which injuries are reportable, who is covered, how industries are classified and "
    "which population forms the denominator. Evaluations of occupational safety and health surveillance treat these "
    "attributes as core features of a surveillance system [1], and a systematic review of worker under-reporting "
    "found that 20% to 91% of injuries or illnesses were not reported to management or compensation programmes [2]. "
    "A reported injury is therefore a joint outcome of an event and a reporting rule, and a change in the rule can "
    "move the recorded series without any change in the events."
)

CH[19] = (
    "The Health and Safety Executive (HSE) publishes RIDHIST, a historical workbook of injuries reported under the "
    "Reporting of Injuries, Diseases and Dangerous Occurrences Regulations (RIDDOR) and its predecessor regulations "
    "in Great Britain [3]. The workbook released on 19 November 2026 contains seven worksheets: Contents, Guidance, "
    "Notes, Background information, Table 1 (fatal injuries to workers, 1974 to 2025/26), Table 2 (fatal injuries to "
    "members of the public, 1981 to 2025/26) and Table 3 (non-fatal reported injuries to employees and the "
    "self-employed, 1974 to 2025/26). Table 1 and Table 3 carry regulation, industry classification and employment "
    "denominator codes for every year, and the Background information sheet lists seven regulation periods (a) to (g), "
    "five industry classification periods (h) to (l) and three denominator periods (m) to (o) [3]. The Notes sheet "
    "documents the main reporting changes, including the restriction to major injuries in 1981, the introduction of "
    "over-3-day reporting in 1986/87, the RIDDOR 1995 revision in 1996/97, the change of the non-fatal threshold from "
    "over 3 days to over 7 days in 2012/13 and the RIDDOR 2013 specified list in 2014/15."
)

CH[21] = (
    "The series is widely used as a long-run measure of workplace safety. Its first and last values are easy to "
    "quote, but they compare different reporting rules, different industry classifications and different denominators. "
    "Research using RIDDOR has examined disease reporting after the 2012 revision [4] and used RIDDOR records to "
    "describe reported dog bites at work [5]. An interrupted time series analysis of the 2012 Occupational Health and "
    "Safety Law in Türkiye found a large level change in reported occupational injuries after the reform [6]. In BMC "
    "Public Health, national survey data from Chile were used to examine occupational injuries among formal and "
    "informal workers [7], and administrative data were used to study prolonged work absence after injury [8]. These "
    "studies depend on surveillance series or survey reports whose coverage and rules shape what is measured. HSE "
    "publishes the reporting changes in the workbook Notes and Background information [3], but within the indexes "
    "searched we did not identify a previous systematic measurement audit that quantifies these changes across the "
    "RIDHIST long series."
)

CH[25] = (
    "The study asked three questions about the RIDHIST tables. First, which annual break points arise from changes in "
    "regulation, industry classification and denominators, how large are the adjacent-year changes and which periods "
    "are homogeneous? Second, do the published tables close arithmetically, that is do industry rows sum to the "
    "reported totals and do components sum to the reported totals under each reporting rule? Third, once rule-related "
    "breaks are identified, what change remains within constant-definition intervals, and how does the reported series "
    "compare with Labour Force Survey self-reported injury estimates? The contribution is a systematic measurement "
    "audit of the published tables with code for all 52 years, 246 closure rows, 15 break episodes, 10 comparable "
    "intervals for Tables 1 and 3 and 8 for Table 2, external comparison with two LFS workbooks, counterfactual "
    "bounds for the 2012/13 threshold change, a shift-share decomposition and nine sensitivity checks. We describe "
    "the published series only and do not estimate true injury incidence, policy effects or causal relationships."
)

CH[31] = (
    "The RIDHIST workbook was downloaded from the HSE website on 28 December 2026 and frozen before analysis. The "
    "file was 256,597 bytes with SHA-256 digest 39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0 "
    "(source https://www.hse.gov.uk/statistics/assets/docs/ridhist.xlsx). The Contents sheet records Date published 19 "
    "November 2026, and all three tables mark 2024/25 as revised (r) and 2025/26 as provisional (p). Two further HSE "
    "workbooks provided external comparison: LFSINJSUM (38,005 bytes, SHA-256 digest "
    "f1803a555f69d85c8c41d8434046940ba093e7afeb6f95da9e37592d8f6d5312), with annual self-reported work-related injury "
    "estimates for 2000/01 to 2025/26, and LFSINJIND (837,910 bytes, SHA-256 digest "
    "261dbaa7fdb7a3f1de924b92835d481ec4e20307e91e4529f22ef5b81a8fd1c2), with industry section estimates for 2023/24 to "
    "2025/26 [9], [10]. The fourth cached file was an HSE Labour Force Survey statistics page snapshot (56,784 bytes, "
    "SHA-256 digest bb2af161280cacbc998a5bca9147dc6e731444379660bea2c8e1427fbee8c975) used to locate the two "
    "workbooks. The four cached files totalled 1,189,296 bytes and are recorded in a hash manifest. HSE statistics "
    "guidance pages were retrieved on 28 December 2026. The RIDHIST workbook is the same frozen copy used in the "
    "feasibility stage."
)

CH[35] = (
    "Annual identifiers were taken from the year column after removing note markers and version suffixes. Structural "
    "codes were read as published: regulation codes (a) to (g), industry classification codes (h) to (l) and "
    "denominator codes (m) to (o). In Table 1, the 1974 to 1980 rows contain only the employees count, with workers "
    "and self-employed marked [x] and no rate. The worker series begins in 1981 and equals employees plus "
    "self-employed. Table 2 has eight industry columns and no denominator series. Table 3 has employee and "
    "self-employed blocks, with the self-employed block beginning in 1981. A data dictionary and codebook for the "
    "harmonised panels are provided in Additional file 1."
)

CH[37] = (
    "Missing markers [x], [u] and [z], and blank cells, were recorded as missing and not imputed. Published rates "
    "were used as published and not recomputed from counts. Percent changes were calculated as (later minus earlier) "
    "divided by earlier multiplied by 100, using unrounded values and decimal rounding to two decimal places; a "
    "change of 0.0% therefore reflects the published rounding of the rate. Long-run trends are descriptive "
    "log-linear regressions, with the annual percent slope equal to exp(b) minus 1 multiplied by 100 and R-squared "
    "reported; no inferential test or causal contrast was performed. Because the regression models do not allow for "
    "serial correlation or structural breaks, no standard errors, confidence intervals or p values are reported; "
    "slopes fitted across several code periods are descriptive summaries for reference only, and change within "
    "constant definitions is assessed from the interval-level changes in S01 to S10."
)

CH[45] = (
    "Adjacent-year percentage changes were computed for 51 transitions in Tables 1 and 3 and 44 transitions in Table "
    "2, covering every pair of consecutive published years. Calendar years are used to 1985 and 1 April to 31 March "
    "plan years from 1986/87, so the 1985 to 1986/87 transition spans a change of year convention as well as "
    "regulation. Fifteen break episodes were listed from code changes and Notes: nine code-change episodes and six "
    "within-code episodes documented in the Notes sheet (2015/16, 2019/20, 2020/21, 2021/22, 2024/25 and 2025/26). "
    "For each episode we report the code transition, the documented basis in the Background information and Notes "
    "sheets, and adjacent-year percentage changes. Comparable intervals were the maximal runs of consecutive years "
    "with the same code triplet (regulation, classification and denominator) for Tables 1 and 3, and the same "
    "regulation and classification pair for Table 2; the ten intervals for Tables 1 and 3 are the maximal runs "
    "defined by the union of the three types of change point."
)

CH[49] = (
    "The LFS annual series was aligned with RIDDOR for 2000/01 to 2025/26. RIDDOR employee totals were divided by "
    "LFS estimates, converted to the same unit. LFS estimates cover people who worked in the past 12 months, "
    "including employees and the self-employed, and are treated as an all-worker base; RIDDOR employee counts are "
    "compared with this base. The matching LFS definition used injuries with over-3-day absence through 2011/12 and "
    "over-7-day absence from 2012/13. LFS asks about both over-3-day and over-7-day absence in each year, although "
    "the over-7-day estimate is available from 2003/04 onward, which sets the start of the ratio series used below. "
    "Three coverage overlap indicators were defined: the upper coverage indicator is the reported employee total "
    "divided by the LFS estimate, the lower coverage indicator is the over-threshold component (over-3-day through "
    "2011/12 and over-7-day from 2012/13) divided by the LFS estimate, and the combined indicator adds self-employed "
    "RIDDOR reports to the numerator while retaining the same LFS all-worker denominator. These indicators describe "
    "coverage overlap and are not completeness, under-reporting or incidence estimates because RIDDOR and LFS use "
    "different thresholds, recall periods and collection methods. For industry comparison we used the LFS section "
    "estimates for 2023/24 to 2025/26 averaged over three years and mapped to the six RIDHIST industry groups. "
    "Sections marked [U1] were not imputed. For services (G-U), the five published over-7-day sections were summed to "
    "69 thousand as a lower bound denominator, and the residual of all industries minus manufacturing and "
    "construction, 94 thousand, was used as an upper bound denominator. The self-employed non-fatal block was not "
    "used for break or trend analysis because it lacks a published rate; it enters the Table 1 worker total, the "
    "Table 3 closure checks and the combined coverage indicator."
)

CH[53] = (
    "To bound the effect of the 2012/13 change from over 3 days to over 7 days, we used the ratio of LFS over-7-day "
    "to over-3-day estimates for 2003/04 to 2025/26, comprising 23 years. Four ratios were used: the minimum 0.6596, "
    "the median 0.7452, the maximum 0.7941 and the 2023/24 to 2025/26 average 0.6915. The calculation assumes that "
    "the ratio of over-7-day to over-3-day injuries among RIDDOR-reported injuries equals the ratio among LFS "
    "self-reported injuries. The 2011/12 counterfactual total was the major count of 22,094 plus the unrounded "
    "ratio multiplied by the 2011/12 over-3-day component of 89,205 (ratios in text and Table 4 are displayed to four "
    "decimal places); the predicted change was (counterfactual minus 111,299) divided by 111,299 and the residual "
    "was (79,166 minus counterfactual) divided by the counterfactual, compared with the observed 2012/13 total of "
    "79,166. For reference, the 2012/13 over-7-day component of 59,256 was 0.664 times the 2011/12 over-3-day "
    "component of 89,205. Further calculations addressed the 1996/97 major list expansion (major share held at the "
    "1995/96 value), the 1986/87 introduction of over-3-day reporting (new component as share of the total increase), "
    "the 1981 major-only basis, the two public-death steps in 1996/97 and 2014/15 (service group share of change), "
    "the 2024/25 exclusion of ONR-regulated workplaces (100 reports per year upper bound) and the mixed fatal base "
    "(651 employees in 1974 against 126 workers in 2025/26)."
)

CH[55] = (
    "For the shift-share decomposition, published rates were converted to derived employment by dividing the count "
    "by the rate per 100,000 and multiplying by 100,000. Industry employment shares were computed over the six "
    "industry groups. The change in the overall rate was decomposed into a within-industry rate term, a "
    "between-industry composition term and an interaction term. Derivations used published rates rounded by the "
    "publisher and are approximate, so the relative difference between derived and published overall rates is "
    "reported alongside each window. The windows were the two complete periods with constant regulation, "
    "classification and denominator, 2004/05 to 2011/12 and 2014/15 to 2025/26, applied to the Table 3 non-fatal "
    "employee rate and the Table 1 fatal worker rate. The fatal W4 window has 16 fewer deaths and is shown for "
    "completeness only, not interpreted."
)

CH[61] = (
    "Analysis used Python 3.14 with openpyxl. A second script re-read the workbook directly from the zipped OOXML "
    "package using zipfile and ElementTree without openpyxl, reconstructed every annual panel and recomputed closure, "
    "break percentages, LFS ratios, counterfactual values, log-linear slopes and shift-share components. The build "
    "script passed 78 assertions, the independent script passed 157 checks and the number reconciliation passed 162 "
    "checks, all with zero failures, and 18 derived panels were written. Reporting follows the Strengthening the "
    "Reporting of Observational Studies in Epidemiology (STROBE) statement [11], adapted to aggregate published "
    "tables, and the RECORD statement for studies using routinely collected health data [12] was consulted; because "
    "the tables contain no individual records, RECORD items on data linkage, access and validation of individual "
    "codes do not apply, and items on participants, sampling and follow-up likewise do not apply to a complete "
    "enumeration of official summary tables. These mappings are marked in the checklist submitted as supplementary "
    "material. A data dictionary and codebook for the harmonised panels are provided in Additional file 1. The "
    "analysis plan, harmonised panels, scripts and result file are preserved in a public repository, and the "
    "repository address is given on the title page."
)

CH[67] = (
    "The workbook contains 52 annual rows in Table 1 and in the Table 3 employee block, 45 in Table 2 and 45 in the "
    "Table 3 self-employed block (Table 1). Table 1 and Table 3 span 1974 to 2025/26, and Table 2 spans 1981 to "
    "2025/26. Calendar years are used for 1974 to 1985, and plan years running from 1 April to 31 March from 1986/87 "
    "onwards [3]. The 1985 to 1986/87 transition therefore spans a change of year convention as well as a change of "
    "regulation."
)

CH[69] = (
    "Regulation codes mark seven periods: (a) 1974 to 1980, (b) 1981 to 1985, (c) 1986/87 to 1995/96, (d) 1996/97 to "
    "2011/12, (e) 2012/13, (f) 2013/14 and (g) 2014/15 to 2025/26. Classification codes mark five periods: (h) 1974 "
    "to 1980, (i) 1981 to 1990/91, (j) 1991/92 to 2000/01, (k) 2001/02 to 2003/04 and (l) 2004/05 to 2025/26. "
    "Denominator codes mark three periods: (m) 1974 to 1980, (n) 1981 to 2003/04 and (o) 2004/05 to 2025/26. Table "
    "1 and Table 3 carry the same code triplet in every year. The ten homogeneous intervals (S01 to S10) are the "
    "maximal runs defined by the union of the regulation, classification and denominator change points and cover all "
    "52 years of Tables 1 and 3; eight intervals cover the 45 years of Table 2 (Table 1). Table 2 has no (k) "
    "segment because its classification column passes directly from (j) to (l) at 2001/02. Fatal injuries to workers "
    "totalled 1,497 in 2014/15 to 2024/25, and fatal injuries to employees fell from 651 in 1974 to 86 in 2025/26."
)

CH[73] = (
    "Of the 246 closure rows, 239 were evaluable and all 239 passed, with 7 rows for Table 1 workers in 1974 to 1980 "
    "not applicable because the worker series did not exist (Table 3). By measure, Table 1 employees passed in 52 "
    "years, Table 1 workers in 45 evaluable years, Table 2 public deaths in 45 years, Table 3 employees in 52 years "
    "and Table 3 self-employed in 45 years. Table 1 workers equalled employees plus self-employed in all 45 "
    "dual-column years. In Table 3 the component rule held in 45 years: total equalled major in 1981 to 1985 (5 "
    "years), major plus over-3-day in 1986/87 to 2011/12 (26 years), and major or specified plus over-7-day in "
    "2012/13 to 2025/26 (14 years). A Missing Industry row appears in both the employee and self-employed columns of "
    "Table 1 from 2012/13; it is 0 in both columns in 2012/13 to 2024/25, and in 2025/26 it is 1 in the workers and "
    "self-employed columns and 0 in the employees column. The single Missing Industry count did not break the "
    "zero-tolerance closure, which held with the row included. Table 1 included an Unclassified row in 1974 to "
    "1988/89, and Table 3 did so in 1974 to 1995/96. Table 2 industry columns changed coding at 2001/02: Mining and "
    "quarrying and Gas, electricity and water were [x] in 1981 to 2000/01 while Extractive and utility supply "
    "industries held values, and the positions were reversed from 2001/02."
)

CH[95] = (
    "Log-linear slopes are descriptive summaries and slopes fitted across several code periods are reported for "
    "reference only. Fatal injuries to workers fell 3.54% per year from 1981 to 2025/26 (R² 0.929), and the fatal "
    "rate fell 4.45% (R² 0.956), from 2.1 per 100,000 to 0.37, a change of -82.38%; this 45-year window spans seven "
    "regulation periods. Fatal injuries to employees fell 4.21% per year from 1974 to 2025/26 (R² 0.957) and 4.20% "
    "from 1981 to 2025/26 (R² 0.936). Within S10 (2014/15 to 2025/26), the fatal worker slope was -1.01% (R² 0.198) "
    "and the fatal rate slope was -1.72% (R² 0.385), compatible with substantial year-to-year variation around a "
    "smaller net fall; excluding 2020/21 and 2021/22 changed these slopes to -0.96% (R² 0.213) and -1.69% (R² "
    "0.401). Public deaths showed no overall 1981 to 2025/26 slope (+0.10%, R² 0.0) because two rule-related steps "
    "offset the intervening trend. Within the 1996/97 to 2013/14 interval the slope was -0.44% (R² 0.056), and in "
    "2014/15 to 2025/26 it was -2.68% (R² 0.243). Non-fatal employee injuries fell 1.49% per year in 1986/87 to "
    "2011/12 (R² 0.745), 2.45% in 2012/13 to 2025/26 (R² 0.711) and 2.28% in 2014/15 to 2025/26 (R² 0.578). "
    "Excluding 2020/21 and 2021/22 raised the last slope to -2.81% per year (R² 0.955). The non-fatal rate fell "
    "2.39% per year in 1986/87 to 2011/12 (R² 0.955), 3.11% in 2014/15 to 2025/26 (R² 0.714) and 3.89% excluding the "
    "pandemic years (R² 0.967)."
)

CH[101] = (
    "Across 2000/01 to 2011/12 (12 years, over-3-day definition), reported RIDDOR employee non-fatal injuries "
    "averaged 47.4% of the LFS estimate on the upper coverage indicator (annual range 38.6% to 58.1%), the lower "
    "indicator averaged 38.1% and the combined indicator 48.2% (Table 4, Figure 2). Across 2012/13 to 2025/26 (14 "
    "years, over-7-day definition), the upper indicator averaged 46.2% (range 38.3% to 52.4%), the lower indicator "
    "33.9% and the combined indicator 47.6%. In 2011/12 the indicators were 52.0% and 41.7%. In 2025/26 (provisional) "
    "the LFS over-7-day estimate was 145 thousand, RIDDOR reported 58,298 employee non-fatal injuries (40.2% upper), "
    "an over-7-day component of 41,369 (28.5% lower) and a combined total of 60,044 including 1,746 self-employed "
    "(41.4%)."
)

CH[103] = (
    "In the 2023/24 to 2025/26 average, RIDDOR recorded 60,213 employee non-fatal injuries per year (61,989.3 "
    "including 1,776.3 self-employed), against an LFS over-7-day estimate of 119 thousand and an LFS all-injury "
    "estimate of 616 thousand. Self-employed reports were 1,746 in 2025/26 (2.9% of the 60,044 combined total) and "
    "have no published rate, so they enter only the closure checks and the combined coverage indicator. The ratio to "
    "LFS over-7-day was 50.6% on the employee basis and 52.1% including the self-employed, while the ratio to all LFS "
    "self-reported injuries was 9.8% (Table 4). Sector differences were large. RIDDOR recorded 9,271.3 manufacturing "
    "injuries per year (15.40%), 3,829.3 in construction (6.36%) and 44,228.7 in services (73.45%). Against LFS "
    "over-7-day estimates of 13 thousand for manufacturing and 12 thousand for construction, coverage was 71.3% and "
    "31.9%. The published services sections summed to 69 thousand and the residual upper bound was 94 thousand, "
    "giving a coverage interval of 47.1% to 64.1%. LFS section estimates were [U1] for mining and quarrying (B) and "
    "for electricity, gas and water (D-E), where RIDDOR recorded 95.3 (0.16%) and 2,075.3 (3.45%). LFS all-injury "
    "shares differed from RIDDOR shares in both directions: manufacturing 9.4% in LFS compared with 15.40% in "
    "RIDDOR, construction 7.8% compared with 6.36%, and services 76.9% (a lower bound because 10 of 18 sections were "
    "published) compared with 73.45%. Agriculture recorded 713.0 RIDDOR injuries (1.18%) against an LFS all-injury "
    "estimate of 9 thousand (1.5%), a ratio of 7.9%."
)

CH[107] = (
    "Over 2003/04 to 2025/26 (23 years), the ratio of LFS over-7-day to over-3-day estimates ranged from 0.6596 to "
    "0.7941, with a median of 0.7452 and a 2023/24 to 2025/26 average of 0.6915. Applied to the 2011/12 major count "
    "of 22,094 and over-3-day component of 89,205, the four ratios gave counterfactual 2011/12 totals of 80,931.3 "
    "(minimum), 88,570.1 (median), 92,933.3 (maximum) and 83,780.0 (recent average). Relative to these values, the "
    "observed 2012/13 total of 79,166 represented predicted falls of -27.28%, -20.42%, -16.50% and -24.73%, against "
    "the observed change of -28.87%. The residuals were -2.18%, -10.62%, -14.81% and -5.51% (Table 4, Figure 2). The "
    "2011/12 over-3-day component is wider than the 2012/13 over-7-day component by construction; the 2012/13 "
    "over-7-day component of 59,256 was 0.664 times the 2011/12 over-3-day component of 89,205, close to the "
    "smallest LFS ratio of 0.660. Relative to the observed 28.87% fall, the threshold-compatible predicted falls of "
    "16.50% to 27.28% represent 57% to 94% of the observed fall. The residual could include the exclusion of rail and "
    "marine injuries and any other change in coverage, and the aggregate tables cannot assign it to a single rule."
)

CH[109] = (
    "Other measured mechanisms gave the following bounds. The 1996/97 major list expansion was associated with "
    "10,484.0 excess major injuries above the 17,480.0 expected from the 1995/96 share (59.98%). The 1986/87 rise was "
    "95.48% accounted for by the newly reported over-3-day component. In 1996/97 the service group accounted for "
    "98.22% of the public-death increase, and in 2014/15 it accounted for 103.66% of the public-death decrease "
    "because non-service deaths rose. The ONR exclusion could account for at most 4.03% of the 2024/25 non-fatal "
    "decline. The three fatal-base comparisons were crude first-to-last comparisons: -86.79% (employees, 1974 to "
    "2025/26, 651 to 86), -74.55% (workers, 1981 to 2025/26, 495 to 126) and -80.65% (mixed, 651 to 126), a gap of "
    "6.14 percentage points between the employee-basis and mixed comparisons."
)

CH[113] = (
    "For the Table 3 non-fatal employee rate (Figure 3), W1 (2004/05 to 2011/12) showed a published rate falling "
    "from 612 to 443 per 100,000 (-27.61%), derived employment rising from 24,779,444 to 25,001,318, a derived "
    "overall rate falling from 614.34 to 445.17 (relative differences +0.38% and +0.49%) and a derived change of "
    "-169.17 split into within-industry -159.48 (94.27%), composition -13.45 (7.95%) and interaction +3.76. Total "
    "count fell by 40,931, with services 56.67%, manufacturing 33.45% and construction 10.48% of the change. W2 "
    "(2014/15 to 2025/26) showed a published rate of 292 falling to 203 (-30.48%), derived employment of 25,813,513 "
    "rising to 28,600,297, derived rates of 294.11 and 203.84 (relative differences +0.72% and +0.41%) and a derived "
    "change of -90.27 split into within-industry -84.74 (93.88%), composition -6.52 (7.23%) and interaction +0.99. "
    "The count fell by 17,621, with services 61.22% and manufacturing 25.62%."
)

CH[115] = (
    "For the Table 1 fatal worker rate, W3 (2004/05 to 2011/12) showed a published rate falling from 0.78 to 0.58 "
    "(-25.64%), a derived rate change of -0.19, within-industry -0.17 (90.12%), composition -0.01 (6.46%) and "
    "interaction -0.01, with a count change of -52. W4 (2014/15 to 2025/26) showed a published rate of 0.46 falling "
    "to 0.37 (-19.57%), a derived rate change of -0.09, within-industry -0.04 (44.50%), composition -0.05 (58.68%) "
    "and interaction 0.00, with a count change of -16. W4 rests on 16 fewer deaths and industry-level changes in "
    "single figures, so it is reported for completeness as an illustration and is not interpreted; industry count "
    "shares are not reported for W4."
)

CH[119] = (
    "S1 (pandemic exclusion) removed 2020/21 and 2021/22 and changed the 2014/15 to 2025/26 slopes from -2.28% to "
    "-2.81% for non-fatal injuries, -3.11% to -3.89% for the non-fatal rate, -2.68% to -2.95% for public deaths, "
    "-1.01% to -0.96% for fatal workers and -1.72% to -1.69% for the fatal rate, all the same sign. In the full 1981 "
    "to 2025/26 window, the fatal rate slope was -4.45% (R² 0.956) and -4.61% (R² 0.962) excluding the pandemic "
    "years. The non-fatal change decomposed into -13.67% for 2014/15 to 2019/20 and -11.05% for 2019/20 to 2025/26."
)

CH[140] = (
    "Regulation periods: (a) 1974 to 1980; (b) 1981 to 1985; (c) 1986/87 to 1995/96; (d) 1996/97 to 2011/12; (e) "
    "2012/13; (f) 2013/14; (g) 2014/15 to 2025/26. Classification periods: (h) 1974 to 1980; (i) 1981 to 1990/91; "
    "(j) 1991/92 to 2000/01; (k) 2001/02 to 2003/04; (l) 2004/05 to 2025/26. Denominator periods: (m) 1974 to 1980; "
    "(n) 1981 to 2003/04; (o) 2004/05 to 2025/26. Tables 1 and 3 have ten homogeneous intervals: S01 1974 to 1980 (7 "
    "years); S02 1981 to 1985 (5); S03 1986/87 to 1990/91 (5); S04 1991/92 to 1995/96 (5); S05 1996/97 to 2000/01 "
    "(5); S06 2001/02 to 2003/04 (3); S07 2004/05 to 2011/12 (8); S08 2012/13 (1); S09 2013/14 (1); S10 2014/15 to "
    "2025/26 (12). Table 2 has eight homogeneous intervals: 1981 to 1985 (5); 1986/87 to 1990/91 (5); 1991/92 to "
    "1995/96 (5); 1996/97 to 2000/01 (5); 2001/02 to 2011/12 (11); 2012/13 (1); 2013/14 (1); 2014/15 to 2025/26 (12). "
    "Table 2 has no (k) segment because its classification column passes directly from (j) to (l) at 2001/02. r, "
    "revised; p, provisional."
)

CH[162] = (
    "Changes are adjacent-year percentage changes from the previous year. In 1981 fatal employees changed +0.23%. "
    "APS, Annual Population Survey; CQC, Care Quality Commission; NA, not available; NADOR, Notification of Accidents "
    "and Dangerous Occurrences Regulations; ONR, Office for Nuclear Regulation; SIC, Standard Industrial "
    "Classification."
)

CH[181] = "Panel A. Coverage overlap indicators: reported RIDDOR non-fatal employee injuries as a percentage of LFS self-reported estimates"

CH[183] = "| Period | Years, n | Upper coverage indicator, mean % (range) | Lower coverage indicator, mean % | Combined indicator, mean % |"

CH[210] = (
    "The upper coverage indicator is the reported employee total divided by the LFS estimate, the lower coverage "
    "indicator is the over-threshold component divided by the LFS estimate, and the combined indicator adds "
    "self-employed RIDDOR reports to the numerator with the same LFS denominator; these indicators describe coverage "
    "overlap and are not completeness or under-reporting estimates. In Panel B, counterfactual 2011/12 totals were "
    "computed with unrounded LFS ratios; the table displays ratios to four decimal places; predicted change is "
    "(counterfactual minus 111,299) divided by 111,299 and residual is (79,166 minus counterfactual) divided by the "
    "counterfactual. In Panel C, LFS services over-7-day estimates are 69.0 thousand from five published sections and "
    "94.0 thousand as the residual upper bound. LFS all-injury estimates of 616.0 thousand (95% confidence interval "
    "577 to 655) are shown for context. Including self-employed RIDDOR reports gives 61,989.3 per year and 52.1% "
    "coverage of the LFS over-7-day all-industry estimate. Applying the 2025/26 LFS 95% confidence interval (118 to "
    "172 thousand) gives an upper coverage indicator of 33.9% to 49.4%. [U1], not published due to small sample; NA, "
    "not available."
)

CH[215] = (
    "(A) Fatal injuries to workers. The 1974 to 1980 points (open circles, dashed line) are employees only, because "
    "the worker series including the self-employed starts in 1981; the 1974 value was 651 and the 1981 worker value "
    "was 495, falling to 126 in 2025/26 (−74.55% on the worker basis and −80.65% across the mixed 1974 to 2025/26 "
    "base). (B) Fatal injuries to members of the public, 1981 to 2025/26; public deaths rose from 86 in 1995/96 to "
    "367 in 1996/97 when railway deaths were included, and fell from 291 in 2013/14 to 127 in 2014/15 after railway "
    "suicides were removed (with Care Quality Commission registered settings excluded from 2015/16). (C) Reported "
    "non-fatal injuries to employees on a logarithmic axis; the 1981 value of 12,316 reflects the major-injury-only "
    "basis (−95.14% from 1980), the 1986/87 value of 179,706 follows the introduction of over-3-day reporting "
    "(+1,263.99%), and the 2012/13 value of 79,166 follows the change of threshold from over 3 days to over 7 days "
    "(−28.87%); the 2014/15 to 2025/26 change was −23.21%. Light grey bands mark the ten homogeneous comparability "
    "intervals in Tables 1 and 3 (S01 to S10, labelled in panel A), and the eight Table 2 intervals are shaded in "
    "panel B. Vertical dotted lines mark five principal reporting-rule breaks (1981, 1986/87, 1996/97, 2012/13 and "
    "2014/15). Rates, versions and code changes are documented in Additional file 1 and the source workbook."
)

CH[220] = (
    "(A) Coverage overlap indicators: reported non-fatal employee injuries as a percentage of the Labour Force "
    "Survey self-reported estimate, 2000/01 to 2025/26. The upper coverage indicator is all reported non-fatal "
    "injuries divided by the LFS estimate and the lower indicator is the over-threshold component (over-3-day through "
    "2011/12 and over-7-day from 2012/13) divided by the LFS estimate. Mean upper coverage was 47.4% in the "
    "over-3-day era and 46.2% in the over-7-day era, and was 40.2% in 2025/26 with a lower indicator of 28.5%. (B) "
    "Counterfactual 2011/12 reported non-fatal injuries under four LFS over-7-day to over-3-day ratios (minimum "
    "0.6596, median 0.7452, maximum 0.7941 and the 2023/24 to 2025/26 average 0.6915), giving values of 80,931.3 to "
    "92,933.3 against the observed 2012/13 value of 79,166. Predicted changes of −27.28% to −16.50% leave residuals "
    "of −2.18% to −14.81% relative to the observed −28.87% change. The dashed vertical line marks the observed "
    "2012/13 value."
)

CH[225] = (
    "(A) Share of the modelled long-run decline in published rates accounted for by the within-industry rate "
    "component, the between-industry composition component and the interaction component for four windows: W1 and W2 "
    "for Table 3 non-fatal employee rates (2004/05 to 2011/12 and 2014/15 to 2025/26) and W3 and W4 for Table 1 "
    "fatal worker rates over the same windows. The within-industry component accounted for 94.27% and 93.88% of the "
    "non-fatal rate decline. W4 (44.50% within-industry, 58.68% composition) rests on 16 fewer deaths and is shown "
    "for completeness only, not interpreted. (B) Whether each pre-specified robustness check met its direction "
    "criterion: seven checks were classified as yes (S1, S2, S5, S6, S7, S8 and S9) and two as partial (S3, 27 of 29 "
    "endpoint signs matching; S4, counts and rates agreeing in most intervals but disagreeing in S03 and S05). Bars "
    "are coloured green for yes and amber for partial."
)

CH[233] = (
    "This audit treats the RIDHIST tables as a measurement system rather than as a record of safety outcomes. The "
    "system has two layers. The first is arithmetic: across 52 years and three tables, every evaluable industry row "
    "and component column added up exactly under the reporting rules that apply to its year, and the code triplets "
    "of Table 1 and Table 3 matched in every year. The second is comparability: the same 52 years contain seven "
    "regulation periods, five classification periods and three denominator periods, and only ten intervals have a "
    "constant code triplet. The two longest constant intervals are S07 (2004/05 to 2011/12, 8 years) and S10 "
    "(2014/15 to 2025/26, 12 years). The largest adjacent-year changes in the whole series fall on rule changes rather "
    "than on any continuous period. Reported non-fatal injuries fell 95.14% in 1981, rose 1,263.99% in 1986/87 and "
    "fell 28.87% in 2012/13, and public deaths rose 326.74% in 1996/97 and fell 56.36% in 2014/15. Between these "
    "steps, change within constant-definition intervals is smaller than the steps imply. HSE's own documentation "
    "already records the reporting changes and states that employer reporting of RIDDOR-defined non-fatal injuries is "
    "estimated at around half, and that comparisons between subsets need to allow for different reporting levels "
    "[13]. This audit adds quantified magnitudes for each break, zero-tolerance closure checks across all 246 rows, "
    "ten explicit comparable intervals, an external comparison with LFS estimates, bounded counterfactuals for the "
    "2012/13 threshold change and nine sensitivity checks."
)

CH[235] = (
    "The external comparison adds a second boundary. On the upper coverage indicator, reported non-fatal employee "
    "injuries averaged 47.4% of the LFS estimate in the over-3-day period and 46.2% in the over-7-day period, with "
    "the lower indicator averaging 38.1% and 33.9%. Coverage differed by industry from 31.9% in construction to 71.3% "
    "in manufacturing, and the services estimate was bounded between 47.1% and 64.1% because only part of the section "
    "estimates were published. These ratios describe coverage overlap; they are consistent with HSE's statement that "
    "employer reporting of RIDDOR-defined non-fatal injuries is estimated at around half [13] and with the "
    "under-reporting literature [2], while LFS and RIDDOR use different thresholds, recall periods and collection "
    "methods. The ratios are therefore not a completeness benchmark or a direct estimate of under-reporting. They do "
    "show that any statement about the level of work-related injury in Great Britain has to name the reporting system "
    "and the threshold."
)

CH[241] = (
    "First, a comparison of the first and last fatal counts. Taken directly, 651 fatal injuries to employees in 1974 "
    "and 126 fatal injuries to workers in 2025/26 give a fall of 80.65%. The employee basis, which is available in "
    "both years, gives 651 to 86, a fall of 86.79%. The worker basis, which starts in 1981 with 495, gives 495 to "
    "126, a fall of 74.55%. All three are crude first-to-last comparisons. The mixed comparison sits 6.14 percentage "
    "points from the employee-basis value, and none of the three can carry the label of an all-workers trend without "
    "the base being named. The 1974 to 1980 years have no rate because no denominator was published, and a rate "
    "comparison that starts before 1981 or crosses 2004/05 also crosses a denominator change."
)

CH[243] = (
    "Second, a comparison of the two largest non-fatal steps. The rise from 13,175 in 1985 to 179,706 in 1986/87 is "
    "not a sudden deterioration in workplace safety. New over-3-day reporting supplied 159,011 of the 166,531 "
    "increase, or 95.48%, and major injuries rose 57.08% as the major list was extended. Similarly, the fall from "
    "111,299 in 2011/12 to 79,166 in 2012/13 combined a higher reporting threshold with the exclusion of rail and "
    "marine injuries. Predicting the 2012/13 count from the 2011/12 count and four LFS over-7-day to over-3-day "
    "ratios gives 80,931.3 to 92,933.3, a predicted fall of 16.50% to 27.28% and a residual of -2.18% to -14.81% "
    "against the observed fall of 28.87%. The four ratios assume that the ratio of over-7-day to over-3-day injuries "
    "among RIDDOR-reported injuries equals the ratio among LFS self-reported injuries. Across the four scenarios, the "
    "threshold change alone is compatible with a fall of 16.50% to 27.28%, which is 57% to 94% of the observed "
    "28.87% fall. If RIDDOR-reported injuries are more severe on average than LFS self-reported injuries, the true "
    "ratio would be higher and the threshold-compatible share smaller. Major injuries, which are less sensitive to "
    "the threshold, fell only 9.89%. Neither step is a measure of risk change by itself."
)

CH[247] = (
    "Fourth, an attribution of post-2014/15 rate decline to industry structure. In the non-fatal rate, the "
    "within-industry component accounts for 94.27% of the modelled decline in 2004/05 to 2011/12 and 93.88% in "
    "2014/15 to 2025/26, while the composition component accounts for 7.95% and 7.23%. For the fatal worker rate the "
    "decomposition in 2014/15 to 2025/26 rests on 16 fewer deaths and single-figure industry changes, so W4 is shown "
    "for completeness only and is not interpreted. Derived employment comes from rounded published rates, so the "
    "components are descriptive only. The wider point is that an aggregate rate can fall because industry rates fall "
    "or because employment shifts to industries with lower rates, and the two components answer different questions."
)

CH[253] = (
    "The BMC Public Health studies in Chile used survey and administrative data to examine social and employment "
    "inequalities in occupational injury [7] and to predict prolonged absence after injury [8]. They illustrate the "
    "value of individual records for inequality analyses. RIDHIST cannot support that kind of analysis because it "
    "publishes aggregate counts, but it covers 52 years that survey and administrative studies rarely match. The "
    "surveillance evaluation framework of Yang and colleagues lists system attributes and measures for assessing a "
    "surveillance system [1], and the present audit maps onto several of those attributes: completeness against an "
    "external survey, comparability across definitions, and internal consistency. The coverage indicators reported "
    "here describe the overlap between RIDDOR reports and LFS self-reports over two threshold regimes, and they are "
    "not a direct estimate of completeness. Each of the four BMC Public Health articles supports a distinct part of "
    "the argument: the surveillance evaluation framework [1], the systematic review of under-reporting [2], the "
    "population survey of occupational injuries [7] and the analysis of prolonged work absence after injury [8]."
)

CH[263] = (
    "The audit used published aggregates and did not have individual records or the original employment "
    "denominators, so it could not recompute rates or conduct individual-level analysis; the RIDHIST workbook does "
    "not publish employment denominators, so derived employment was inferred from published rates and is not an "
    "employment estimate. Published rates were taken as given and are rounded to one decimal place before 2004/05 and "
    "to two decimal places after, while non-fatal rates are whole numbers, so small changes display as 0.0% and rate "
    "agreement can hide change below the display precision. Derived employment was inferred from rounded published "
    "rates and is approximate, with relative differences between derived and published overall rates from -0.82% to "
    "+1.24%, so the shift-share components describe shares rather than exact magnitudes. The 2012/13, 2013/14 and "
    "2014/15 rule changes overlap, and the aggregate tables cannot separate the threshold change from the exclusion "
    "of rail and marine injuries, the mixed regulation year or the removal of railway suicides. The 2012/13 "
    "counterfactual assumes that the ratio of over-7-day to over-3-day injuries among RIDDOR-reported injuries equals "
    "the ratio among LFS self-reported injuries; if RIDDOR-reported injuries are more severe on average than LFS "
    "self-reported injuries, the true ratio would be higher, the counterfactual would be higher and the "
    "threshold-compatible share of the observed fall would be smaller. The 2024/25 values are revised and 2025/26 "
    "values are provisional and may change in later releases. The LFS estimates are sample-based with confidence "
    "intervals and several sections are marked [U1]; applying the 2025/26 LFS 95% confidence interval (118 to 172 "
    "thousand) to the 58,298 reported employee injuries gives an upper coverage indicator of 33.9% to 49.4% around "
    "the 40.2% point estimate. The LFS and RIDDOR definitions and collection methods differ, so coverage indicators "
    "bound rather than measure under-reporting. The LFS over-7-day to over-3-day ratio is itself a survey estimate. "
    "RIDDOR non-fatal injuries are known to be substantially under-reported and the published rate applies to "
    "employees only, so the series is used here as a measurement audit and not as an estimate of true injury "
    "incidence. The conclusions are confined to Great Britain and do not extend to policy effects or causal "
    "relationships."
)

CH[265] = (
    "The literature search was bounded to OpenAlex, Crossref and PubMed, with Semantic Scholar rate-limited on two "
    "early queries, and CNKI, Google Scholar, Scopus, Web of Science and Embase were not searched. The three closest "
    "works were read at metadata and abstract level, and HSE statistics guidance pages were read on 28 December 2026, "
    "but the historical-picture report and annual commentaries were not read in full. These gaps define the limits "
    "of the novelty claim and are reported so that later reviews can update it."
)

CH[269] = (
    "The RIDHIST tables provide a 52-year record of reported work-related injuries in Great Britain whose arithmetic "
    "is internally consistent and whose comparability is limited by repeated changes in regulation, industry "
    "classification and denominators. Across 52 years there are ten constant-definition intervals for Tables 1 and 3 "
    "and eight for Table 2. The largest adjacent-year changes coincide with rule changes. In crude first-to-last "
    "comparisons, fatal injuries fell 86.79% from 1974 to 2025/26 on the employee basis and 74.55% from 1981 to "
    "2025/26 on the worker basis, against 80.65% for the mixed comparison. Reported non-fatal injuries fell 95.14% in "
    "1981, rose 1,263.99% in 1986/87 and fell 28.87% in 2012/13, and 95.48% of the 1986/87 increase was the new "
    "over-3-day component. Across the four LFS ratios, the 2012/13 threshold change alone is compatible with 57% to "
    "94% of the observed fall. The upper coverage indicator averaged 47.4% and 46.2% in the two threshold periods, "
    "with industry coverage from 31.9% to 71.3%. Within S10 (2014/15 to 2025/26), fatal injuries to workers fell "
    "11.27% in total (1.01% per year, R² 0.198) and non-fatal employee injuries fell 2.28% per year (23.21% in total, "
    "R² 0.578); the fatal worker slope across the seven-period 1981 to 2025/26 window was 3.54% per year for "
    "reference only. Long-term statements about this series should be confined to comparable intervals and should "
    "state the definitional basis, and future work should add individual-level reporting data to separate "
    "under-reporting from risk."
)

CH[287] = (
    "**Abbreviations:** APS, Annual Population Survey; CQC, Care Quality Commission; HSE, Health and Safety "
    "Executive; LFS, Labour Force Survey; NADOR, Notification of Accidents and Dangerous Occurrences Regulations; "
    "ONR, Office for Nuclear Regulation; OOXML, Office Open XML; RECORD, REporting of studies Conducted using "
    "Observational Routinely-collected health Data; RIDDOR, Reporting of Injuries, Diseases and Dangerous Occurrences "
    "Regulations; SIC, Standard Industrial Classification; STROBE, Strengthening the Reporting of Observational "
    "Studies in Epidemiology."
)

CH[291] = (
    "**Reporting guideline:** A Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) "
    "checklist adapted to aggregate official statistics and a note on RECORD applicability are provided as "
    "supplementary material."
)

REFS = [
    "1. Yang L, Branscum A, Kincl L. Understanding occupational safety and health surveillance: expert consensus on components, attributes and example measures for an evaluation framework. BMC Public Health. 2022;22(1):498. https://doi.org/10.1186/s12889-022-12895-6",
    "2. Kyung M, Lee SJ, Dancu C, Hong O. Underreporting of workers' injuries or illnesses and contributing factors: a systematic review. BMC Public Health. 2023;23(1):558. https://doi.org/10.1186/s12889-023-15487-0",
    "3. Health and Safety Executive. RIDHIST: historical statistics on reported injuries, 1974 to 2025/26 [dataset]. Bootle: Health and Safety Executive; 2026 [accessed 28 December 2026]. https://www.hse.gov.uk/statistics/assets/docs/ridhist.xlsx",
    "4. Waclawski E. Disease reporting after the Reporting of Injuries, Diseases, and Dangerous Occurrence Regulations (1995) (RIDDOR) is revised. Occupational Medicine. 2013;63(3):168-169. https://doi.org/10.1093/occmed/kqs220",
    "5. Owczarczak-Garstecka SC, Christley R, Watkins F, Yang H, Bishop B, Westgarth C. Dog bite safety at work: An injury prevention perspective on reported occupational dog bites in the UK. Safety Science. 2019;118:595-606. https://doi.org/10.1016/j.ssci.2019.05.034",
    "6. Ekimci Deniz F, Töreyin ZN, Akgün M. Asymmetric impact of the 2012 Occupational Health and Safety Law on occupational injury and disease reporting in Türkiye: An interrupted time series analysis with emphasis on emerging female occupational disease patterns. Scandinavian Journal of Work, Environment & Health. 2026. Advance online publication. https://doi.org/10.5271/sjweh.4331",
    "7. Vargas-Garrido H. Health conditions and occupational injuries in formal and informal employment: evidence from a national population-based survey in Chile. BMC Public Health. 2026;26(1):3834. https://doi.org/10.1186/s12889-026-29620-2",
    "8. Alvear-Vega S, Vargas-Garrido H, Núñez-Delafuente H. Factors associated with prolonged work absence after occupational injuries in Chile. BMC Public Health. 2026;26(1):3601. https://doi.org/10.1186/s12889-026-29402-w",
    "9. Health and Safety Executive. LFSINJSUM: self-reported work-related injuries, Labour Force Survey summary tables [dataset]. Bootle: Health and Safety Executive; 2026 [accessed 28 December 2026]. https://www.hse.gov.uk/statistics/assets/docs/lfsinjsum.xlsx",
    "10. Health and Safety Executive. LFSINJIND: self-reported work-related injuries by industry, Labour Force Survey tables [dataset]. Bootle: Health and Safety Executive; 2026 [accessed 28 December 2026]. https://www.hse.gov.uk/statistics/assets/docs/lfsinjind.xlsx",
    "11. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. The Lancet. 2007;370(9596):1453-1457. https://doi.org/10.1016/S0140-6736(07)61602-X",
    "12. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) Statement. PLOS Medicine. 2015;12(10):e1001885. https://doi.org/10.1371/journal.pmed.1001885",
    "13. Health and Safety Executive. Non-fatal injuries at work in Great Britain: statistical guidance [web page]. Bootle: Health and Safety Executive; 2026 [updated 13 October 2026; accessed 28 December 2026]. https://www.hse.gov.uk/statistics/causinj/overview.htm",
]

for ln, txt in sorted(CH.items()):
    assert 1 <= ln <= 305, ln
    assert lines[ln - 1].strip(), f"line {ln} is empty in v0.1"
    if "\n" in txt:
        lines[ln - 1] = txt
    else:
        lines[ln - 1] = txt

# lines 295-305 (indices 294..304) are the 11 reference entries
assert lines[292] == "## References", lines[292]
assert lines[294].startswith("1. Health and Safety Executive"), lines[294]
assert lines[304].startswith("11. von Elm"), lines[304]
lines = lines[:294] + REFS

out = "\n".join(lines) + "\n"
V02.write_text(out, encoding="utf-8")

# report metrics
text = V02.read_text(encoding="utf-8")
ms_lines = text.splitlines()
abstract = "\n".join(ms_lines[4:11])
print("lines", len(ms_lines), "words", len(text.split()), "abstract_words", len(abstract.split()))
print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest())
print("bytes", V02.stat().st_size)
