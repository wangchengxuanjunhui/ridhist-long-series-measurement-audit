# 门 B 对抗审稿复评记录（BMC Public Health · round-024 候选 2 英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计 · 英文稿 v0.2）

> 日期：2026-12-28 ｜ 稿件：`Manuscript_draft_v0.2.md`（70,488 字节，SHA-256 `85ea26bcb0596f1c5c01302573199a5d7e1a8a78d57da7ed642df31bd3e097ae`）＋ `STROBE_checklist_en_v2_BMCPublicHealth.md`（25,895 字节，SHA-256 `0995360cab90f898c1ae540c8667886308448020ec0517f7ecaa6fa0f7774882`）｜ 目标刊：BMC Public Health（BMC，隶属 Springer Nature，ISSN 1471-2458，开放获取，SCIE 收录，新锐 2026 医学 2 区，非 Top，IF 4.4（2026，二手），录用率约 50%（二手），APC 3,150 EUR / 3,450 USD / 2,690 GBP，2026-12-28 官网与投稿门户直连 503，Aims & Scope 与投稿指南取自 2026-12-27 快照）｜ 复评三家：DeepSeek `deepseek-v4-pro`（v1 参加者，对抗复评）、Zhipu `glm-4-flash`（v1 未参加模型，复核复评）、ByteDance `Seed-OSS-36B-Instruct`（经 SiliconFlow，v1 未参加厂商，独立新厂商审稿）。复评结论：三家均自报 P0 none 且 P0_REMAINS no，DeepSeek 逐条确认 v1 的 P1 十四项全部已修且无新 P1，Zhipu 与 Seed 自报的 P1 经逐条核对分别为流程待办与降级 P2，裁决后 P0 清零、无新 P1，三家建议均为 Minor revision。

## 一、复评配置与调用记录

| 角色 | 厂商 | 模型 | Provider | 耗时 | Prompt 字符 / SHA-256 前 16 位 | completion tokens | 原始回复 | 结论 |
|---|---|---|---|---:|---:|---:|---|---|
| 对抗复评（v1 参加者） | DeepSeek | deepseek-v4-pro | deepseek | 315.0 s | 127,918 / `7f4655eb04aa7e14` | 24,266（含 reasoning 22,200） | `gateB_ridhist_v2_deepseek_raw.json` | Minor revision，P0 none，P1 none，P2 九条，P0_REMAINS no |
| 复核复评（v1 未参加模型） | Zhipu | glm-4-flash | zhipu | 193.6 s | 124,678 / `df62a1dcbb72ddaa`（重试版） | 922 | `gateB_ridhist_v2_zhipu_raw.json` | Minor revision，P0 none，P1 二条（流程待办），P2 二条，P0_REMAINS no |
| 独立新厂商审稿（v1 未参加厂商） | ByteDance | Seed-OSS-36B-Instruct | siliconflow | 74.5 s | 120,597 / `e9c2f80bf63d4aef` | 2,889（含 reasoning 1,309） | `gateB_ridhist_v2_seed_raw.json` | Minor revision，P0 none，P1 二条（裁决不成立为 P1），P2 二条，P0_REMAINS no |

