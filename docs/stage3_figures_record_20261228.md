# 阶段3 Figure 1 至 3 图件制作与核验记录（HSE RIDHIST 报告工伤长序列测量审计）

> 日期：2026-12-28。候选：round-024 候选 2（英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计）。目标刊：BMC Public Health（首选，SCIE 收录，新锐 2026 医学 2 区，非 Top，IF 4.4，来源 `期刊登记表.md` 与阶段 1 `目标刊推荐.md` 2026-12-28 记录，官网与投稿门户 17:04 复测仍 HTTP 503）。阶段 3 目录：`论文流水线/阶段3-B-RIDDOR长序列测量审计/`。冻结阶段 2 结果：`阶段2-B-RIDDOR长序列测量审计/results_stage2.json`（88,760 字节，SHA-256 `d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea`）。

## 一、动作与产物

上一轮记录列出的下一步有两条，先复测 Springer Nature 投稿门户，仍 503 则推进本候选阶段 3。17:04 本地 HEAD 复测 submission.springernature.com、submission.nature.com、link.springer.com、www.springernature.com、jomtjournal.biomedcentral.com 与 bmcpublichealth.biomedcentral.com 六地址全部 HTTP 503，属延续中的外部服务故障，未重复推飞书、未投稿、未上锁。按既定下一步，为候选制作 Figure 1 至 3 的 600 dpi PNG 与 TIFF 图件、每图源数据 CSV、图注 `figure_captions.md` 与图源清单 `figure_sources.json`，并完成独立核验。阶段 1、阶段 2 文档与面板、`创新性评估.md` 与 `阶段3_推进计划_20261228.md` 此次未改，主稿 v0.1 留待下一轮。

1. 新建 `阶段3-B-RIDDOR长序列测量审计/figures/`，11 个文件如下。

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `Figure1_RIDDOR_long_series.png` | 1,503,216 | `f4245fbe6313d6c4f9cc29f19e1269d25135cc9e35246fcf9894d56aa0b4d503` |
| `Figure1_RIDDOR_long_series.tif` | 2,072,664 | `852d221a91fc543600b29f286c8fa5c4afdfe0272d472f7359aaa6065933947d` |
| `Figure1_source.csv` | 1,862 | `afdcce487294447976522c95ef2a50f4f638ad1273036e3939ef83012bb487cf` |
| `Figure2_LFS_coverage_counterfactual.png` | 806,772 | `340a39e0784f0cb1f541045355e15ebd569f42e7b5d241698284602244a86225` |
| `Figure2_LFS_coverage_counterfactual.tif` | 933,910 | `9d8d6fe2df8ef69de675bf2703a7e449d93ce5fd2570b90156c324b17a8e4fd1` |
| `Figure2_source.csv` | 3,055 | `a3be0da11ceb02854bdbb02df48d6e31f74e55537f1efaf14a669f8cb9742dde` |
| `Figure3_shiftshare_robustness.png` | 556,817 | `021b478456ebced5e7df74c64aca048e469c20426b0fdf97bf299cce59b34519` |
| `Figure3_shiftshare_robustness.tif` | 846,288 | `d78965390b9e8b452912f25c56a07a6b56720d2cb2bc81302ddc4daaa7838ebb` |
| `Figure3_source.csv` | 822 | `101a822dc1427f6969cc27f851ae6aeb4f7421b30a7f39800561253e0c913329` |
| `figure_captions.md` | 3,705 | `aebde383c8fd23b75cf883993a260be56c8cdefa99edaa602dc1ce6175391469` |
| `figure_sources.json` | 3,238 | `9421ad1f8bd983b702a4008865b66d843c3c90708c8dce35207acbf69008d4b8` |

2. 新建脚本 `_src/round024_ridhist/stage3/make_figures_ridhist.py`（29,177 字节，SHA-256 `80e291d27290c98cd4018a2b0f150d2928274b2a9fd8b88cb0853693d305214e`），从 `results_stage2.json` 与冻结面板读取数值，生成三图、三份源数据 CSV、图注与图源清单，脚本内置对阶段 2 面板与 headline 关键值的断言。
3. 新建独立核验脚本 `_src/round024_ridhist/stage3/verify_figures_ridhist.py`（12,985 字节，SHA-256 `2bb5727d4f1675a7039f1996223c6696b3244bfc5ce641c7e231cd1fa29f0702`），重读冻结面板、结果文件与三份源数据 CSV，逐项比对并检查图像元数据与哈希，产出 `_src/round024_ridhist/stage3/verify_figures_result.json`（14,570 字节，SHA-256 `a291f74fbc194d668941fb362a056ddd3e314f74092a4469a765812c45e72961`）。
4. 新建门禁运行脚本 `_src/round024_ridhist/stage3/run_figures_ridhist_gates.py`（3,969 字节，SHA-256 `98d37560e8037d62b9ca24060563c764728e39b62b25e8ee3abf66503df85fb2`），保存三份门禁日志与汇总 `figures_ridhist_gates_log.json`。
5. 图件规格：三图宽均为 4,016 像素即 170 mm，600 dpi，RGB，PNG 与 TIFF 同尺寸，TIFF 为 LZW 压缩。Figure 1 高 4,568 像素，Figure 2 高 1,819 像素，Figure 3 高 2,051 像素。

