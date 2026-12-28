# 门 B 对抗审稿记录（BMC Public Health · round-024 候选 2 英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计 · 英文稿 v0.1）

> 日期：2026-12-28 ｜ 稿件：`Manuscript_draft_v0.1.md`（61,855 字节，SHA-256 `f3933ee540f47694bf69db38958254a0a42e9cad8135b2699cc2c6f3f9134c0e`）＋ `STROBE_checklist_en_v1_BMCPublicHealth.md`（24,680 字节，SHA-256 `956747965654e48f78abc92aca06752dec3779a4003a60b02793085872703f1c`）｜ 目标刊：BMC Public Health（BMC，隶属 Springer Nature，ISSN 1471-2458，开放获取，SCIE 收录，新锐 2026 医学 2 区，非 Top，IF 4.4（2026，二手），录用率约 50%（二手），APC 3,150 EUR 与 3,450 USD 与 2,690 GBP，2026-12-28 官网与投稿门户直连 503，Aims & Scope 与投稿指南取自 2026-12-27 快照）｜ 五家不同厂商模型独立作答：DeepSeek、Moonshot、Zhipu、inclusionAI、Alibaba。首轮 v1 结论：DeepSeek、Kimi、GLM 三家自报 P0 none 且 P0_REMAINS no，Ling 与 Qwen 各自报 P0 两项，经逐条核对均不成立为 P0，裁决后 P0 为零。五家四问 Q4 均判 Borderline，建议为四家 Major revision 与 Kimi 一家 Minor revision。形成 P1 十四项与 P2 二十七项，须完成 v0.2 修订后做 Gate B v2 复评（至少 2 家，含至少 1 家未参加 v1 的新厂商）确认 P0 清零再进入后续门禁。

## 一、审稿配置与原始记录

| 角色 | 厂商 | 模型 | Provider | 耗时 | Prompt 字符 / SHA-256 前 16 位 | completion tokens | 原始回复 | 结论 |
|---|---|---|---:|---:|---|---:|---|---|---|
| 对抗审稿 | DeepSeek | deepseek-v4-pro | deepseek | 211.9 s | 110,197 / `a941130866e501ee` | 15,866 | `gateB_ridhist_v1_deepseek_raw.json` | Major revision，P0 none，P0_REMAINS no，P1 5 条，P2 5 条 |
| 独立对抗审稿 | Moonshot Kimi | Kimi-K2.6 | siliconflow | 773.3 s | 109,049 / `c22c9f1e0263ede8` | 22,829 | `gateB_ridhist_v1_kimi_raw.json` | Major revision，P0 none，P0_REMAINS no，P1 6 条，P2 6 条 |
| 复核兼对抗审稿 | 智谱 GLM | GLM-5.3 | siliconflow | 1,192.0 s | 109,194 / `ae12a5f2789c1e8a` | 75,887 | `gateB_ridhist_v1_glm_raw.json` | Major revision，P0 none，P0_REMAINS no，P1 5 条，P2 16 条 |
| 独立对抗审稿（第三厂商） | inclusionAI Ling | Ling-flash-2.0 | siliconflow | 74.7 s | 109,049 / `c22c9f1e0263ede8` | 2,590 | `gateB_ridhist_v1_ling_raw.json` | Major revision，自报 P0 2 项与 P1 6 条与 P2 3 条，P0_REMAINS yes（两项 P0 经裁决均不成立） |
| 独立对抗审稿（第四厂商） | Alibaba Qwen | Qwen3.6-35B-A3B | siliconflow | 108.4 s | 109,049 / `c22c9f1e0263ede8` | 7,261 | `gateB_ridhist_v1_qwen_raw.json` | Major revision，自报 P0 2 项与 P1 3 条与 P2 3 条，P0_REMAINS yes（两项 P0 经裁决均不成立） |