- 三家调用最终均 `ok=true`、`finish_reason=stop`，分属 DeepSeek、Zhipu、ByteDance 三个厂商。ByteDance 为 v1 五家（DeepSeek、Moonshot、Zhipu、inclusionAI、Alibaba）未参加的厂商，Zhipu 本次使用 `glm-4-flash` 为 v1 未参加的模型（v1 用 GLM-5.3），满足复评至少两家独立厂商含至少一家 v1 未参加模型或厂商的要求。Prompt 含 BMC Public Health 官方 Aims & Scope 与投稿指南硬项、v0.2 研究摘要与门禁证据、匿名主稿 v0.2 全文、STROBE v2 全文、角色分工与四问。三份 prompt 存 `_src/round024_ridhist/stage3/`：`gateB_ridhist_v2_prompt_deepseek.txt`、`gateB_ridhist_v2_prompt_zhipu_r2.txt`（初版 `gateB_ridhist_v2_prompt_zhipu.txt` 保留）、`gateB_ridhist_v2_prompt_seed.txt`，meta 为 `gateB_ridhist_v2_prompts_meta.json`。
- 调用异常与重试处理：DeepSeek 首次调用以 `max_tokens` 32,000 返回 `finish_reason=length`，completion tokens 32,000 中 reasoning 31,660，正文仅 1,697 字符且截断在 Q3 中途，原样备份为 `gateB_ridhist_v2_deepseek_attempt1_truncated_raw.json`，重试将 `max_tokens` 提至 64,000 后成功（`finish_reason=stop`，24,266 tokens，9,176 字符）。Zhipu 首次调用返回 889 completion tokens 的短答，只有四问回答，无分级问题清单、无总评与 P0_REMAINS 行，原样备份为 `gateB_ridhist_v2_zhipu_attempt1_short_raw.json` 与 `gateB_ridhist_v2_zhipu_attempt1_short_text.txt`，重试在 prompt 末尾增加显式输出格式要求后成功（922 tokens，含 P0 none 与 P0_REMAINS no）。Seed 首次即成功。原始 JSON 与文本回复存阶段 3 目录，汇总元数据 `gateB_ridhist_v2_meta.json`。
- 调用脚本 `_src/round024_ridhist/stage3/build_gateB_prompt_ridhist_v2.py`、`run_gateB_vendor_ridhist.py`、`run_gateB_ridhist_v2_all.py`、`run_gateB_ridhist_v2_retry.py`、`collect_gateB_ridhist_v2_meta.py` 与 `make_zhipu_r2_prompt.py`。
- 审稿对象 v0.2 中 Gate A 逐页目检、门 C 机械记录、公开仓库、投稿包与 Additional file 1 列入后续步骤，标题页仓库 URL 为待回填标记，已在 prompt 的 VERSION NOTE 如实说明，不当作已失败，只评审科学内容、数字、报告与 scope 合规。
- 事实核对：对三家意见中可机检的指摘逐项回读 v0.2 原文核对。v0.2 全文 `first systematic audit` 0 命中，新颖性表述限定于已检索库（Background L21、L23，Limitations L265）。`completeness benchmark` 仅 1 处，位于否定句 `The ratios are therefore not a completeness benchmark or a direct estimate of under-reporting.`（Discussion L235）。`within constant definitions` 仅 1 处，位于 Methods L37，限定为 S01 至 S10 区间内变化。`crude first-to-last` 4 处（Abstract、Results、Conclusions）。Table 4 表注 L210 已写明 coverage overlap indicators 不是 completeness 或 under-reporting 估计。

## 二、四问回答摘要

### DeepSeek（对抗复评）

- Q1：贡献是对公开 RIDHIST 长序列的可复现测量审计，识别规则断点、验证算术闭合、定义同口径区间、给出 2012/13 阈值界、与 LFS 对照并报告敏感性检查，证据支持该贡献，不是真实伤害发生率或政策效应估计。
- Q2：显著优于最笨基准，分开雇员、工作者与混合口径致命比较，分解 1986/87 升幅与 2012/13 降幅，定义十段与八段同质区间，把闭合降格为内部一致性并加入 LFS 覆盖重叠指标、反事实界与敏感性检查，贡献属实质，闭合部分最弱而区间框架与外部对照承载分析。
- Q3：无实质越界，measurement system 语言为描述性，反事实依赖已声明转移假设，LFS 覆盖不作为低报，shift-share 描述性且基于派生就业，first systematic audit 已限定检索库，结论限定同口径区间，仅 `effect of the 2012/13 change` 措辞略具因果味但受假设与免责句约束。
- Q4：Borderline but likely within scope，occupational health、injury prevention 与 biostatistics and methods 均对口，非临床研究，使用公开汇总官方统计可接受，但篇幅偏长且方法导向，审稿人可能要求压缩、突出公共卫生意义并给出忽略区间会改变结论的实例。
- 问题：P0 none，P1 none，P2 九条，建议 Minor revision，P0_REMAINS no。

### Zhipu glm-4-flash（复核复评）

- Q1：对 HSE RIDHIST 表的系统测量审计，量化报告规则变化对长期趋势的影响，由断点、闭合、LFS 外对照与敏感性分析支持。
- Q2：显著优于最笨基准，包含 LFS 外对照与 2012/13 阈值反事实等适当比较，贡献属实质。
- Q3：结论强度未超出证据，稿件明写只描述公开序列、不估计真实发生率、政策效应或因果关系。
- Q4：Clear fit，主题、研究类型、数据类型、方法、地域、新颖性与格式均对口，审稿人可能要求核对数据与分析准确性、增加公共卫生政策与实践含义讨论、细化局限。
- 问题：P0 none，P1 两条（标题页仓库 URL 仍为待回填标记，Additional file 1 尚未制作），P2 两条（摘要可再精简，Discussion 可更聚焦公共卫生含义），建议 Minor revision，P0_REMAINS no。

### ByteDance Seed-OSS-36B-Instruct（独立新厂商）

