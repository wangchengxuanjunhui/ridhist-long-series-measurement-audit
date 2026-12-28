# Additional file 1: Codebook, harmonised panel dictionary, comparability intervals, break episodes, sensitivity checks and literature search strategy

Supplementary file to the manuscript "Reporting-rule discontinuities in Great Britain's long-run occupational injury series, 1974-2025/26: a measurement audit of the Health and Safety Executive RIDHIST tables".

This file documents the codebook, the 18 harmonised derived panels, the comparability intervals, the break episodes, the sensitivity checks, the counterfactual scenarios, the Labour Force Survey industry comparison, the descriptive log-linear trend slopes and the literature search strategy. All values were computed from the frozen Health and Safety Executive workbooks and the derived panels whose hashes are listed in Table S11. In Tables 1 and 3 the interval labels S01 to S10 follow the manuscript and Figure 1. The interval_id column of comparability_intervals.csv retains I01 to I10 for Tables 1 and 3 and I11 to I18 for Table 2, which is labelled T2-01 to T2-08 in Table S3 of this file. Missing markers and version flags are reported as published.

## Table S1. Codebook of structural periods, missing-value markers and version flags

| Code | Dimension | Period or meaning | Notes |
|---|---|---|---|
| (a) | Regulation | 1974 to 1980 | Mixed predecessor regulations, no single reporting threshold. |
| (b) | Regulation | 1981 to 1985 | NADOR 1980. Only major injuries on the prescribed list reportable. Calendar years. |
| (c) | Regulation | 1986/87 to 1995/96 | RIDDOR 1985. Plan years from 1 April to 31 March. Over-3-day reporting introduced and major list extended. |
| (d) | Regulation | 1996/97 to 2011/12 | RIDDOR 1995. Major list revised. Railway public deaths included in Table 2 from 1996/97. |
| (e) | Regulation | 2012/13 | RIDDOR 2012. Non-fatal threshold changed from over 3 days to over 7 days. Rail and marine non-fatal injuries excluded (Notes 2 and 3). |
| (f) | Regulation | 2013/14 | Mixed year. RIDDOR 2012 to 30 September 2013 and RIDDOR 2013 from 1 October 2013. |
| (g) | Regulation | 2014/15 to 2025/26 | RIDDOR 2013. Major renamed specified and list revised. Railway suicides removed from Table 2. CQC-registered settings excluded from 2015/16 (Note 21). ONR-regulated workplaces excluded from 2024/25 (Note 4). 2024/25 revised (r) and 2025/26 provisional (p). |
| (h) | Industry classification | 1974 to 1980 | Classification as reported under the predecessor regulations. |
| (i) | Industry classification | 1981 to 1990/91 | SIC 1980. |
| (j) | Industry classification | 1991/92 to 2000/01 | SIC 1992. |
| (k) | Industry classification | 2001/02 to 2003/04 | Counts on SIC 2007 and rates on SIC 1992 (mixed classification). No (k) segment in Table 2. |
| (l) | Industry classification | 2004/05 to 2025/26 | SIC 2007 for counts and rates. |
| (m) | Denominator | 1974 to 1980 | No employment denominator and no published rate. |
| (n) | Denominator | 1981 to 2003/04 | Workforce Jobs. |
| (o) | Denominator | 2004/05 to 2025/26 | Annual Population Survey. |
| [x] | Missing marker | Not available | No value or no suitable employment estimate. |
| [u] | Missing marker | Unreliable | Self-employed rate not published because of severe under-reporting. |
| [z] | Missing marker | Not applicable | No applicable employment estimate. |
| r | Version flag | Revised | 2024/25 is a revised value. |
| p | Version flag | Provisional | 2025/26 is a provisional value with finalisation planned for 2027 (Note 1). |
| blank | Missing | Blank cell | Recorded as missing and not imputed. |

## Table S2. Harmonised derived panels and data dictionary (18 CSV panels)

