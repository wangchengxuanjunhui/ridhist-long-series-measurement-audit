# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md")
t = p.read_text(encoding="utf-8")
entry = (
    "- 2026-12-28 17:58 ｜ 论文流水线轮次（自动事件）A 车道：先复测 Springer Nature 投稿门户，"
    "submission.springernature.com、submission.nature.com（两条投稿路径）、link.springer.com 17:27 与 17:54 "
    "两轮本地 HEAD 均 HTTP 503（外部服务故障未缓解，未多路径空转、未重复推飞书、未投稿、未上锁）。"
    "按上一轮下一步进入 round-024 候选 2（英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计）阶段 3 "
    "门 B 首轮五家不同厂商独立对抗审稿并完成逐条裁决：新建 `_src/round024_ridhist/stage3/build_gateB_prompt_ridhist_v1.py` "
    "生成五份匿名 prompt（含 BMC Public Health Aims & Scope 与投稿指南硬项、研究摘要与门禁证据、主稿 v0.1 全文 "
    "61,855 字节 SHA-256 f3933ee5… 与 STROBE v1 全文 24,680 字节 95674796…，身份词 0 命中，prompt 109,049 至 "
    "110,197 字符，meta `gateB_ridhist_v1_prompts_meta.json`），`run_gateB_vendor_ridhist.py` 与 "
    "`run_gateB_ridhist_v1_all.py` 并行调用五家：DeepSeek deepseek-v4-pro（对抗，211.9 s，9,900 字符，15,866 tokens）、"
    "Moonshot Kimi-K2.6（独立对抗，773.3 s，10,539 字符，22,829 tokens）、Zhipu GLM-5.3（复核兼对抗，1,192.0 s，"
    "14,155 字符，75,887 tokens）、inclusionAI Ling-flash-2.0（独立对抗，74.7 s，9,256 字符，2,590 tokens）、"
    "Alibaba Qwen3.6-35B-A3B（独立对抗，108.4 s，7,877 字符，7,261 tokens），五家均 ok=true 且 finish_reason=stop，"
    "原始 JSON 与文本存阶段 3 目录，汇总 `gateB_ridhist_v1_meta.json`（5,829 字节 3d3552ce…）。"
    "`collect_gateB_ridhist_v1_meta.py` 收取回复并落盘，`gateB_v1_fact_checks.py` 对 Table 2 编码、S1 斜率窗口、"
    "反事实比值取整、W4 行业份额、引用首现顺序、图例标签、Figure 3 与 Additional file 1 引用、LFS 年表口径逐项复核"
    "（输出 `gateB_v1_fact_checks_output.txt`）。裁决结果：DeepSeek、Kimi、GLM 三家自报 P0 none 且 P0_REMAINS no，"
    "Ling 自报 P0 两项（2012/13 阈值归因含混、LFS 比较被标为低报）与 Qwen 自报 P0 两项（LFS 比值被称 completeness "
    "benchmark、自引 4/11 占 36%）经逐条核对均不成立为 P0，裁决后 P0 为零，五家均判 Major revision 或 Borderline。"
    "形成 P1 十四项（S1 致命率斜率窗口错标并补算 2014/15 至 2025/26 剔除疫情年 -1.00% 与全期 -4.45 到 -4.61 分列、"
    "跨口径斜率误置于 within constant definitions、2012/13 反事实转移假设与 57% 至 94% 范围及观察成分比 0.664、"
    "删除 W4 行业份额 106.25% 与 substantive 措辞、首尾致命比较标 crude 并配 S10 值、按首现重排引用编号旧 2 转 1 "
    "旧 3 转 2 旧 1 转 3、读 HSE 说明定位增量、统一图 1 标号 S01 至 S10 并重绘、补 LFS over-3-day 口径与 2003/04 起点、"
    "补自雇块口径说明、LFS 覆盖指标定义与术语改写、列全 S01 至 S10 并注 Table 2 无 (k) 段、注明未取整比值与反事实公式、"
    "补描述性回归推断边界）与 P2 二十七项（采纳 21、并入 P1 一条、保留 2、不成立 2、部分采纳 1、流程待办 1）。"
    "新建 `对抗自审_BMCPublicHealth_v1.md`（30,783 字节，SHA-256 e02e63d928a24017…，含审稿配置与原始记录、"
    "四问回答摘要、P0 裁决、P1 与 P2 逐条处理表、四问综合、待修项与下一步），三项门禁通过：writing_check 通过"
    "（15,830 字，引号 0 对、破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0（18,222 字），"
    "writing-gate PASS_WITH_WARN（AI 率 52.9 low，防御性 7 处均为 Limitations 引用，AI 腔 0，无阻断项），"
    "日志与汇总 `gateB_ridhist_v1_record_gates_log.json` 存 `_src/round024_ridhist/stage3/`。未改 "
    "`Manuscript_draft_v0.1.md`（f3933ee5…）、Title Page、STROBE v1、数字溯源与对账、阶段 1 与 2 文件、"
    "`results_stage2.json`、18 个面板、`figures/` 11 个文件、创新性评估、推进计划、`stage3_input_manifest.json`、"
    "Fire Technology v0.5 与 JOMT v3 文件、其他候选目录、投稿包、公开仓库、投稿锁、投稿台账、看板、`PENDING.md`、"
    "期刊登记表与退稿处理车道文件，未投稿，未上锁，未推飞书。下一步：复测 Springer Nature 入口，恢复即提交 "
    "Fire Technology v0.5 或 JOMT v3，仍 503 则按 P1 十四项与 P2 各条修出 v0.2（先备份 v0.1，补读 HSE 统计说明与 "
    "2 条非 BMC 文献核实，重绘 Figure 1 并重跑图件、STROBE、数字对账与门禁），随后 Gate B v2 复评（至少 2 家含至少 "
    "1 家新厂商）确认 P0 清零。无新增硬阻塞。"
)
if "gateB_ridhist_v1" not in t:
    p.write_text(t.rstrip("\n") + "\n" + entry + "\n", encoding="utf-8", newline="\n")
    print("appended", len(entry))
else:
    print("already present")
print("lines now", len(p.read_text(encoding="utf-8").splitlines()))