- Q1：对 HSE RIDHIST 表的系统测量审计，贡献包括 10 与 8 段同口径区间、15 个规则关联断点、239/239 闭合、LFS 覆盖重叠界、2012 阈值反事实与敏感性分析，证据完全支持。
- Q2：远超最笨基准，把 15 个相邻年变化与具体规则变化关联、以同口径区间显示区间内变化小于台阶、以 LFS 作外部界、以反事实量化 2012 阈值变化占观测降幅 57% 至 94%，主分析含适当比较，贡献属实质而非数据质量清单。
- Q3：结论审慎且基于证据，长期陈述限于同口径区间、测量系统分析由闭合与规则归因支持、LFS 覆盖正确定位为重叠而非直接低报、W4 仅为完整性展示、无因果声明，仅有 first systematic audit 可能受检索范围限制的轻微保留。
- Q4：Clear fit，occupational health 重点、方法学相关性、scope 对应与 BMC 格式均合规，建议 Minor revision（扩检索、收敛 first systematic 表述）。
- 问题：P0 none，自报 P1 两条（文献检索范围与新颖性表述、W4 仍报告 composition share 58.68% 有过度归因风险），P2 两条（Figure 1 图注未显式标 crude first-to-last、建议补 coverage overlap 脚注），建议 Minor revision，P0_REMAINS no。

## 三、上一轮 P1 十四项修复确认

DeepSeek 作为 v1 对抗审稿方，逐条核对 v0.2 后确认全部十四项已修，Zhipu 与 Seed 交叉抽核未见反例。

| 编号 | 复评确认 | 核对要点 |
|---|---|---|
| P1-1 | 已修 | Results S1 段分窗：S10 内致命工作者 -1.01%（R² 0.198）、致命率 -1.72%（R² 0.385），剔疫情年 -0.96%（R² 0.213）与 -1.69%（R² 0.401），全期 1981 至 2025/26 致命率 -4.45%（R² 0.956）与 -4.61%（R² 0.962）单列 |
| P1-2 | 已修 | Methods L37 明写跨多个代码期的斜率仅为 reference only，within-definition 限于 S01 至 S10，Conclusions 改引 S10 值（致命工作者 -11.27%、非致命率 -30.48%） |
| P1-3 | 已修 | Methods L53 写明转移假设、未取整比值与公式，Results L107 补 59,256/89,205 = 0.664 与最小 LFS 比值 0.660、57% 至 94% 区间，Limitations L263 写偏倚方向 |
| P1-4 | 已修 | Results L115 与 Figure 3 图注明写 W4 依赖 16 例减少、仅作完整性图示不解释，W4 行业计数份额与 substantive 措辞已删 |
| P1-5 | 已修 | 651 至 86（-86.79%）、495 至 126（-74.55%）、651 至 126（-80.65%）在摘要、结果与结论均标 crude first-to-last comparisons，并配 6.14 个百分点差与 S10 值 |
| P1-6 | 已修 | 参考文献按首现重排 1 至 13，旧 [2] 转 [1]、旧 [3] 转 [2]、旧 [1] 转 [3]，新增 [12] RECORD 与 [13] HSE 统计指导页 |
| P1-7 | 已修 | Discussion L233 引 [13] 的 employer reporting estimated at around half 与 subsets 报告水平警示，写明相对 HSE 文档六项增量，新颖性限定已检索库，检索缺口入 Limitations L265 |
| P1-8 | 已修 | Figure 1 图注与图源改用 S01 至 S10，三幅 600 dpi 图件重绘并通过 139 项图件核验 |
| P1-9 | 已修 | Methods L49 写明 LFS 每年同时问 over-3-day 与 over-7-day，over-7-day 估计自 2003/04 起可得，比值窗 2003/04 至 2025/26 |
| P1-10 | 已修 | Methods 与 Results 说明自雇非致命块无公布率、不用于断点与趋势，仅入 Table 1 工作者合计、Table 3 闭合与 combined 指标，并给 2025/26 自雇 1,746（2.9%）与三年均值 1,776.3 |
| P1-11 | 已修 | 摘要、Methods L49、Table 4 表注 L210、Discussion L235 与 Limitations 统一 upper 与 lower 与 combined 三指标定义，写明 LFS all-worker 基准与三点均为 coverage overlap 指标，删 positive completeness 表述（仅保留否定句） |
| P1-12 | 已修 | Table 1 表注列全 S01 至 S10 起止与年数，Table 2 八段列全并注明无 (k) 段 |
| P1-13 | 已修 | Methods L53 与 Table 4 表注标明计算用未取整比值、四位仅显示，并给出预测变化与残差公式 |
| P1-14 | 已修 | Methods L37 写明不处理序列相关与结构断点，故不报告标准误、置信区间与 p 值，同口径判断看 S01 至 S10 区间变化 |