| Panel file | Rows | Columns, n | Content |
|---|---:|---:|---|
| annual_table1_fatal.csv | 52 | 13 | Annual Table 1 panel, 1974 to 2025/26. Workers, employees and self-employed fatal counts and rates plus the three structural codes and the version flag. |
| annual_table2_public.csv | 45 | 15 | Annual Table 2 panel, 1981 to 2025/26. Public fatal total, eight industry columns and non-service total. |
| annual_table3_nonfatal.csv | 52 | 19 | Annual Table 3 panel, 1974 to 2025/26. Employee and self-employed blocks, major or specified, over-3-day and over-7-day components, published rates, combined total. |
| comparability_intervals.csv | 18 | 10 | Comparability intervals. Ten intervals for Tables 1 and 3 (I01 to I10) and eight for Table 2 (I11 to I18), with start and end years, year counts and code triplet. |
| industry_closure_reconciliation.csv | 246 | 8 | Closure reconciliation, 246 year by measure rows. Industry sum, reported total, Missing Industry value, difference and closure_ok flag. |
| transition_panel.csv | 51 | 19 | Adjacent-year transitions, 1974 to 1981 through to 2024/25 to 2025/26. Code-change flags and percentage changes for nine measures. |
| break_episode_panel.csv | 15 | 18 | Fifteen break episodes with dimensions changed, code transition, break class, documented basis and ten adjacent-year percentage changes. |
| industry_shares_table1.csv | 314 | 7 | Table 1 industry shares by year and industry group, fatal worker and employee counts and rates and shares. |
| industry_shares_table2.csv | 360 | 4 | Table 2 industry shares by year and industry group, public fatal counts and share. |
| industry_shares_table3.csv | 307 | 5 | Table 3 industry shares by year and industry group, employee non-fatal counts, rates and share. |
| shift_share_summary_panel.csv | 4 | 18 | Shift-share summary for four windows W1 to W4 with derived employment, derived rates, components and within and between shares. |
| shift_share_industry_panel.csv | 24 | 17 | Shift-share industry detail, four windows by six industry groups, employment shares and component contributions. |
| external_lfs_annual_panel.csv | 26 | 18 | LFS annual comparison 2000/01 to 2025/26, LFS estimates and confidence intervals and five ratio and coverage indicator columns. |
| external_lfs_industry_panel.csv | 7 | 12 | LFS industry comparison, 2023/24 to 2025/26 three-year averages for six SIC groups and all industries. |
| counterfactual_bounds_panel.csv | 11 | 12 | Eleven counterfactual and comparison scenarios CF-01 to CF-11 with ratio, counterfactual value, observed value, changes and residual. |
| rate_vs_count_panel.csv | 8 | 10 | Direction comparison of counts and rates across eight comparability intervals with more than one year. |
| trend_sensitivity_panel.csv | 26 | 9 | Descriptive log-linear trend slopes, 26 rows covering main windows and sensitivity exclusions. |
| robustness_summary_panel.csv | 9 | 4 | Nine pre-specified sensitivity checks S1 to S9 with direction consistency, note and summary JSON. |

## Table S3. Homogeneous comparability intervals for Tables 1 and 3 (S01 to S10) and Table 2 (T2-01 to T2-08)

| Label | CSV interval_id | Applies to | Start | End | Years, n | Regulation | Classification | Denominator | Note |
|---|---|---|---|---|---:|---|---|---|---|
| S01 | I01 | Table1 and Table3 | 1974 | 1980 | 7 | (a) | (h) | (m) | Mixed regulations. No employment denominator or rate. Table 1 has employee fatal counts only and Table 3 has total only without major components. |
| S02 | I02 | Table1 and Table3 | 1981 | 1985 | 5 | (b) | (i) | (n) | NADOR 1980. Major injuries only. Rates from 1981 on the Workforce Jobs denominator. Calendar years. |
| S03 | I03 | Table1 and Table3 | 1986/87 | 1990/91 | 5 | (c) | (i) | (n) | RIDDOR 1985. Plan years. Over-3-day reporting from 1986/87 and major list extended. SIC 1980. |
| S04 | I04 | Table1 and Table3 | 1991/92 | 1995/96 | 5 | (c) | (j) | (n) | RIDDOR 1985. SIC 1992 from 1991/92. |
| S05 | I05 | Table1 and Table3 | 1996/97 | 2000/01 | 5 | (d) | (j) | (n) | RIDDOR 1995. Railway public deaths included in Table 2 from 1996/97. Major list revised. |
| S06 | I06 | Table1 and Table3 | 2001/02 | 2003/04 | 3 | (d) | (k) | (n) | RIDDOR 1995. Background Table B (k): counts on SIC 2007 and rates on SIC 1992 for 2001/02 to 2003/04. |
| S07 | I07 | Table1 and Table3 | 2004/05 | 2011/12 | 8 | (d) | (l) | (o) | RIDDOR 1995. SIC 2007 and Annual Population Survey denominator from 2004/05. Table 1 and Table 3 industry rates from 1981. |
| S08 | I08 | Table1 and Table3 | 2012/13 | 2012/13 | 1 | (e) | (l) | (o) | RIDDOR 2012 single year. Non-fatal threshold over 7 days. Rail and marine non-fatal injuries excluded from 2012/13 (Notes 2 and 3). |
| S09 | I09 | Table1 and Table3 | 2013/14 | 2013/14 | 1 | (f) | (l) | (o) | Mixed RIDDOR 2012 and RIDDOR 2013 year. Switch on 1 October 2013. |
| S10 | I10 | Table1 and Table3 | 2014/15 | 2025/26 | 12 | (g) | (l) | (o) | RIDDOR 2013. Major renamed specified. Railway suicides removed from 2014/15. CQC-registered settings excluded from 2015/16. ONR-regulated workplaces excluded from 2024/25. 2024/25 revised and 2025/26 provisional. |
| T2-01 | I11 | Table2 | 1981 | 1985 | 5 | (b) | (i) | NA | NADOR 1980. Public fatal injuries. SIC 1980. |
| T2-02 | I12 | Table2 | 1986/87 | 1990/91 | 5 | (c) | (i) | NA | RIDDOR 1985. Public fatal injuries. SIC 1980. |
| T2-03 | I13 | Table2 | 1991/92 | 1995/96 | 5 | (c) | (j) | NA | RIDDOR 1985. Public fatal injuries. SIC 1992. |
| T2-04 | I14 | Table2 | 1996/97 | 2000/01 | 5 | (d) | (j) | NA | RIDDOR 1995. Public fatal injuries. Railway public deaths included from 1996/97. |
| T2-05 | I15 | Table2 | 2001/02 | 2011/12 | 11 | (d) | (l) | NA | RIDDOR 1995. Public fatal injuries. SIC 2007. Table 2 has no (k) segment. |
| T2-06 | I16 | Table2 | 2012/13 | 2012/13 | 1 | (e) | (l) | NA | RIDDOR 2012 single year. Public fatal injuries. |
| T2-07 | I17 | Table2 | 2013/14 | 2013/14 | 1 | (f) | (l) | NA | Mixed RIDDOR 2012 and RIDDOR 2013 year. Public fatal injuries. |
| T2-08 | I18 | Table2 | 2014/15 | 2025/26 | 12 | (g) | (l) | NA | RIDDOR 2013. Public fatal injuries. Railway suicides removed from 2014/15. CQC-registered settings excluded from 2015/16 (Note 21). ONR-regulated workplaces excluded from 2024/25 (Note 4). |