- 五家调用均 `ok=true`、`finish_reason=stop`，分属 DeepSeek、Moonshot、Zhipu、inclusionAI、Alibaba 五个不同厂商，未互相引用。Prompt 含 BMC Public Health 官方 Aims & Scope 与投稿指南硬项、研究摘要与门禁证据、匿名主稿 v0.1 全文、STROBE v1 全文、角色分工与四问。五份 prompt 存 `_src/round024_ridhist/stage3/gateB_ridhist_v1_prompt_{deepseek,kimi,glm,ling,qwen}.txt`，原始 JSON 与文本回复存阶段 3 目录，汇总元数据 `gateB_ridhist_v1_meta.json`。
- 调用脚本 `_src/round024_ridhist/stage3/build_gateB_prompt_ridhist_v1.py`、`run_gateB_vendor_ridhist.py`、`run_gateB_ridhist_v1_all.py` 与 `collect_gateB_ridhist_v1_meta.py`。
- 审稿对象 v0.1 中 Gate A 逐页目检、门 C 机械记录、公开仓库、投稿包与 Additional file 1 列入后续步骤，标题页仓库 URL 为待回填标记，已在 prompt 的 VERSION NOTE 如实说明，不当作已失败，只评审科学内容、数字、报告与 scope。
- 对审稿意见中可机检的指摘跑确定性核对脚本 `_src/round024_ridhist/stage3/gateB_v1_fact_checks.py`，逐项核对 Table 2 编码与区间数、S1 斜率窗口、反事实比值取整、W4 行业份额合计、引用首现顺序、图例标签、Figure 3 与 Additional file 1 引用、LFS 年表口径与 LFS 抽样区间列。

## 二、四问回答摘要

### DeepSeek（对抗审稿）

- Q1 贡献：对 HSE RIDHIST 公开汇总表做规则敏感的测量审计，编码法规期断点、验证算术闭合、量化相邻年断点幅度、定义同质可比区间、以 LFS 估计为外部对照、给出 2012/13 阈值反事实情景与 shift-share 分解。断点幅度、闭合、区间与 LFS 比较等主要结果由冻结汇总表与计算支持，但少数总结句把变化类型说重或标错。
- Q2 对比最笨基准：显著强于直接引用 651 与 126 的首尾比较、把 1986/87 升幅或 2012/13 降幅当趋势、把表内合计当外部验证。算术闭合部分接近文员工作且作者已自认只是内部一致性，实质贡献在可比区间、规则断点量化与 LFS 外部比较，属温和的描述性贡献。
- Q3 结论强度：四处越界。结论与结果把 1981 至 2025/26 斜率置于 "within constant definitions" 之下，该窗跨多个口径期。"most of the observed fall" 在最大比值情景下仅约 57%。W4 致死 shift-share 仅 16 例减少却称 "substantive difference"。Background "complete measurement audit" 过强。
- Q4 目标刊：Borderline。scope 对口（Occupational health、Injury and violence prevention、Biostatistics and methods），非临床研究，格式大体合规。审稿人可能要求按监测系统评估框架包装、删去跨口径斜率误标、收敛反事实措辞、说明数据质量与公共卫生价值。
- 问题：P0 none，P1 五条，P2 五条，建议 Major revision，P0_REMAINS no。

### Kimi-K2.6（独立对抗审稿）

- Q1 贡献：对 52 年 RIDHIST 表做规则断点、闭合核对与有界外部可比性评估，产出 10 个同质区间并显示最大年度跳变对应报告规则变化。核心映射与 239 项闭合与 LFS 比值有证据支持，但致死 shift-share 仅 16 例净变化，反事实依赖未检验的 LFS 比值转移假设。
- Q2 对比最笨基准：显著更强，把 80.65% 混合口径拆成 -86.79% 与 -74.55%，标出 1986/87 与 2012/13 规则跳变，用 LFS 做外部边界而非把表内合计当效度。属可比性框架的实质贡献，但 "measurement audit" 框架略有拔高，致死 shift-share 仅略优于朴素分解。
- Q3 结论强度：总体克制，两处例外。摘要 "93.88% attributable" 未带正文对致死小样本的限定，"To our knowledge" 新颖性断言在仅查三个库且有未查库时支撑不足。反事实措辞有界可接受，LFS 覆盖已正确表述为覆盖指标而非直接低报。
- Q4 目标刊：Borderline。Occupational health 与 Biostatistics and methods 对口，BMC 发表国别监测与行政数据研究。审稿人可能要求说明不止是数据质量清单、修正图与正文区间标号不一致、说明 STROBE 与 RECORD 选择、解释 2012/13 后 LFS over-3-day 来源、解释致死 shift-share 超 100%、收敛新颖性断言。
- 问题：P0 none，P1 六条，P2 六条，建议 Minor revision，P0_REMAINS no。

### 智谱 GLM-5.3（复核兼对抗审稿）

