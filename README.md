# HSE RIDHIST long-run occupational injury series measurement audit, 1974-2025/26

Reproducible measurement audit of the Health and Safety Executive (HSE) RIDHIST tables, a series of reported work-related injuries in Great Britain from 1974 to 2025/26 whose reporting rules, industry classifications and employment denominators changed several times. The study is descriptive. It audits the published tables for coverage, code periods, arithmetic closure, break episodes, comparable intervals, counterfactual bounds, an external comparison with the Labour Force Survey and nine sensitivity checks, and does not estimate true injury incidence, policy effects or causal relationships.

## Repository contents

- `data/panels/`: 18 harmonised derived panels (CSV), covering the annual series, comparability intervals, closure reconciliation, break episodes, industry shares, shift-share components, Labour Force Survey comparison, counterfactual scenarios, counts versus rates, trend slopes and the robustness summary.
- `data/stage1/`: stage 1 feasibility and literature search records, source manifest and innovation assessment.
- `data/stage2/`: analysis plan, data dictionary, results JSON, independent verification JSON, number reconciliation, build metadata, cache manifest and stage 2 gate log.
- `data/source_snapshots/`: the frozen HSE RIDHIST workbook, the LFSINJSUM and LFSINJIND workbooks, the HSE LFS tables page snapshot and five HSE statistical guidance pages.
- `docs/`: Additional file 1 (codebook and panel dictionary, 11 tables), STROBE checklist v2, number traceability v2, the two Gate B adversarial review records and the stage 3 plan and revision records.
- `figures/`: three 600 dpi figures in PNG and TIFF, source CSVs, captions and figure source manifest.
- `gates/`: stage 3 input manifest, baseline verification, number reconciliation, additional file verification, figure verification, Gate B metadata, quality gate report and stage 2 verification.
- `scripts/`: stage 1, 2 and 3 analysis, verification, figure-generation and gate scripts.

## No manuscript copy

This repository contains no manuscript, abstract, cover letter, title page or preprint text. The manuscript is submitted through the journal peer-review system and is not deposited here. The submission is anonymised during review and the repository address appears on the separate title page.

## Data sources

- Health and Safety Executive. RIDHIST: historical statistics on reported injuries, 1974 to 2025/26 [dataset]. `https://www.hse.gov.uk/statistics/assets/docs/ridhist.xlsx`, published 19 November 2026, accessed 28 December 2026.
- Health and Safety Executive. LFSINJSUM and LFSINJIND: self-reported work-related injuries, Labour Force Survey tables [datasets]. `https://www.hse.gov.uk/statistics/assets/docs/lfsinjsum.xlsx` and `https://www.hse.gov.uk/statistics/assets/docs/lfsinjind.xlsx`, published 19 November 2026, accessed 28 December 2026.
- HSE non-fatal injuries at work statistical guidance page, updated 13 October 2026, accessed 28 December 2026.

All source files are public aggregate official statistics. Hashes and byte sizes are in `data/stage2/stage2_ridhist_cache_manifest.json` and in Table S11 of Additional file 1. No individual-level data are included.

## Interval labels

The manuscript and Figure 1 label the ten homogeneous intervals for Tables 1 and 3 as S01 to S10. In the derived panel `data/panels/comparability_intervals.csv` the same intervals carry the identifiers I01 to I10, and the eight Table 2 intervals carry I11 to I18 (labelled T2-01 to T2-08 in Additional file 1). The mapping is stated in Additional file 1, Table S3.

## Reproduce

Run the scripts in `scripts/stage1`, `scripts/stage2` and `scripts/stage3` in order. Stage 1 checks use `_cache/hse_ridhist.xlsx`. Stage 2 uses `stage2/build_stage2_ridhist.py` to rebuild the 18 panels and `results_stage2.json`, `stage2/verify_stage2_ridhist.py` for the independent OOXML re-read, and `stage2/reconcile_stage2_numbers.py` for number reconciliation. Stage 3 scripts rebuild the figures, the additional file and the manuscript reconciliation checks. Python 3 with openpyxl, numpy, matplotlib, Pillow and python-docx is required for the full pipeline. The scripts read the frozen source snapshots under `data/source_snapshots/` when placed in the expected `_cache` folders.

## Notes

- 2024/25 is a revised value and 2025/26 is provisional in the source workbook.
- The workbook Notes sheet records that employer reporting levels are estimated at around half and that comparisons between subsets rest on different reporting levels. The coverage indicators in this study describe coverage overlap and are not completeness, under-reporting or incidence estimates.
- The stage 2 build script recorded 78 assertions with 0 failures and the independent re-reader recorded 157 checks with 0 failures.