Note. S01 to S10 are the maximal runs of identical regulation, classification and denominator codes in Tables 1 and 3, formed from the union of the three change points, and cover all 52 years. T2-01 to T2-08 are the maximal runs of identical regulation and classification codes in Table 2 and cover all 45 years.

## Table S4. The 15 break episodes: codes, dimensions and documented basis

| Episode year | Year from | Dimensions changed | Code transition | Break class | Documented basis (Notes and Background information) |
|---|---|---|---|---|---|
| 1981 | 1980 | regulation to SIC to denominator | (a)(h)(m) to (b)(i)(n) | definition_plus_classification_plus_denominator | Background Table A (a) to (b), NADOR 1980 implemented. Only major injuries on the prescribed list reportable in 1981 to 1985. Calendar years. Table B (h) to (i) SIC 1980. Table D (m) to (n), rates available with Workforce Jobs denominator. |
| 1986/87 | 1985 | regulation | (b)(i)(n) to (c)(i)(n) | definition_change_major | Background Table A (b) to (c), RIDDOR 1985 implemented. Plan years. Over-3-day reporting introduced and major list extended. |
| 1991/92 | 1990/91 | SIC | (c)(i)(n) to (c)(j)(n) | classification_only | Background Table B (i) to (j), industry classification changed from SIC 1980 to SIC 1992. |
| 1996/97 | 1995/96 | regulation | (c)(j)(n) to (d)(j)(n) | definition_plus_public_scope_change | Background Table A (c) to (d), RIDDOR 1995 implemented. Major list revised. Public table includes railway public deaths (including suicides and trespass) from 1996/97. |
| 2001/02 | 2000/01 | SIC | (d)(j)(n) to (d)(k)(n) | classification_only | Background Table B (j) to (k), 2001/02 to 2003/04 counts on SIC 2007 and rates on SIC 1992 (mixed classification). |
| 2004/05 | 2003/04 | SIC to denominator | (d)(k)(n) to (d)(l)(o) | classification_plus_denominator | Background Table B (k) to (l), counts and rates on SIC 2007. Table D (n) to (o), rate denominator changed from Workforce Jobs to Annual Population Survey. |
| 2012/13 | 2011/12 | regulation | (d)(l)(o) to (e)(l)(o) | definition_change_multi_rule | Background Table A (d) to (e), RIDDOR 2012 implemented. Threshold changed from over 3 days to over 7 days. Notes 2 and 3 state rail and marine non-fatal injuries excluded from 2012/13. |
| 2013/14 | 2012/13 | regulation | (e)(l)(o) to (f)(l)(o) | mixed_regulation_year | Background Table A (f), mixed year. RIDDOR 2012 from April to September 2013 and RIDDOR 2013 from 1 October 2013. |
| 2014/15 | 2013/14 | regulation | (f)(l)(o) to (g)(l)(o) | definition_change_plus_public_scope_change | Background Table A (f) to (g), first full RIDDOR 2013 year. Major renamed specified and specified list revised. Reporting of railway suicides removed. |
| 2015/16 | 2014/15 | within-code documented scope change | (g)(l)(o) to (g)(l)(o) | documented_scope_exclusion | Notes 21 and c. Deaths of patients and service users in CQC-registered settings in England excluded from the public table from 2015/16. |
| 2019/20 | 2018/19 | within-code note | (g)(l)(o) to (g)(l)(o) | pandemic_shock | Note 19. Year mainly before the pandemic but early 2020 disturbance may contribute to change. |
| 2020/21 | 2019/20 | within-code note | (g)(l)(o) to (g)(l)(o) | pandemic_shock | Notes 19 and 20. Largest pandemic effect. Rate denominator includes temporarily absent workers. |
| 2021/22 | 2020/21 | within-code note | (g)(l)(o) to (g)(l)(o) | pandemic_shock | Notes 19 and 20. Pandemic effect smaller than in 2020/21. |
| 2024/25 | 2023/24 | within-code documented scope change | (g)(l)(o) to (g)(l)(o) | documented_scope_exclusion_plus_revision | Note 1: 2024/25 is revised (r). Note 4: employees of ONR-regulated workplaces excluded from 2024/25, previously fewer than 100 reports per year. |
| 2025/26 | 2024/25 | within-code note | (g)(l)(o) to (g)(l)(o) | provisional_year | Note 1: 2025/26 is provisional (p), finalisation in 2027. |