- Q1 贡献：对 52 年 HSE RIDHIST 表的内外核验测量审计，量化规则断点、确认算术闭合、分离同口径内变化、给出 RIDDOR 对 LFS 覆盖与 2012/13 阈值效应界。审计主体（断点、闭合、可比区间、同口径变化、覆盖率）算术一致有支撑，反事实仅作界且依赖未写明转移假设，shift-share 仅描述。
- Q2 对比最笨基准：三个点名基准均显著更优，正文明确把 651 与 126 混合比较替换为三种口径并给出 6.14 个百分点差，把 1986/87 升幅分解（95.48% 为新分量），把闭合降格为内部一致性并以 LFS 为外部检查。增量是系统化、验证与量化，不是新测量，实质但温和。
- Q3 结论强度：总体克制，三处越界。摘要 "93.88% attributable" 为因果化措辞，与正文 descriptive only 不一致。"most of the observed fall" 依赖未声明的 LFS 时长比转移假设，若 RIDDOR 报告伤害偏重则该假设失效。"consistent with the under-reporting literature" 把定义与采集差异混入低报解释。
- Q4 目标刊：Borderline 偏向正面。主题 scope 明确对口，研究类型为公开汇总统计描述性审计属不常见但 BMC 发表监测评估研究，新颖性是关键（断点均由发布方记录，增量是量化与系统化），格式大体合规但有引用顺序与 Figure 3 未引等硬伤。审稿人可能要求阅读 HSE 自身评论并定位增量、明写转移假设、处理 LFS 抽样不确定性、缩短篇幅、补齐仓库与附件与标题页、重读官网指南。
- 问题：P0 none，P1 五条，P2 十六条，建议 Major revision，P0_REMAINS no。

### inclusionAI Ling-flash-2.0（独立对抗审稿）

- Q1 贡献：对 1974 至 2025/26 年 HSE RIDHIST 表的完整可复现测量审计，识别规则断点、验证算术闭合、以 LFS 为基准，全部为描述性且与数据局限一致。
- Q2 对比最笨基准：显著更强，把 651 与 126 的混合 80.65% 拆开，量化 1986/87 新增分量 95.48% 与 2012/13 阈值可解释份额，给出 LFS 覆盖指标、可操作引用建议、叠加规则的反事实与九项敏感性，属监测方法的实质贡献。
- Q3 结论强度：三处越界。摘要与结论 "combines rule-induced steps with change within constant definitions" 无法证明所有台阶纯由规则引起。"47.4% of the LFS upper-bound estimate" 易读成低报。"Within constant definitions, fatal injuries to workers fell 3.54% per year from 1981 to 2025/26" 把跨口径斜率置于同口径表述之下且掩盖 2014/15 后 -1.01% 的弱化。
- Q4 目标刊：Borderline。scope 有对口面但缺公共卫生政策与干预评估框，新颖性受检索缺口影响，地域限大不列颠，纯描述无因果推断。审稿人可能要求扩公共卫生含义、处理检索缺口、澄清 LFS 为覆盖指标、给可操作指引、解决 S3 与 S4 部分不一致、公开代码、补政策背景。
- 问题：自报 P0 两条（阈值归因含混、LFS 比较被标为低报），P1 四条，P2 三条，建议 Major revision，P0_REMAINS yes（两项 P0 经裁决均不成立，见第三节）。

### Alibaba Qwen3.6-35B-A3B（独立对抗审稿）

- Q1 贡献：透明可复现的测量审计，量化法规与定义变化如何驱动英国长序列职业伤害统计断点并分离规则台阶与同口径趋势。闭合、断点与 LFS 比值有支撑，shift-share 与反事实依赖派生量与外部调查比值，其不确定性未完全计入。
- Q2 对比最笨基准：显著更强，显式编码结构期、零容差闭合、分离同质区间、以 LFS 比值刻画覆盖而非把原始合计当外部验证。对数据审计与监测方法属实质贡献，但仍是描述性审计，未产生新流行病学洞见或政策效应评估。
- Q3 结论强度：两处越界。Discussion "give a concrete benchmark for the completeness" 过强，LFS 与 RIDDOR 定义与采集不同，比值只表覆盖重叠。结论 "Within constant definitions, fatal injuries to workers fell 3.54% per year from 1981 to 2025/26" 置于同口径表述之下，且 R² 中等、回归忽略序列相关与结构断点。"first systematic audit" 受未查库削弱。
- Q4 目标刊：Borderline。Aims & Scope 重流行病学、社会决定因素与政策影响，本稿是单一监测数据的方法与数据审计，读起来更像方法或数据资源论文。审稿人可能要求强化公共卫生实践或监测评估联系、说明为何投公共卫生刊而非方法刊、收敛新颖性。
- 问题：自报 P0 两条（LFS 比值被当 completeness benchmark、自引 4/11 占 36%），P1 三条，P2 三条，建议 Major revision，P0_REMAINS yes（两项 P0 经裁决均不成立，见第三节）。