## 二、图件内容与数据来源

1. Figure 1（`Figure1_RIDDOR_long_series`）：三面板年度序列，共用横轴为 1974 至 2025/26 年 52 个报告年度。Panel A 为工作人员致命伤害，1974 至 1980 年取 `annual_table1_fatal.csv` 的 `fatal_employees`（651、620、586、524、499、492、440，虚线空心点），1981 至 2025/26 年取 `fatal_workers`（1981 年 495，2025/26 年 126），标注 1974 年 651 为雇员口径、1981 年 495 与 2025/26 年 126 为工作者口径且降幅 −74.55%。Panel B 为公众致命伤害，取自 `annual_table2_public.csv` 的 `total_public`（45 年，1995/96 年 86 到 1996/97 年 367，2013/14 年 291 到 2014/15 年 127），标注 1996/97 年纳入铁路死亡与 2014/15 年起取消铁路自杀报告且 2015/16 年起剔除 CQC 登记场所死亡。Panel C 为非致命伤害雇员总数对数轴，取自 `annual_table3_nonfatal.csv` 的 `employee_total`（1974 年 336,722，1981 年 12,316，1986/87 年 179,706，2012/13 年 79,166，2014/15 年 75,919，2025/26 年 58,298），标注 1981 年 −95.14%、1986/87 年 +1,263.99%、2012/13 年 −28.87% 与 2014/15 至 2025/26 年 −23.21%。浅灰底带为 `comparability_intervals.csv` 的 Table 1 与 Table 3 同质区间 I01 至 I10（Panel A 底部标号，Panel C 同款底带）与 Table 2 区间（Panel B）。纵向点线标出 1981、1986/87、1996/97、2012/13 与 2014/15 五个主要规则断点。
2. Figure 2（`Figure2_LFS_coverage_counterfactual`）：Panel A 为 `external_lfs_annual_panel.csv` 2000/01 至 2025/26 年 26 年的覆盖指标上下界（`coverage_indicator_lower_pct` 与 `coverage_indicator_upper_pct`），即 RIDDOR 报告非致命伤害相对 LFS 自报估计的百分比区间，上界均值 over-3-day 时期 47.4% 与 over-7-day 时期 46.2%，2025/26 年上界 40.2% 下界 28.5%，纵向虚线标出 2012/13 年阈值改变。Panel B 为 `counterfactual_bounds_panel.csv` 中 2012/13 年阈值改变的四个反事实情景 CF-01 至 CF-04，反事实 2011/12 年值 80,931.3、88,570.1、92,933.3 与 83,780.0，观测 2012/13 年值 79,166 以纵向虚线标出，每行标注预测变化与残差（−27.28% 对 −2.18%，−20.42% 对 −10.62%，−16.50% 对 −14.81%，−24.73% 对 −5.51%）。
3. Figure 3（`Figure3_shiftshare_robustness`）：Panel A 为 `shift_share_summary_panel.csv` 四个窗口 W1 至 W4 的行业内项、行业结构项与交互项份额，W1 为 Table 3 2004/05 至 2011/12（94.27% 与 7.95%），W2 为 Table 3 2014/15 至 2025/26（93.88% 与 7.23%），W3 为 Table 1 2004/05 至 2011/12（90.12% 与 6.46%），W4 为 Table 1 2014/15 至 2025/26（44.50% 与 58.68%），交互项为 100 减另两项。Panel B 为 `robustness_summary_panel.csv` 的 S1 至 S9 九项稳健性方向判定，7 项 yes（S1、S2、S5、S6、S7、S8、S9），2 项 partial（S3 端点符号 27/29 一致，S4 2004/05 后一致），yes 绿色条长 1.0，partial 橙色条长 0.58。
4. 图注 `figure_captions.md`：三条图注分别对应 Figure 1、2、3，数字全部取自与绘图相同的阶段 2 面板与结果文件，统一使用 Unicode 减号，无分号、无破折号、无省略号。

## 三、独立核验

`verify_figures_ridhist.py` 运行结果：139 项检查 0 失败，`verify_figures_result.json`（14,570 字节，SHA-256 `a291f74fbc194d668941fb362a056ddd3e314f74092a4469a765812c45e72961`）。