## Table S5. Adjacent-year percentage changes at the 15 break episodes

| Episode | From | Fatal workers (%) | Fatal employees (%) | Fatal rate workers (%) | Public total (%) | Public services (%) | Public non-services (%) | Non-fatal total (%) | Non-fatal major (%) | Non-fatal over-component (%) | Non-fatal rate (%) | Version flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1981 | 1980 | NA | 0.23 | NA | NA | NA | NA | -95.14 | NA | NA | NA | NA |
| 1986/87 | 1985 | -13.59 | -11.25 | -15.0 | -42.14 | -60.91 | 0.0 | 1263.99 | 57.08 | NA | 1265.08 | NA |
| 1991/92 | 1990/91 | -15.01 | -14.16 | -11.76 | -24.46 | -16.67 | -51.61 | -5.87 | -11.56 | -5.16 | -3.19 | NA |
| 1996/97 | 1995/96 | 11.24 | -0.96 | 0.0 | 326.74 | 368.0 | 45.45 | 5.5 | 68.78 | -2.52 | 3.36 | NA |
| 2001/02 | 2000/01 | -14.04 | -3.29 | -18.18 | -11.49 | -10.85 | -25.0 | -2.45 | 1.77 | -3.32 | -4.02 | NA |
| 2004/05 | 2003/04 | -5.51 | 2.38 | -2.5 | -1.07 | -0.84 | -6.25 | -5.86 | -0.78 | -7.05 | -3.32 | NA |
| 2012/13 | 2011/12 | -12.28 | -13.16 | -13.79 | -2.58 | -4.33 | 70.0 | -28.87 | -9.89 | -33.57 | -29.12 | NA |
| 2013/14 | 2012/13 | -9.33 | -7.07 | -10.0 | -29.88 | -29.4 | -41.18 | -2.05 | -5.46 | -0.9 | -3.5 | NA |
| 2014/15 | 2013/14 | 4.41 | 5.43 | 2.22 | -56.36 | -60.5 | 60.0 | -2.1 | -4.12 | -1.45 | -3.63 | NA |
| 2015/16 | 2014/15 | 3.52 | 11.34 | 2.17 | -5.51 | 4.5 | -75.0 | -5.12 | -0.65 | -6.52 | -6.85 | NA |
| 2019/20 | 2018/19 | -24.16 | -27.36 | -26.09 | -3.64 | 2.11 | -40.0 | -5.43 | -3.15 | -6.22 | -6.3 | NA |
| 2020/21 | 2019/20 | 28.32 | 15.58 | 29.41 | -40.57 | -49.48 | 55.56 | -21.84 | -18.26 | -23.12 | -22.27 | NA |
| 2021/22 | 2020/21 | -15.17 | -6.74 | -13.64 | 39.68 | 53.06 | -7.14 | 21.96 | 22.92 | 21.6 | 21.62 | NA |
| 2024/25 | 2023/24 | -7.25 | -10.23 | -9.52 | 11.63 | 10.39 | 22.22 | -3.97 | 1.41 | -6.13 | -4.09 | r |
| 2025/26 | 2024/25 | -1.56 | 8.86 | -2.63 | 8.33 | 7.06 | 18.18 | -2.72 | -6.63 | -1.03 | -3.79 | p |

Note. Percentage changes are (later minus earlier) divided by earlier multiplied by 100, computed on unrounded values and rounded to two decimal places. NA marks a series that did not exist or a component not published in that year. The over-component column refers to over-3-day from 1986/87 to 2011/12 and over-7-day from 2012/13.

## Table S6. Nine pre-specified sensitivity checks (S1 to S9)