## 三、P0 判定与裁决

- DeepSeek：P0 none，P0_REMAINS no。
- Kimi：P0 none，P0_REMAINS no。
- GLM：P0 none，P0_REMAINS no。
- Ling 自报 P0 两项，逐项裁决如下。

**Ling P0-1（2012/13 阈值效应归因含混）**：不成立为 P0。事实核对：Results 已写 "The residual could include the exclusion of rail and marine injuries and any other change in coverage, and the aggregate tables cannot assign it to a single rule."，Limitations 也写 2012/13、2013/14 与 2014/15 规则叠加不可分离。争议在 "most of the observed fall" 于四个比值下并非都成立（DeepSeek P1-2 与 GLM P1-4 同样指出），采纳为 **P1-3** 必改：写明转移假设与 57% 至 94% 区间，把 "most" 改为数值范围并讨论偏倚方向。

**Ling P0-2（LFS 比较被标为低报）**：不成立为 P0。事实核对：Discussion 已写 "The LFS and RIDDOR also use different thresholds and collection methods, so the ratio is a coverage indicator rather than a direct estimate of under-reporting."，Limitations 再次说明。摘要 "of upper-bound LFS estimates" 确有歧义（DeepSeek P2-2、Kimi P1、Qwen P0-1 同指），采纳为 **P1-11**：改写摘要与术语，定义 upper 与 lower 覆盖指标与 LFS 就业者基准，并改 "completeness" 措辞。

- Qwen 自报 P0 两项，逐项裁决如下。

**Qwen P0-1（LFS 比值被称为 completeness benchmark）**：不成立为 P0。Discussion "give a concrete benchmark for the completeness" 一句超出证据，但全文多处已限定为 coverage indicator，采纳为 **P1-11** 改写为 coverage overlap 指标并明写不等于 completeness。

**Qwen P0-2（自引比例 4/11 等于 36%）**：不成立为 P0。事实核对：四条 BMC Public Health 文献均为正文实质引用（[2] 监测评估框架，[3] 低报系统综述，[7] 与 [8] 智利职业伤害与缺勤研究），且用户令要求每篇投稿本刊自引至少 3 条。不删自引，采纳缓解措施：v0.2 增加 2 条非 BMC 真实文献（RECORD 声明与 HSE 统计说明，须经 reference_verify 与 retraction_check），占比降至 4/13，并写明四条自引的实质作用。

**裁决结论**：五家回复中 P0 合计为零（三家自报无，Ling 与 Qwen 各两项经核对均不成立）。按 `质量标准.md` 第八节与第十三节，v0.2 修订后须做 Gate B v2 复评（至少 2 家独立厂商，其中至少 1 家未参加 v1 的新厂商）确认 P0 清零。

## 四、逐条分歧裁决与 v0.2 处理表

### P1 必改项（合并去重后共 14 项）