- P2 处置复核：DeepSeek 确认已采纳的 P2 改动均已落入 v0.2，未发现实质性残留问题，Zhipu 与 Seed 的核对未对 P2 处置提出异议。

## 四、新增意见逐条裁决

### P0

- DeepSeek：P0: none，P0_REMAINS: no。
- Zhipu：P0: none，P0_REMAINS: no。
- Seed：P0: none，P0_REMAINS: no。
- 裁决：复评 P0 为零，三家无分歧，满足复评 P0 清零要求。

### P1 裁决

| 提出方 | 自报 P1 | 事实核对与裁决 |
|---|---|---|
| Zhipu P1-1 | 标题页仓库 URL 仍为待回填标记 | **不成立为科学 P1，属流程待办**。v0.2 修订记录与 v1 记录 P2-1 已列为下一步：建公开仓库并匿名回读后回填标题页 URL，提交前必完成 |
| Zhipu P1-2 | Additional file 1 尚未制作 | **不成立为科学 P1，属流程待办**。方法 L35、L61 与 Figure 1 图注已引用，下一轮制作数据字典与代码本并入投稿包，提交前必完成 |
| Seed P1-1 | 文献检索范围不足，`first systematic audit` 表述过强 | **不成立为 P1**。v0.2 全文无 `first systematic audit` 字样（0 命中），新颖性主张限定于已检索库（Background L21、L23），检索缺口在 Limitations L265 明写。检索式未列出采纳为 P2-3，在 Additional file 1 或补充材料列六组检索式 |
| Seed P1-2 | W4 仍报告 composition share 58.68%，有过度归因风险 | **部分成立，降级为 P2**。v0.2 Results L115 与 Figure 3 图注已明写 W4 依赖 16 例减少、仅作完整性图示不解释，v1 所指的行业计数份额与 substantive 措辞已删（DeepSeek 复评确认 P1-4 已修）。数值分量为分解方法示例，保留并登记 P2，下一版修订时酌情加一句小样本警示 |

- 裁决：新增 P1 为零。Zhipu 两条转为提交前流程待办（公开仓库回填与 Additional file 1），Seed 两条分别不成立为 P1 与降级为 P2。

### P2 逐条裁决（去重后 13 条）

| 编号 | 提出方 | 意见摘要 | 裁决与下一步 |
|---|---|---|---|
| P2-1 | DeepSeek P2-1 | 稿件 Table 1 与 RIDHIST 原表 Table 1 同号易混 | 采纳。下一版 v0.3 凡引用原表处改称 RIDHIST Table 1 至 Table 3 或 source Table |
| P2-2 | DeepSeek P2-2 | STROBE 第 17 项 precision 标 Reported 偏高 | 部分采纳。该行已注明 No p values are reported because no inferential test is performed，下一版可把说明前移或加描述性限定 |
| P2-3 | DeepSeek P2-3 | 正文提六组检索式但未列出 | 采纳。随 Additional file 1 或单独补充材料列六组检索式与日期与库名 |
| P2-4 | DeepSeek P2-4 | `effect of the 2012/13 change` 措辞偏因果 | 采纳为 P2。下一版改 `change associated with the 2012/13 threshold change` 或等效措辞 |
| P2-5 | DeepSeek P2-5 | S6 至 S8 归入 sensitivity checks 无明确 pass 标准 | 采纳为 P2。下一版写明 S6 至 S8 为边界与外对照再现，一致性分类适用于 S1 至 S5 与 S9 的方向检查 |
| P2-6 | DeepSeek P2-6 | `Quantified magnitudes for each break` 略夸大新颖性 | 采纳为 P2。下一版改为 harmonised and documented magnitudes 等中性表述 |
| P2-7 | DeepSeek P2-7 | 主稿 10,815 词偏长 | 保留并记录。BMC Public Health 无硬性篇幅上限，下一版可把部分核验细节移入 Additional file 1，不删结果 |
| P2-8 | DeepSeek P2-8 | Table 4 Panel C services 的 LFS all-injury 474.0 应标 lower bound，Figure 2 图注残差句可更清楚 | 采纳为 P2。下一版在表内标 lower bound 并改写 Figure 2 图注句 |
| P2-9 | DeepSeek P2-9 | 仓库 URL、Additional file 1 仍待完成 | 计划内待办，同 Zhipu P1-1 与 P1-2，下一轮完成 |
| P2-10 | Zhipu P2-1 | 摘要可再精简，建议删 `We describe the published series only...` 句 | 保留。该句为不估计真实发生率、政策效应与因果关系的边界声明，删除会削弱克制表述，下一版可压缩措辞但保留语义 |
| P2-11 | Zhipu P2-2 | Discussion 可更聚焦公共卫生政策与实践含义 | 部分采纳为 P2。下一版在 Implications 前后补公共卫生监测实践联系，不改证据边界 |
| P2-12 | Seed P2-1 | Figure 1 图注未显式标 mixed comparison 为 crude first-to-last | 采纳为 P2。下一版图注补 crude first-to-last comparison 字样 |
| P2-13 | Seed P2-2 | 建议在 Results 或 Table 4 或 Figure 2 补 coverage overlap 非 under-reporting 的脚注 | 已存在，无需改动。Table 4 表注 L210、Methods L49 与 Limitations L263 均已写明 coverage overlap indicators 不是 completeness、under-reporting 或 incidence 估计 |