| Check | Definition | Result | Direction |
|---|---|---|---|
| S1 | Pandemic exclusion: remove 2020/21 and 2021/22. | Slopes for 2014/15 to 2025/26 changed from -2.28% to -2.81% for non-fatal injuries, -3.11% to -3.89% for the non-fatal rate, -2.68% to -2.95% for public deaths, -1.01% to -0.96% for fatal workers (R2 0.198 to 0.213, n 12 to 10) and -1.72% to -1.69% for the fatal rate (R2 0.385 to 0.401). Full 1981 to 2025/26 fatal rate slope -4.45% (R2 0.956) and -4.61% (R2 0.962). Non-fatal change -13.67% for 2014/15 to 2019/20 and -11.05% for 2019/20 to 2025/26. Same sign throughout. | yes |
| S2 | Exclude revised and provisional years: end window at 2023/24. | At 2023/24: -17.79% non-fatal injuries, -24.66% non-fatal rate, -2.82% fatal workers, -8.70% fatal rate and -32.28% public deaths, against -23.21%, -30.48%, -11.27%, -19.57% and -18.11% over the full window. Same direction throughout. | yes |
| S3 | Endpoint smoothing: two-year average endpoints instead of single-year endpoints. | 29 comparisons across eight multi-year intervals and four series, 27 had the same sign. The two disagreements were in S05 for fatal workers (+1.74% single-year against -8.73% two-year average) and fatal rate (0.0% against -9.52%). | partial |
| S4 | Counts versus rates: direction of counts and published rates within each interval. | Fatal series: agreed in 5 intervals, disagreed in 0, flat against a changed count in 2 (S03 and S05, one-decimal rounding before 2004/05), no rate in S01. Non-fatal series: agreed in 5, disagreed in 2 (S03 +0.56% against -5.12%, S05 +4.11% against -8.62%), no rate in S01. In S07 and S10 (2004/05 onwards) counts and rates agreed for both series. | partial |
| S5 | Exclude 1974 to 1980 from the fatal employee trend. | Fatal employee slope -4.21% per year from 1974 to 2025/26 and -4.20% per year from 1981 to 2025/26. | yes |
| S6 | Counterfactual bounds for rule-related breaks (Table S7). | 2012/13 threshold: counterfactual 2011/12 totals 80,931.3 to 92,933.3 imply predicted falls of 16.50% to 27.28% against the observed -28.87%, residuals -2.18% to -14.81% (CF-01 to CF-04). Other mechanism bounds reported in CF-05 to CF-11. | yes |
| S7 | External comparison with the Labour Force Survey (Table S8). | Upper coverage indicator averaged 47.4% in 2000/01 to 2011/12 (over-3-day era) and 46.2% in 2012/13 to 2025/26 (over-7-day era). In 2025/26 the upper indicator was 40.2%, the lower indicator 28.5% and the combined indicator 41.4%. | yes |
| S8 | Shift-share decomposition of the published rate change. | Non-fatal W1 (2004/05 to 2011/12) 94.27% within-industry and 7.95% composition. Non-fatal W2 (2014/15 to 2025/26) 93.88% within-industry and 7.23% composition. Fatal W3 (2004/05 to 2011/12) 90.12% within-industry. Fatal W4 (2014/15 to 2025/26) rests on 16 fewer deaths, 44.50% within-industry and 58.68% composition, shown for completeness and not interpreted. | yes |
| S9 | Public railway comparator: services and non-services across railway periods. | Service share of public deaths averaged 72.1% in 1981 to 1995/96, 96.1% in 1996/97 to 2013/14 and 87.9% in 2014/15 to 2025/26. Non-service public deaths were 16 in 1996/97, 10 in 2013/14 (-37.5%), 16 in 2014/15 and 13 in 2025/26 (-18.75%). | yes |

Note. Seven checks (S1, S2, S5, S6, S7, S8 and S9) met the direction criterion (yes) and two (S3 and S4) were partial. For the S10 interval (2014/15 to 2025/26), fatal workers fell 11.27% in total (-1.01% per year, R2 0.198), the fatal worker rate fell 19.57% (-1.72% per year, R2 0.385), non-fatal employee injuries fell 23.21% (-2.28% per year, R2 0.578) and the non-fatal employee rate fell 30.48% (-3.11% per year, R2 0.714).

## Table S7. Counterfactual bounds and mechanism decompositions (CF-01 to CF-11)

| Scenario | Break year | Mechanism | Variant | Input ratio | Counterfactual value | Observed baseline value | Predicted or compared change (%) | Observed change (%) | Residual (%) | Basis | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CF-01 | 2012/13 | nonfatal_over3_to_over7_threshold | LFS ratio min | 0.6596 | 80931.3 | 79166 | -27.28 | -28.87 | -2.18 | counterfactual 2011/12 total = major 22,094 + LFS over7/over3 ratio × over-3-day 89,205 | residual = observed 2012/13 relative to counterfactual |
| CF-02 | 2012/13 | nonfatal_over3_to_over7_threshold | LFS ratio median | 0.7452 | 88570.1 | 79166 | -20.42 | -28.87 | -10.62 | counterfactual 2011/12 total = major 22,094 + LFS over7/over3 ratio × over-3-day 89,205 | residual = observed 2012/13 relative to counterfactual |
| CF-03 | 2012/13 | nonfatal_over3_to_over7_threshold | LFS ratio max | 0.7941 | 92933.3 | 79166 | -16.5 | -28.87 | -14.81 | counterfactual 2011/12 total = major 22,094 + LFS over7/over3 ratio × over-3-day 89,205 | residual = observed 2012/13 relative to counterfactual |
| CF-04 | 2012/13 | nonfatal_over3_to_over7_threshold | LFS ratio 2023/24-2025/26 average | 0.6915 | 83780.0 | 79166 | -24.73 | -28.87 | -5.51 | counterfactual 2011/12 total = major 22,094 + LFS over7/over3 ratio × over-3-day 89,205 | residual = observed 2012/13 relative to counterfactual |
| CF-05 | 1996/97 | major_injury_list_expansion | major share hold at 1995/96 level | 0.1126 | 17480.0 | 27964 | 5.5 | 68.78 | 59.98 | expected major = 1995/96 major share × 1996/97 total | excess major = observed minus expected |
| CF-06 | 1986/87 | over3day_introduction | new over-3-day component share of increase | 0.9548 | 159011 | 179706 | 1263.99 | 1263.99 | 0.0 | new over-3-day component 159,011 as share of total increase 166,531 | major component increase 7,520 = 4.52% of increase |
| CF-07 | 1981 | NADOR_major_only_basis | major-only share after 1981 break | 0.0486 | 12316 | 12316 | -95.14 | -95.14 | 0.0 | From 1981 only major injuries on the prescribed list were reportable. The 1981 total of 12,316 equalled the major count of 12,316. | The 1980 total of 253,266 was on the wider basis. |
| CF-08 | 1996/97 | public_railway_inclusion | services share of public increase | 0.9822 | 276.0 | 281.0 | 326.74 | 368.0 | 45.45 | Public table includes railway public deaths (including suicides and trespass) from 1996/97. | Services 75 to 351, non-services 11 to 16. |
| CF-09 | 2014/15 | public_railway_suicide_removal | services share of public decline | 1.0366 | -170.0 | -164.0 | -56.36 | -60.5 | 60.0 | Background Table A (g): RIDDOR 2013 removed the requirement to report railway suicides. | Services 281 to 111, non-services 10 to 16. |
| CF-10 | 2024/25 | ONR_workplace_exclusion | upper bound on ONR share of decline | 0.0403 | 100.0 | 2479 | -3.97 | 0.16 | 4.03 | Note 4: ONR-regulated workplaces excluded from 2024/25, previously fewer than 100 reports per year. | Even at an upper bound of 100 reports, the share of the 2023/24 to 2024/25 fall remains small. |
| CF-11 | 2025/26 | fatal_mixed_base | employees 1974 to employees 2025/26 vs mixed base | 0.0 | 651 | 86 | -74.55 | -86.79 | -80.65 | No workers column in 1974 to 1980. 651 is employees only whereas 126 in 2025/26 is workers. | Employee-basis change 1974 to 2025/26 and worker-basis change 1981 to 2025/26 are reported separately. |