1. 文件与哈希：11 个图件文件存在且非空，`figure_sources.json` 登记三图 PNG 与 TIFF 的字节数、SHA-256、像素尺寸与 dpi，三图均 4,016 像素宽、600 dpi、RGB、TIFF LZW 压缩，源数据 CSV 的字节数与 SHA-256 与清单一致，`source_results_sha256` 等于 `results_stage2.json` 的冻结哈希 `d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea`，`captions_sha256` 与 `generated_script_sha256` 均与当前文件一致。
2. Figure 1 源数据：`Figure1_source.csv` 52 行年份与 `annual_table1_fatal.csv` 同序，19 个年度字段逐项与三张年度表比对无差异，关键值 651、495、126、367、127、12,316、179,706、79,166、58,298 与 203 逐项断言通过，10 个同质区间 I01 至 I10 边界核对通过（1980 年 I01、1981 年 I02、2012/13 年 I08、2014/15 年 I10 起）。
3. Figure 2 源数据：26 年 × 2 条边界共 52 行逐项等于 `external_lfs_annual_panel.csv` 对应列与定义标签，时期均值 47.4 与 46.2 与 `results_stage2.json` 的 `external_lfs.summary` 一致，16 行反事实指标逐项等于 `counterfactual_bounds_panel.csv`，四个反事实值排序后为 80,931.3、83,780.0、88,570.1 与 92,933.3，观测值唯一为 79,166，残差为 −14.81 至 −2.18。
4. Figure 3 源数据：4 行 shift-share 均与 `shift_share_summary_panel.csv` 一致且三项份额合计 100，W1 至 W4 的关键份额断言全部通过，9 行稳健性判定与 `robustness_summary_panel.csv` 一致，7 项 yes 与 2 项 partial 计数通过，S3 与 S4 为 partial。
5. 图注：31 个关键数字与词串与 1 个区间说明逐个命中，包括 651、495、126、367、127、12,316、179,706、79,166、80,931.3、92,933.3、47.4%、46.2%、40.2%、28.5%、−2.18%、−14.81%、94.27%、93.88%、58.68%、27 of 29 与 I01 to I10。

## 四、逐张目检与返修

三张 PNG 用 `read_image` 逐张目检，共四轮。首轮发现五处版式问题：Figure 1 Panel A 的区间标号 I01 至 I10 置于顶部时与 1974 年标注及图例重叠，Panel C 的 1981 年点 12,316 落于纵轴下限 16,000 之外被裁掉且注释未显示，Panel C 对数轴冒出 6×10⁵ 一类双套刻度标签。Figure 2 Panel B 纵轴标签伸入 Panel A 且横轴刻度 80,000 至 100,000 相互重叠，Panel A 的阈值改变文字与图例重叠。Figure 3 面板字母误写为 C 与 D，Panel A 右侧 between 标注与 Panel B 纵轴标签相碰，图例三项色块全为蓝色。第二轮修复：Figure 1 区间标号移至面板底部并给 I08 与 I09 两个单年区间错层（同时避免相互重叠），Panel C 纵轴下限降至 8,000 并关闭对数次刻度标签，1981 注释改为三行置于 1974 至 1980 年平台下方空白区。Figure 2 调整两栏宽度比与间距，Panel B 标签缩短为 CF-01 min ratio 等并改双行数值标签，横轴刻度减为 80,000、90,000、100,000 与 110,000，Panel A 时期均值改由图例虚线项说明，阈值文字移至图内下方空白。Figure 3 面板字母改回 A 与 B，Panel B 标签缩短，图例改为 Patch 句柄三色，W1 至 W3 的 between 窄条改为条右文字，W4 的 58.68% 置于条内。第三轮发现 Figure 1 Panel C 的 1981 注释两行跨过 1980 至 1981 年陡降线，改为三行短句置于左侧空白。第四轮逐张复核三图：无文字重叠、无裁切、无越界、无缺字，面板字母、图例、数据标签、刻度与坐标轴标题完整可读。

## 五、门禁结果

1. `figures/figure_captions.md`：writing_check 通过（3,099 字，引号 0 对，破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 / WARN 0（3,675 字），writing-gate PASS（AI 率 18.8，low，防御性 0，AI 腔 0，无阻断项与无警告项，3 处超长句提示）。日志：`writing_check_figure_captions_20261228.log`、`gate_text_figure_captions_20261228.log` 与 `writing_gate_figure_captions_20261228.log`，存 `_src/round024_ridhist/stage3/`，哈希记录在 `figures_ridhist_gates_log.json`。
2. 本记录文档同样经 writing_check、gate_text 与 writing-gate 三项门禁复核，结果记录在 `_src/round024_ridhist/stage3/figures_ridhist_gates_log.json` 与对应 `*_record_figures_20261228.log` 日志。
3. 此次未改 `Manuscript_draft_v0.1` 相关文件（本候选尚无主稿）、阶段 1 八份文件、阶段 2 五份文档与 18 个面板、`results_stage2.json`、`verify_stage2_result.json`、`build_meta.json`、`stage3_input_manifest.json`、`创新性评估.md`、`阶段3_推进计划_20261228.md`、`stage3_baseline_verification.json`、`stage3_gates_log.json`、Fire Technology v0.5 与 JOMT v3 稿件与投稿包与填报信息表与公开仓库、其他候选目录、投稿锁、投稿台账、看板、`PENDING.md`、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。

下一步：复测 Springer Nature 入口，恢复即按填报信息表提交 Fire Technology v0.5 或 JOMT v3。仍 503 则按 `阶段3_推进计划_20261228.md` 写主稿 v0.1（英文，BMC Public Health Research article 结构，结构式摘要不超过 350 词，嵌入三幅图与图注），随后写 STROBE 适配清单与做全量数字对账。