- P2 汇总：采纳 8 条（P2-1、P2-3、P2-4、P2-5、P2-6、P2-8、P2-9、P2-12，下一版或 Additional file 1 与投稿准备阶段落实），部分采纳或保留 4 条（P2-2、P2-7、P2-10、P2-11），已存在无需改动 1 条（P2-13）。全部 P2 不阻断投稿门禁。

## 五、四问综合

1. **贡献一句话**：三家一致认为本稿是对英国 HSE RIDHIST 1974 至 2025/26 年三张公开汇总表的可复现测量审计，量化规则断点、算术闭合、同质可比区间、LFS 覆盖重叠对照、2012/13 反事实界与 shift-share，证据支持描述性监测方法贡献，不支持真实伤害水平、政策因果或低报率估计。
2. **相对最笨合理基准的增量**：三家一致认为显著优于直接引用 651 与 126 的混合比较、把 1,263.99% 或 -28.87% 当趋势、把表内合计当外部验证。DeepSeek 指出闭合部分最弱而区间框架与外部对照承载分析，Seed 认为远超基准，Zhipu 认为贡献实质。
3. **结论是否超出证据**：三家一致认为没有实质性越界。DeepSeek 仅指出 `effect of the 2012/13 change` 措辞略具因果味并已列 P2，Seed 对文献检索范围与 W4 数值展示有轻微保留，均经裁决落 P2 或流程待办，v1 的四类越界（跨口径斜率误置、反事实 most 与转移假设、W4 过度解读、LFS 覆盖术语）均已修复并经复核。
4. **目标刊是否接收**：DeepSeek 判 Borderline but likely within scope，Zhipu 与 Seed 判 Clear fit，三家建议均为 Minor revision。共同要求是完成公开仓库并回填标题页 URL、制作 Additional file 1、提交前再读官网指南（503 已记录），无科学层面阻断。

## 六、待修项与下一步

- **P0**：零（三家自报 none 且 P0_REMAINS no，无分歧）。
- **P1**：v1 十四项经 DeepSeek 逐条复核全部已修，无新 P1（Zhipu 两条为流程待办，Seed 两条经裁决不成立为 P1 或降级 P2）。
- **P2**：去重后 13 条，采纳 8 条、部分采纳或保留 4 条、已存在 1 条，均不阻断投稿门禁，留待 v0.3 提交版与 Additional file 1 制作时落实。
- **下一步**：复测 Springer Nature 入口（恢复即提交 Fire Technology v0.5 或 JOMT v3），仍 503 则制作 v0.2 校样 DOCX 与 PDF 并跑门 A 逐页目检与门 C 机械检查，建公开仓库匿名回读后回填 Title Page 仓库 URL，制作 Additional file 1（数据字典、代码本与检索式），重建投稿包后提交 BMC Public Health。
- 本次未改 `Manuscript_draft_v0.2.md`、`Title_Page_BMCPublicHealth.md`、`STROBE_checklist_en_v2_BMCPublicHealth.md`、数字溯源与对账、`figures/`、阶段 1 与阶段 2 文件、`results_stage2.json`、18 个面板、`创新性评估.md`、`阶段3_推进计划_20261228.md`、`stage3_input_manifest.json`、Fire Technology v0.5 与 JOMT v3 文件、其他候选目录、投稿包、公开仓库、投稿锁、投稿台账、看板、`PENDING.md`、期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。JOMT 与 Fire Technology 的 Springer Nature 门户阻塞属外部服务故障，当轮开始复测一次，未重复推飞书。