## Table S8. External comparison with the Labour Force Survey by industry, 2023/24 to 2025/26 averages

| SIC group | Industry group | RIDDOR average employees | RIDDOR share (%) | LFS all-injury (000s) | LFS share (%) | LFS over-7-day low (000s) | LFS over-7-day high (000s) | Ratio to LFS all-injury (%) | Ratio to LFS over-7-day lower (%) | Ratio to LFS over-7-day upper (%) | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | agriculture_forestry_fishing | 713.0 | 1.18 | 9.0 | 1.5 | NA | NA | 7.9 | NA | NA | Agriculture, forestry and fishing. |
| C | manufacturing | 9271.3 | 15.4 | 58.0 | 9.4 | 13.0 | NA | 16.0 | 71.3 | NA | Manufacturing. |
| F | construction | 3829.3 | 6.36 | 48.0 | 7.8 | 12.0 | NA | 8.0 | 31.9 | NA | Construction. |
| G-U | service_industries | 44228.7 | 73.45 | 474.0 | 76.9 | 69.0 | 94.0 | 9.3 | 47.1 | 64.1 | Services (Table 3 publishes only sections G, H, O, P, Q. Other sections [U1]). |
| B | mining_quarrying | 95.3 | 0.16 | NA | NA | NA | NA | NA | NA | NA | Mining and quarrying (LFS section [U1]). |
| D-E | gas_electricity_water | 2075.3 | 3.45 | NA | NA | NA | NA | NA | NA | NA | Electricity, gas and water supply, sewerage, waste and recycling (LFS section [U1]). |
| All | all_industries | 60213.0 | 100.0 | 616.0 | 100.0 | 119.0 | NA | 9.8 | 50.6 | 52.1 | RIDDOR is the 2023/24 to 2025/26 employee non-fatal annual average. Including a self-employed average of 1,776 gives 61,989. |

Note. NA marks an estimate not published because of small sample ([U1]) or not applicable. The LFS services over-7-day estimate is 69.0 thousand from five published sections as a lower bound and 94.0 thousand as a residual upper bound. The LFS all-injury estimate for all industries is 616.0 thousand (95% confidence interval 577 to 655).

## Table S9. Descriptive log-linear trend slopes, residuals of the trend panel and the S1 recomputation