| 编号 | 提出方 | 意见摘要 | 裁决与处理 |
|---|---|---|---|
| P1-1 | GLM P1-2 | S1 句把 2014/15 至 2025/26 致命率斜率写成 -4.45% 到 -4.61%，实为 1981 至 2025/26 全期值，同节 2014/15 至 2025/26 为 -1.72%（R² 0.385） | **成立，采信为 P1-1**。核 `results_stage2.json` robustness S1 的 `fatal_rate_slope_all` -4.45 与 excl -4.61 对应 1981 至 2025/26，`trend_sensitivity_panel.csv` seq 12 的 2014/15 至 2025/26 为 -1.72%。v0.2 分窗报告，并补算 2014/15 至 2025/26 剔除疫情年致命率斜率 -1.00%（R² 0.497，n=10），全期 -4.45% 到 -4.61% 单列。 |
| P1-2 | DeepSeek P1-1、Qwen Q3、Ling Q1 | 摘要、结果、结论把 1981 至 2025/26 斜率置于 "within constant definitions" 之下，该窗跨七个法规期与多次分类与分母变化 | **成立，采信为 P1-2**。v0.2 把全期斜率改标为跨口径描述性斜率（for reference only），within-definition 表述限于 S01 至 S10 同质区间，结论改引 S10 值（2014/15 至 2025/26 致命工作者 -11.27%、非致命率 -30.48%），删除摘要与结论的跨口径 "within constant definitions" 句。 |
| P1-3 | DeepSeek P1-2、GLM P1-4、GLM Q3、Ling P0-1 | 2012/13 反事实 "most of the observed fall" 在四个比值下不都成立，且未写明 LFS 时长比移植到 RIDDOR 的转移假设与偏倚方向 | **成立，采信为 P1-3**。核四情景预测降幅 -27.28%、-20.42%、-16.50%、-24.73% 对观测 -28.87%，阈值可解释份额 57% 至 94%，即 16.5 至 27.3 个百分点。v0.2 在 Methods 明写转移假设（假设 RIDDOR 报告伤害的时长分布与 LFS 自报一致），在 Limitations 写偏倚方向（若 RIDDOR 报告伤害偏重，真实比值更高，阈值可解释份额更小），补观察成分比 2012/13 over-7-day 59,256 对 2011/12 over-3-day 89,205 等于 0.664，接近 LFS 最小值 0.660，把 "most" 改为数值范围。 |
| P1-4 | DeepSeek P1-3、Kimi P1、Qwen P1、GLM P2-1 | 致死 shift-share W4 过度解读，行业计数份额合计 106.25%（缺 Missing Industry 行 1 例） | **成立，采信为 P1-4**。核 W4 计数变化 -16，六行业份额合计 106.25%，缺 Missing Industry 0 到 1 对应 -6.25%。v0.2 删除 W4 行业份额句并明写 16 例死亡不足以分解且不解释，去掉 "The substantive difference" 措辞，Figure 3 注释同步说明 W4 仅作图示不作解释。 |
| P1-5 | DeepSeek P1-4、Ling Q1 | 摘要与结论仍把 651 到 126 等首尾粗略比较作主结果，未标 crude 限定 | **成立，采信为 P1-5**。v0.2 把 651 到 86（-86.79%）、495 到 126（-74.55%）与 651 到 126（-80.65%）明确标为 crude first-to-last comparisons，不作为可比趋势，配对给出 S10 同口径值。 |
| P1-6 | GLM P1-3 | 参考文献编号违反首现顺序，正文先出现 [2] 与 [3] 后出现 [1] | **成立，采信为 P1-6**。核引用首现序列为 [2,3,1,4,5,6,7,8,9,10,11]。v0.2 按首现重排：旧 [2] 转新 [1]，旧 [3] 转新 [2]，旧 [1] 转新 [3]，其余不变，同步文献表并重跑对账、STROBE 与门禁脚本。 |
| P1-7 | GLM P1-5、Qwen P1、DeepSeek P2-3 | 新颖性断言未读 HSE 自身解释材料且文献检索有缺口 | **成立，采信为 P1-7**。核 HSE 网站 2026-12-28 17:50 左右直连返回 200。v0.2 读 HSE RIDHIST 与统计说明页并引用，写明本审计相对发布方文档的增量为量化断点幅度、三段闭合核对、同质可比区间、LFS 外部对照、2012/13 反事实界与九项稳健性，把 "To our knowledge" 改为限定于已检索库的表述。 |
| P1-8 | Kimi P1、GLM P2-2、Qwen P2-1 | Figure 1 图例用 I01 至 I10，正文与 Table 1 用 S01 至 S10 | **成立，采信为 P1-8**。核正文 I01 仅 1 处且在图例，S01 6 处，结果 JSON intervals 用 S01 至 S10。v0.2 统一为 S01 至 S10，重绘 Figure 1 的 PNG 与 TIFF，更新图注与 figure_sources 与 verify_figures 脚本并重跑 139 项图件核验。 |
| P1-9 | Kimi P1、GLM P2-13 | LFS over-3-day 在 2012/13 后的可得性与比值窗从 2003/04 起均未说明 | **成立，采信为 P1-9**。核 LFSINJSUM Cover_sheet：LFS 每年都问 over-3-day 与 over-7-day，over-7-day 估计自 2003/04 起才有，故比值窗为 2003/04 至 2025/26。v0.2 在 Methods 补 LFS 口径句与年份可得性句。 |
| P1-10 | Kimi P1 | 自雇非致命块 45 年只进闭合核对，未进断点与趋势分析，且未说明理由 | **成立，采信为 P1-10**。v0.2 在 Methods 说明断点与趋势分析用雇员块（有公布率且是与 LFS 对照的序列），自雇块进入 Table 1 工作者合计、Table 3 闭合核对与 combined 覆盖指标，并在结果补一句自雇占比与口径说明。 |
| P1-11 | Kimi P1、Qwen P0-1、Ling P0-2、DeepSeek P2-2 | LFS 覆盖指标术语与 "completeness benchmark" 过度，摘要 "of upper-bound LFS estimates" 歧义 | **成立，采信为 P1-11**。v0.2 在摘要、Methods、Table 4 表注与 Discussion 统一：upper coverage indicator 等于全部报告非致命除以 LFS 估计，lower 等于 over-threshold 分量除以 LFS 估计，combined 加自雇，LFS 基准为过去 12 个月就业者（雇员与自雇），三者均为 coverage overlap 指标，不是 completeness 或低报率，改 "concrete benchmark for the completeness" 为 descriptive indicator of coverage overlap。 |
| P1-12 | Ling P1-4、Ling P1-5、GLM P1-1 | 十个同质区间未一处列全，Table 2 无 (k) 段易被误算为 9 段 | **部分成立，采信为 P1-12**。核 HSE 表 Table 2 的行业分类列在 2001/02 直接由 (j) 跳到 (l)，无 (k) 段，8 段正确（1981 至 1985、1986/87 至 1990/91、1991/92 至 1995/96、1996/97 至 2000/01、2001/02 至 2011/12、2012/13、2013/14、2014/15 至 2025/26）。v0.2 在 Table 1 表注列全 S01 至 S10 起止与年数并注明 Table 2 无 (k) 段，正文补一句说明。 |
| P1-13 | DeepSeek P1-5、GLM P2-5、GLM P2-4 | 显示 4 位比值不能精确复现反事实表值，公式未写，预测变化与残差分母不同且为乘法复合 | **成立，采信为 P1-13**。核反事实由未取整比值计算（min 0.65957447 得 80,931.3，median 0.74520548 得 88,570.1，max 0.79411765 得 92,933.3，2023/24 至 2025/26 三年合计比值 0.6915 得 83,780.0），显示 4 位比值复算有 1 至 2 例差异。v0.2 注明计算用未取整比值、表中比值仅显示四位，并补公式（预测变化等于 (CF-111,299)/111,299，残差等于 (79,166-CF)/CF）。 |
| P1-14 | Qwen P1 | 对数线性回归在结构断点与自相关下未说明推断边界 | **成立，采信为 P1-14**。Methods 已写 descriptive、no inferential test，v0.2 进一步明写不报告推断，忽略序列相关与断点会使全期斜率仅作描述摘要，同口径判断以 S01 至 S10 区间内变化为准。 |

