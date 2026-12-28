# 阶段 3 v0.2 修订与全量回归记录（round-024 候选 2 · 英国 HSE RIDHIST 报告工伤长序列测量审计）

> 日期：2026-12-28 ｜ 目标刊：BMC Public Health ｜ 依据：`对抗自审_BMCPublicHealth_v1.md` 的 P1 十四项与采纳的 P2 各条 ｜ 未投稿、未上锁、未推飞书

## 一、Springer Nature 入口复测

- 18:00 左右本地 HEAD 复测 `submission.springernature.com`、`submission.nature.com`、`link.springer.com/journal/10694`、`bmcpublichealth.biomedcentral.com`，四地址均 HTTP 503（外部服务故障未缓解），Fire Technology v0.5 与 JOMT v3 均未提交。
- 两轮内未重复推送飞书阻塞提示，未多路径空转。

## 二、v0.2 修订内容（P1 十四项全部落实，P2 采纳项并入）

| 编号 | 处理 | 落点 |
|---|---|---|
| P1-1 | S1 段落分窗报告：2014/15 至 2025/26 剔除疫情年致命工作者斜率 -0.96%（R² 0.213, n=10）、致命率 -1.69%（R² 0.401, n=10），按原始年度索引复算，全期 1981 至 2025/26 致命率 -4.45%（R² 0.956）与 -4.61%（R² 0.962）单列。**更正**：对抗审 v1 裁决表中的临时值 -1.00%（R² 0.497）与冻结数据复算不符，v0.2 采用复算值 | Results S1 段 L119，Results 趋势段 L95，Methods L37 |
| P1-2 | 删除摘要、结果与结论中把 1981 至 2025/26 跨口径斜率置于 within constant definitions 的表述，改标为 reference only，within-definition 限定到 S01 至 S10 区间，结论改引 S10 值 | Abstract L5/L11，L95，Conclusions L269 |
| P1-3 | Methods 写明 LFS 时长比移植到 RIDDOR 的转移假设（假设 RIDDOR 报告伤害的 over-7/over-3 分布与 LFS 自报一致），Results 补观察成分比 59,256 / 89,205 = 0.664 与最小 LFS 比值 0.660，阈值可解释份额写为 57% 至 94%（预测降幅 16.50% 至 27.28%），Limitations 写偏倚方向 | L53，L107，L243，L263 |
| P1-4 | 删除 W4 行业份额句与 "substantive difference" 措辞，明写 W4 仅图示不解释、16 例死亡不足以分解，Figure 3 加 W4* 脚注与图注说明 | L55，L115，L225，Figure 3 |
| P1-5 | 摘要、结果（其他机制段）与结论把 651 至 86、495 至 126、651 至 126 明确标为 crude first-to-last comparisons，并配 S10 同口径值，删除 "commonly quoted" | L9，L109，L241，L269 |
| P1-6 | 参考文献按正文首现顺序重排为 1 至 13（旧 [2]→[1]、旧 [3]→[2]、旧 [1]→[3]、旧 [4]–[8] 不变），新增 [12] RECORD 与 [13] HSE 统计指导页，28 处引用与 13 条文献全部核对 | Background L17/L19，Methods L31/L61，Discussion L233/L235/L253，References L295–L307 |
| P1-7 | 18:00 左右实读 HSE 统计指导页 `https://www.hse.gov.uk/statistics/causinj/overview.htm`（2026-10-13 更新，快照 43,575 字节，SHA-256 `24a147ab943e7c60819e14b769d97266b4937c4db580a225a20284ae63408cc5` 存 `_src/round024_ridhist/stage3/hse_stats_nonfatal_overview.html`），引用其 "employer reporting ... estimated at around half" 与 "comparisons between subsets ... different reporting levels"，Discussion 明写本审计相对于发布方文档的六项增量，"To our knowledge" 改为限定检索库表述 | L21，L25，L233，L235，L265，[13] |
| P1-8 | Figure 1 图例与 Figure1_source.csv 的区间标号由 I01 至 I10 统一为 S01 至 S10，重绘 PNG/TIFF，图注与图源清单同步更新 | Figure 1，figures/ |
| P1-9 | Methods 补 LFS 每年同时询问 over-3-day 与 over-7-day、over-7-day 估计自 2003/04 起可得，比值窗为 2003/04 至 2025/26 | L49 |
| P1-10 | Methods 说明自雇非致命块无公布率、不用于断点与趋势分析，仅进入 Table 1 worker 合计、Table 3 闭合与 combined 覆盖指标，Results 补 2025/26 自雇 1,746 例（combined 60,044 的 2.9%）与三年均值 1,776.3 | L49，L103 |
| P1-11 | 统一 upper coverage indicator、lower coverage indicator 与 combined indicator 定义（LFS 基准为过去 12 个月工作的雇员与自雇者），明写 coverage overlap 指标而非 completeness、under-reporting 或 incidence 估计，摘要、Table 4 表头与表注、Discussion 与 Limitations 同步改写，删 "concrete benchmark for the completeness" | L9，L49，L101，L181–L183，L210，L220，L235，L253，L263 |
| P1-12 | Table 1 表注列全 S01 至 S10 起止与年数，Table 2 八段列全并注明 Table 2 无 (k) 段（2001/02 由 (j) 直接到 (l)），Results 补说明，同质区间改为按法规、分类、分母变化点的并集划分（P2-10） | L69，L140 |
| P1-13 | Methods 写明计算用未取整 LFS 比值、表中四位仅显示，补预测变化与残差公式，Table 4 表注同步 | L53，L210 |
| P1-14 | Methods 明文写回归未处理序列相关与结构断点，不报标准误、置信区间或 p 值，跨口径斜率仅描述参考，同口径判断看 S01 至 S10 区间内变化 | L37，L95 |
| P2-2 至 P2-8、P2-10 至 P2-27 | 采纳项全部并入：首尾比较标 crude、STROBE 与 RECORD 适用性说明（P2-4，新增 RECORD [12] 经 cite_verify/retraction_check 核实）、1985 至 1986/87 年制切换说明（P2-5）、摘要 2025/26 标 provisional（P2-6）、Missing Industry 行两列说明（P2-7）、删除 Table 2 表注重复 NA（P2-8）、四条 BMC Public Health 自引作用明写且新增 2 条非 BMC 文献使占比 4/13（P2-9）、摘要 Table 3 自雇 45 年（P2-11）、"attributable" 改 "accounted for"（P2-12）、LFS 就业者基准（P2-13）、文献补文章号与卷期页（P2-14）、Results 引 Figure 3 与 Methods 引 Additional file 1（P2-15）、51 与 44 个相邻变化（P2-16）、Figure 3 图注 S4 改为 S03 与 S05 不一致（P2-17）、LFS 置信区间下 2025/26 上覆盖指标 33.9% 至 49.4%（P2-18）、派生就业非就业估计（P2-19）、第四个缓存文件 LFS 页面快照 56,784 字节与哈希（P2-20）、Missing Industry 单例不影响零容差闭合（P2-21）、摘要 343 词（P2-22）、Ling 的重算率不成立与 STROBE S3/S4 不成立两条如实保留（P2-23、P2-24）、AI 声明如实披露（P2-25）、图 1 图例精简（P2-26） | 主稿各处 |