| Seq | Series | Window | Label | Years, n | Excluded years | Slope (% per year) | R2 | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | fatal_workers_1981 | 1981-2025/26 | fatal_workers 1981-2025/26 all | 45 | NA | -3.54 | 0.929 | Main window. |
| 2 | fatal_workers_1981 | 1981-2025/26 | fatal_workers 1981-2025/26 excl pandemic | 43 | ('2020/21', '2021/22') | -3.68 | 0.934 | Excludes 2020/21 and 2021/22. |
| 3 | fatal_workers_1981 | 1981-2023/24 | fatal_workers 1981-2025/26 excl 2024/25 and 2025/26 | 43 | ('2024/25', '2025/26') | -3.65 | 0.929 | Excludes 2024/25 and 2025/26. |
| 4 | fatal_workers_1981 | 1981-2025/26 | fatal_workers 1981-2025/26 excl 2000/01 | 44 | ('2000/01',) | -3.66 | 0.929 | Excludes the 2000/01 high value. |
| 5 | fatal_employees_1974 | 1974-2025/26 | fatal_employees 1974-2025/26 | 52 | NA | -4.21 | 0.957 | Includes 1974 to 1980. |
| 6 | fatal_employees_1981 | 1981-2025/26 | fatal_employees 1981-2025/26 | 45 | NA | -4.2 | 0.936 | Excludes 1974 to 1980. |
| 7 | fatal_employees_1981 | 1981-2025/26 | fatal_employees 1981-2025/26 excl pandemic | 43 | ('2020/21', '2021/22') | -4.34 | 0.938 |  |
| 8 | fatal_rate_1981 | 1981-2025/26 | fatal_rate 1981-2025/26 | 45 | NA | -4.45 | 0.956 | Published rate. |
| 9 | fatal_rate_1981 | 1981-2025/26 | fatal_rate 1981-2025/26 excl pandemic | 43 | ('2020/21', '2021/22') | -4.61 | 0.962 |  |
| 10 | fatal_rate_1981 | 1981-2023/24 | fatal_rate 1981-2025/26 excl 2024/25 and 2025/26 | 43 | ('2024/25', '2025/26') | -4.56 | 0.957 |  |
| 11 | fatal_workers_2014 | 2014/15-2025/26 | fatal_workers 2014/15-2025/26 | 12 | NA | -1.01 | 0.198 |  |
| 12 | fatal_rate_2014 | 2014/15-2025/26 | fatal_rate 2014/15-2025/26 | 12 | NA | -1.72 | 0.385 |  |
| 13 | public_1981 | 1981-2025/26 | public 1981-2025/26 | 45 | NA | 0.1 | 0.0 | Whole period across regulations and railway scope. |
| 14 | public_1996_2013 | 1996/97-2013/14 | public 1996/97-2013/14 | 18 | NA | -0.44 | 0.056 | Includes railway public deaths. |
| 15 | public_2014 | 2014/15-2025/26 | public 2014/15-2025/26 | 12 | NA | -2.68 | 0.243 | After RIDDOR 2013. |
| 16 | public_2014 | 2014/15-2025/26 | public 2014/15-2025/26 excl pandemic | 10 | ('2020/21', '2021/22') | -2.95 | 0.323 |  |
| 17 | public_2014 | 2014/15-2023/24 | public 2014/15-2023/24 | 10 | ('2024/25', '2025/26') | -5.24 | 0.559 |  |
| 18 | nonfatal_1986_2011 | 1986/87-2011/12 | nonfatal 1986/87-2011/12 | 26 | NA | -1.49 | 0.745 | over-3-day period. |
| 19 | nonfatal_2012 | 2012/13-2025/26 | nonfatal 2012/13-2025/26 | 14 | NA | -2.45 | 0.711 | over-7-day period. |
| 20 | nonfatal_2014 | 2014/15-2025/26 | nonfatal 2014/15-2025/26 | 12 | NA | -2.28 | 0.578 | RIDDOR 2013 period. |
| 21 | nonfatal_2014 | 2014/15-2025/26 | nonfatal 2014/15-2025/26 excl pandemic | 10 | ('2020/21', '2021/22') | -2.81 | 0.955 |  |
| 22 | nonfatal_2014 | 2014/15-2023/24 | nonfatal 2014/15-2023/24 | 10 | ('2024/25', '2025/26') | -2.66 | 0.534 |  |
| 23 | nonfatal_rate_1986_2011 | 1986/87-2011/12 | nonfatal_rate 1986/87-2011/12 | 26 | NA | -2.39 | 0.955 |  |
| 24 | nonfatal_rate_2014 | 2014/15-2025/26 | nonfatal_rate 2014/15-2025/26 | 12 | NA | -3.11 | 0.714 |  |
| 25 | nonfatal_rate_2014 | 2014/15-2025/26 | nonfatal_rate 2014/15-2025/26 excl pandemic | 10 | ('2020/21', '2021/22') | -3.89 | 0.967 |  |
| 26 | nonfatal_rate_2014 | 2014/15-2023/24 | nonfatal_rate 2014/15-2023/24 | 10 | ('2024/25', '2025/26') | -3.56 | 0.672 |  |
| 27 | fatal_workers_2014 | 2014/15-2025/26 | fatal_workers 2014/15-2025/26 excl pandemic, original annual index | 10 | ('2020/21', '2021/22') | -0.96 | 0.213 | Stage 3 v0.2 recomputation. |
| 28 | fatal_rate_2014 | 2014/15-2025/26 | fatal_rate 2014/15-2025/26 excl pandemic, original annual index | 10 | ('2020/21', '2021/22') | -1.69 | 0.401 | Stage 3 v0.2 recomputation. |

Note. Slopes are descriptive log-linear regressions with the annual percent slope equal to exp(b) minus 1 multiplied by 100. No standard errors, confidence intervals or p values are reported. Rows 1 to 26 reproduce trend_sensitivity_panel.csv. Rows 27 and 28 add the stage 3 v0.2 recomputation for the 2014/15 to 2025/26 interval excluding 2020/21 and 2021/22 on the original annual index, which reports -0.96% (R2 0.213) for fatal workers and -1.69% (R2 0.401) for the fatal worker rate.

## Table S10. Literature search strategy, 28 December 2026