### P2 采纳、部分采纳与不成立项（共 27 条）

| 编号 | 提出方 | 意见摘要 | 裁决与处理 |
|---|---|---|---|
| P2-1 | DeepSeek P2-1 | Additional file 1 与公开仓库列入后续步骤，标题页仓库 URL 为待回填标记 | **属实，计划内待办**。v0.2 定稿后建公开仓库、补 Additional file 1（数据字典与代码本）并回填标题页 URL，在门 A 与门 C 前完成。 |
| P2-2 | DeepSeek P2-4 | "commonly quoted comparison" 无出处 | **成立，采纳**。改为 "A first-to-last comparison"。 |
| P2-3 | DeepSeek P2-5 | STROBE 清单篇幅大 | **保留**。34 子项结构完整，按 BMC 报告规范核对格式，不改内容。 |
| P2-4 | Kimi P2-1 | 未说明为何用 STROBE 不用 RECORD | **采纳**。Methods 说明汇总官方统计无个体记录，采用 STROBE 适配并在 checklist 标注适用项，补引 RECORD 声明（经核验后）。 |
| P2-5 | Kimi P2-2 | 1985 日历年到 1986/87 计划年切换未说明 | **采纳**。Methods 注明 1986/87 起为 4 月 1 日至次年 3 月 31 日，1985 到 1986/87 相邻年跨日历口径切换。 |
| P2-6 | Kimi P2-3 | 摘要未标 2025/26 为 provisional | **采纳**。摘要首次出现 2025/26 处加 provisional。 |
| P2-7 | Kimi P2-4 | Table 1 Missing Industry 行归属不清 | **采纳**。Results 写明该行在雇员列与自雇列均出现。 |
| P2-8 | Kimi P2-5 | Table 2 表注 NA 重复定义 | **采纳**。删重复定义。 |
| P2-9 | Kimi P2-6、Ling P2-7、Qwen P0-2 | 本刊自引 4/11 偏高或建议删 [7] 与 [8] | **不删，部分采纳**。用户令要求本刊自引至少 3 条，四条均实质引用。缓解措施：加 2 条非 BMC 真实文献（RECORD 与 HSE 说明，核验后）使占比降至 4/13，并写明四条自引的作用。 |
| P2-10 | GLM P2-3 | "Because the three codes change together" 不准确，1991/92 与 2001/02 仅分类变化 | **采纳**。改为按法规、分类与分母变化点的并集划分区间。 |
| P2-11 | GLM P2-6 | 摘要写 Table 3 52 年含自雇，实为雇员 52 年、自雇 45 年 | **采纳**。摘要改为 Table 3（雇员 52 年，自雇自 1981 年起 45 年）。 |
| P2-12 | GLM P2-7 | 摘要 "attributable to within-industry rates" 与 descriptive only 不一致 | **采纳**。改为 "accounted for by"。 |
| P2-13 | GLM P2-8 | LFS 就业者基准未说明 | **采纳**。Methods 补 LFS base 为过去 12 个月工作的人（雇员加自雇），记为 all-worker estimate，RIDDOR 雇员计数与其对照。 |
| P2-14 | GLM P2-9 | 参考文献缺文章号或卷期页 | **采纳**。按 cite_export 与 DOI 注册库补全：Yang 2022 BMC Public Health 22(1):498，Kyung 2023 23(1):558，Vargas-Garrido 2026 26(1):3834，Alvear-Vega 2026 26(1):3601，Waclawski 2013 63(3):168-169，Owczarczak-Garstecka 2019 118:595-606，STROBE 370(9596):1453-1457，Ekimci Deniz 2026 注册库无卷期页则标 advance online publication。 |
| P2-15 | GLM P2-10 | Figure 3 正文未引，Additional file 1 仅图例引 | **采纳**。Results 引 Figure 3，Methods 与 Figure 1 图注引 Additional file 1。 |
| P2-16 | GLM P2-11 | "all 45 Table 2 years" 易读成 45 个相邻变化 | **采纳**。改为 51 个 Table 1 与 Table 3 相邻变化与 44 个 Table 2 相邻变化。 |
| P2-17 | GLM P2-12 | Figure 3 图例把 S4 不一致写成 1986/87 至 2000/01 整个就业扩张期 | **采纳**。改为 S03 与 S05 两段不一致，S04 一致。 |
| P2-18 | GLM P2-14 | LFS 抽样不确定性未进覆盖比 | **采纳**。补 2025/26 的 40.2% 在 LFS 95% 置信界下为 33.9% 至 49.4%（面板 ratio_total_using_lfs_ci_low 与 high），并在 Limitations 写明。 |
| P2-19 | GLM P2-15 | 派生就业为自设口径，未用已公布就业分母 | **采纳**。Methods 或 Limitations 说明 RIDHIST 工作簿未附就业分母，派生就业由公布率反推，仅作份额描述，不作为就业估计。 |
| P2-20 | GLM P2-16 | "three workbooks and one page snapshot" 第四个缓存文件未描述 | **采纳**。Methods 写明第四个文件为 HSE LFS 页面快照，含字节数与哈希，详见缓存清单。 |
| P2-21 | Qwen P2-3 | Missing Industry 单例对闭合的影响未说明 | **采纳**。Results 补 1 例不改变零容差闭合通过。 |
| P2-22 | Qwen P2-2 | 摘要 344/350 词余量小 | **采纳**。v0.2 精简若干词，保持 330 至 345 词。 |
| P2-23 | Ling P1-3 | 建议由原始计数重算率 | **不成立为 P1**。RIDHIST 为汇总表且无原始就业分母，无法重算公布率，Limitations 已写，v0.2 再补一句。 |
| P2-24 | Ling P1-6 | 称存在未解决的 STROBE partial 失败 S3 与 S4 | **不成立**。S3 与 S4 是九项稳健性 S1 至 S9 中的敏感性检查，不是 STROBE 子项，STROBE v1 为 33 Reported 加 1 N/A，无 Partial 或 Pending。 |
| P2-25 | Ling P2-8 | AI 声明引发观感风险 | **保留如实披露**。DeepSeek Harness 用于脚本、对账与语言编辑，作者复核并负责，可微调措辞但不得淡化。 |
| P2-26 | Ling P2-9 | Figure 1 图例过于冗长 | **采纳**。随 P1-8 统一 S 标号时精简图例表述。 |
| P2-27 | DeepSeek P2-2 | upper 与 lower bound 术语可能误导 | **并入 P1-11**。改写定义与措辞。 |