## 三、产物与校验

- 主稿 `Manuscript_draft_v0.2.md`：70,488 字节，SHA-256 `85ea26bcb0596f1c5c01302573199a5d7e1a8a78d57da7ed642df31bd3e097ae`，307 行（正文 305 行保持原行号 + 参考文献 13 条占 2 行增量），10,815 词，结构式摘要 343 词，6 关键词，13 条参考文献（1 至 13 首现顺序校验通过），4 表 3 图。v0.1 未改，备份 `_src/round024_ridhist/stage3/Manuscript_draft_v0.1_backup_20261228.md`。
- 修订脚本 `_src/round024_ridhist/stage3/revise_v02_ridhist.py`（53,936 字节，SHA-256 `6af4ba34fad6d29281014c63cb096fc3d1a962410c7617a97b3845673e3156d9`）。
- 图件：重绘 `figures/` 三幅 600 dpi RGB PNG 与 LZW TIFF（宽 4,016 px，高 Figure1 4,568、Figure2 2,202、Figure3 2,129），更新 `figure_captions.md`（3,713 字节）与 `figure_sources.json`（3,243 字节），`verify_figures_ridhist_v02.py` 139 项检查 0 失败（`verify_figures_result_v02.json` 14,575 字节），三图逐张 read_image 目检无重叠裁切（修复 Figure 2 图例压图与 Figure 3 脚注重叠），v0.1 图件备份在 `_src/round024_ridhist/stage3/backup_figures_v01_20261228/`。
- 数字对账：`reconcile_stage3_v02_ridhist.py` 对 v0.2 执行 208 项显式检查 0 失败，2,319 个数字 token 未匹配 0，`stage3_v02_numbers_reconciliation.json`（26,850 字节，SHA-256 `82cbff817c6cf621c3e97465938454b80113d5ce146656f67524611b67a1b066`）判定 PASS，`Numbers_traceability_stage3_v02_BMCPublicHealth.md`（11,788 字节）同步。
- STROBE v2：`STROBE_checklist_en_v2_BMCPublicHealth.md`（25,895 字节，SHA-256 `0995360cab90f898c1ae540c8667886308448020ec0517f7ecaa6fa0f7774882`），34 子项 33 Reported + 1 N/A（6b），适用覆盖率 33/33 = 100%，全项 33/34 = 97.1%，212 个行锚点全部有效，`verify_strobe_v2_ridhist.py` 47 项 0 失败（`verify_strobe_v2_result.json` 6,538 字节）。
- Title Page：更新计量为 10,815 词、摘要 343 词、13 条参考文献（备份 `_src/round024_ridhist/stage3/Title_Page_BMCPublicHealth_backup_v01_20261228.md`）。
- 三项门禁（日志 `manuscript_v02_gates_log.json`，5,383 字节）：`Manuscript_draft_v0.2.md` writing_check 通过（59,195 字，引号 0 对，破折号 0，分号 0，省略号 0，AI 腔无）、gate_text FAIL 0 / WARN 0、writing-gate PASS_WITH_WARN（AI 率 54.9 low，3 处 limitation_marker、57 处超长句提示，无阻断项），`STROBE_checklist_en_v2_BMCPublicHealth.md` writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 42.6 low，12 处 limitation_marker，0 警告），`Title_Page_BMCPublicHealth.md` writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 25.7 low，0 findings）。
- `python _ops/scripts/paper_quality_gate.py 论文流水线\阶段3-B-RIDDOR长序列测量审计` 18:03 运行 PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30，全部检查通过）。

## 四、未修改与下一步

- 未改：`Manuscript_draft_v0.1.md`（f3933ee5…）、v0.1 图件备份、Title Page 备份、阶段 1 与阶段 2 全部文件、`results_stage2.json`（d9a364c8…）、18 个面板、`创新性评估.md`、`阶段3_推进计划_20261228.md`、`stage3_input_manifest.json`、Fire Technology v0.5 与 JOMT v3 文件、其他候选目录、公开仓库、投稿锁、投稿台账、看板、`PENDING.md`、期刊登记表与退稿处理车道文件，未投稿、未上锁、未推飞书。
- 下一步：按质量标准十三节组织 Gate B v2 复评（至少 2 家独立厂商，含至少 1 家 v1 未参加的模型或厂商），逐条确认 P1 已修、P2 处置并复评 P0 清零，随后制作 v0.2 校样与门 A/门 C、公开仓库回填 Title Page URL、补 Additional file 1、重建投稿包后提交 BMC Public Health，若 Springer Nature 入口恢复则优先提交 Fire Technology v0.5 或 JOMT v3。