| Set | Query | Sources queried | Notes and closest records |
|---|---|---|---|
| 1 | RIDDOR reportable occupational injuries long-term trends Great Britain | openalex, crossref, semanticscholar, pubmed | Semantic Scholar rate-limited (not answered). Most relevant: Jabbour 2015 Occup Med (THOR physician-reported injuries), Waclawski 2013 Occup Med (RIDDOR disease reporting revision editorial), Chartres 2025 Public Health (HSE fatal injuries agriculture descriptive). |
| 2 | occupational injury reporting threshold change under-reporting RIDDOR | openalex, crossref, semanticscholar, pubmed | Semantic Scholar rate-limited. Most relevant: Waclawski 2013; Owczarczak-Garstecka 2019 Safety Science (RIDDOR-based dog bite analysis); Tulloch 2025 preprint (veterinary under-reporting capture-recapture). |
| 3 | reportable workplace injury statistics time series discontinuity reporting regulations | openalex, crossref, semanticscholar, pubmed | Most relevant: Ekimci Deniz, Toreyin & Akgun 2026 Scand J Work Environ Health (Turkey 2012 OHS Law interrupted time series on injury/disease reporting); van Ours 2019 Oxford Research Encyclopedia (workplace accidents economics); Johnson 2020 AER (OSHA shaming deterrence). |
| 4 | Health and Safety Executive RIDDOR reported injuries analysis 2012 change over 7 days | openalex, crossref | No peer-reviewed study of RIDHIST 1974-2025/26 series found. Related: Lofstedt 2011 independent review of HSE legislation; Owczarczak-Garstecka 2019. |
| 5 | occupational injury surveillance reporting systems data quality trends | openalex, crossref, pubmed | Most relevant: Lima & Garcia 2026 (Brazil SINAN work injury notifications completeness); Baker 1988 (US occupational illness/injury surveillance); Horan & Mallonee 2003 Epidemiologic Reviews (injury surveillance). |
| 6 | BMC Public Health occupational injuries surveillance reporting | openalex, crossref | Target-journal self-citation candidates: Yang, Branscum & Kincl 2022 BMC Public Health (OSH surveillance evaluation framework); Vargas-Garrido 2026 BMC Public Health (Chile occupational injuries formal/informal); Alvear-Vega et al. 2026 BMC Public Health (prolonged work absence after occupational injuries, Chile). |

Note. Searches were run with paper_search across OpenAlex, Crossref and PubMed, with Semantic Scholar attempted and rate-limited on two early queries. CNKI, Google Scholar, Scopus, Web of Science and Embase were not searched. The three closest works were read at the level of metadata and abstracts. Reference verification recorded six VERIFIED records and one CHECK record, the latter corrected to the full title, and retraction checks returned clear for all cited works.

Search gaps recorded at stage 1: Semantic Scholar rate-limited on 2 of 3 early queries. CNKI not searched for this English-topic candidate. Google Scholar, Scopus, Web of Science and Embase not queried. No full-text reading of the three closest works beyond metadata and abstracts. HSE annual RIDDOR statistical reports not read in full for the stage 1 search.

## Table S11. Frozen source files, results and verification artifacts

| File | Bytes | SHA-256 | Note |
|---|---|---|---|
| hse_ridhist.xlsx | 256597 | 39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0 | RIDHIST workbook, Contents sheet: Date published 19 November 2026; identical to stage 1 frozen copy |
| lfsinjind.xlsx | 837910 | 261dbaa7fdb7a3f1de924b92835d481ec4e20307e91e4529f22ef5b81a8fd1c2 | LFS self-reported workplace injury by industry (LFSINJIND), Cover_sheet: Date published 19 November 2026 |
| lfsinjsum.xlsx | 38005 | f1803a555f69d85c8c41d8434046940ba093e7afeb6f95da9e37592d8f6d5312 | LFS self-reported workplace injuries summary (LFSINJSUM), Cover_sheet: Date published 19 November 2026 |
| hse_lfs_tables_page_2026-12-28.html | 56784 | bb2af161280cacbc998a5bca9147dc6e731444379660bea2c8e1427fbee8c975 | HSE LFS tables index page snapshot used to locate LFSINJIND and LFSINJSUM |
| results_stage2.json | 88760 | d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea | Stage 2 result file. 78 build assertions and 157 independent verification checks, 0 failures. |
| stage2_ridhist_cache_manifest.json | 1974 | 7fdfb8d953825f1d7d83af4a083c2527f8d2c31decbfb3f7f42ac01720ee8471 | Cache manifest of the four frozen source files (total 1,189,296 bytes). |

Note. The RIDHIST workbook contains seven worksheets: Contents, Guidance, Notes, Background information, Table 1, Table 2 and Table 3. The Contents sheet records Date published 19 November 2026. The LFSINJSUM and LFSINJIND Cover_sheet also record Date published 19 November 2026. All files were accessed on 28 December 2026. The stage 2 build script recorded 78 assertions with 0 failures, the independent re-reader recorded 157 checks with 0 failures using zipfile and ElementTree without openpyxl, and the stage 2 number reconciliation recorded 162 checks with 0 failures and 2,811 number tokens with 0 unmatched.