## 五、四问综合

1. **贡献一句话**：五家一致认为本稿是对英国 HSE RIDHIST 1974 至 2025/26 年三张公开汇总表的全量测量审计，量化规则断点、算术闭合、同质可比区间、LFS 外部覆盖对照、2012/13 反事实界与 shift-share，证据支持描述性监测方法贡献，不支持真实伤害水平、政策因果或低报率估计。
2. **相对最笨合理基准的增量**：五家一致认为显著强于直接引用 651 与 126 的首尾比较、把 1,263.99% 或 -28.87% 当趋势、把表内合计当外部验证。GLM 与 Kimi 认为增量是系统化、验证与量化，实质但温和，仍需强化与监测评估框架和公共卫生含义的联系。
3. **结论是否超出证据**：总体克制，但五家共同指向四类越界：跨口径斜率置于 within constant definitions 之下、反事实 "most" 与转移假设、W4 致死份额过度解读、LFS 覆盖术语被读成 completeness 或低报。均已列入 P1-2 与 P1-3 与 P1-4 与 P1-11。
4. **目标刊是否接收**：五家均判 borderline。BMC Public Health 的 Occupational health、Injury and violence prevention 与 Biostatistics and methods 覆盖面明确包含本稿，非临床研究。共同要求是强化公共卫生与监测评估框架联系、修正数字与格式硬伤（S1 窗口、引用顺序、图例标签、反事实可复现）、写明转移假设、补全仓库与附件与公开代码，并重读官网最新指南。

## 六、待修项与下一步

- **P0**：零（Ling 两项与 Qwen 两项经裁决均不成立，其余三家自报 none）。
- **P1（v0.2 必改，共 14 项）**：P1-1 S1 致命率斜率窗口分窗并补算 -1.00%。P1-2 跨口径斜率改标并对齐 S01 至 S10。P1-3 反事实转移假设、57% 至 94% 范围、偏倚方向、观察成分比 0.664。P1-4 删除 W4 行业份额与 substantive 措辞并注 W4 仅图示。P1-5 首尾致命比较标 crude 并配 S10 值。P1-6 按首现重排参考文献编号。P1-7 读 HSE 说明并定位增量，收敛新颖性断言。P1-8 统一图 1 标号为 S01 至 S10 并重绘图件。P1-9 补 LFS over-3-day 口径与 2003/04 起点。P1-10 补自雇块口径说明。P1-11 重写 LFS 覆盖指标定义与术语并改 completeness 措辞。P1-12 列全 S01 至 S10 并注明 Table 2 无 (k) 段。P1-13 注明未取整比值与补反事实公式。P1-14 补描述性回归推断边界。
- **P2**：采纳 21 条（P2-2 至 P2-8、P2-10 至 P2-22、P2-26），并入 P1-11 一条（P2-27），保留或如实披露 2 条（P2-3、P2-25），不成立 2 条（P2-23、P2-24），部分采纳并缓解 1 条（P2-9 自引比例）。流程待办 1 条（P2-1 公开仓库与 Additional file 1）。
- **下一步**：备份 v0.1 后按 P1 十四项与 P2 各条修 v0.2，补读 HSE 统计说明，补 2 条非 BMC 文献并核验，重跑 v0.2 校验、STROBE v2、Figure 1 重绘与图件核验、全量数字对账、writing_check、gate_text、writing-gate 与 `paper_quality_gate.py`，随后组织 Gate B v2 复评（至少 2 家独立厂商，其中至少 1 家未参加 v1 的新厂商，如 Qwen 与另一新厂商或 GLM 复评），确认 P0 清零后再做门 A 逐页目检、门 C、公开仓库、Additional file 1 与投稿包。
- 本次未改 `Manuscript_draft_v0.1.md`（`f3933ee5…`）、`Title_Page_BMCPublicHealth.md`、`STROBE_checklist_en_v1_BMCPublicHealth.md`、`Numbers_traceability_stage3_v01_BMCPublicHealth.md`、`stage3_v01_numbers_reconciliation.json`、`figures/` 11 个文件、阶段 1 与阶段 2 文件、`results_stage2.json`、18 个面板、`创新性评估.md`、`阶段3_推进计划_20261228.md`、`stage3_input_manifest.json`、Fire Technology v0.5 与 JOMT v3 文件、其他候选目录、投稿包、公开仓库、投稿锁、投稿台账、看板、`PENDING.md`、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。JOMT v3 与 Fire Technology v0.5 的 Springer Nature 门户阻塞属外部服务故障，本次开始与结束各复测一次，未重复推飞书。
