# -*- coding: utf-8 -*-
"""Append the gate B v2 round entry to 论文流水线/PROGRESS.md."""
from pathlib import Path

P = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\PROGRESS.md")
LINE = ("- 2026-12-28 18:22 ｜ 论文流水线轮次（自动事件）A 车道：先复测 Springer Nature 投稿门户，submission.springernature.com、"
        "submission.nature.com、link.springer.com/journal/10694、www.springernature.com、jomtjournal.biomedcentral.com 与 "
        "bmcpublichealth.biomedcentral.com 18:06 本地 HEAD 均 HTTP 503（外部服务故障未缓解，未多路径空转、未重复推飞书、未投稿、未上锁）。"
        "按上一轮下一步进入 round-024 候选 2（英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计）阶段 3 门 B v2 复评并完成逐条裁决："
        "新建 `_src/round024_ridhist/stage3/build_gateB_prompt_ridhist_v2.py`，以冻结的 `Manuscript_draft_v0.2.md`（70,488 字节，"
        "SHA-256 `85ea26bcb0596f1c5c01302573199a5d7e1a8a78d57da7ed642df31bd3e097ae`）与 `STROBE_checklist_en_v2_BMCPublicHealth.md`"
        "（25,895 字节，`0995360cab90f898c1ae540c8667886308448020ec0517f7ecaa6fa0f7774882`）生成三份匿名 prompt（127,918 至 120,597 字符，"
        "身份词 0 命中，meta `gateB_ridhist_v2_prompts_meta.json`），`run_gateB_ridhist_v2_all.py` 与 `run_gateB_ridhist_v2_retry.py` "
        "并行调用三家：DeepSeek deepseek-v4-pro（对抗复评，v1 参加者，315.0 s，9,176 字符，24,266 tokens）、Zhipu glm-4-flash"
        "（复核复评，v1 未参加模型，193.6 s，4,611 字符，922 tokens）、ByteDance Seed-OSS-36B-Instruct via SiliconFlow"
        "（独立新厂商，v1 未参加厂商，74.5 s，6,467 字符，2,889 tokens），三家最终均 ok=true 且 finish_reason=stop，原始 JSON 与文本存阶段 3 目录，"
        "汇总 `gateB_ridhist_v2_meta.json`。调用异常与重试：DeepSeek 首次 max_tokens 32,000 以 finish_reason=length 截断（reasoning 31,660，"
        "正文 1,697 字符），备份为 `gateB_ridhist_v2_deepseek_attempt1_truncated_raw.json` 后以 max_tokens 64,000 重试成功；Zhipu 首次仅 889 tokens "
        "短答，无分级问题清单与 P0_REMAINS 行，备份 `gateB_ridhist_v2_zhipu_attempt1_short_*` 后在 prompt 末尾加显式输出格式要求"
        "（`gateB_ridhist_v2_prompt_zhipu_r2.txt`）重试成功；Seed 首次即成功。裁决结果：三家均自报 P0 none 且 P0_REMAINS no，复评 P0 清零；"
        "DeepSeek 逐条确认 v1 的 P1 十四项全部已修（P1-1 分窗与 -0.96% 与 -1.69%、P1-2 跨口径斜率 reference only、P1-3 转移假设与 57% 至 94%、"
        "P1-4 W4 删行业份额并标不解释、P1-5 首尾比较标 crude、P1-6 文献按首现 1 至 13、P1-7 读 HSE 说明并限定检索库、P1-8 图 1 标号 S01 至 S10、"
        "P1-9 LFS 双问与 2003/04 起点、P1-10 自雇块说明、P1-11 三覆盖指标定义与删 completeness 正向表述、P1-12 列全 S01 至 S10 与无 (k) 段、"
        "P1-13 未取整比值与公式、P1-14 回归推断边界）且无新 P1（P2 九条）；Zhipu 自报 P1 两条（标题页仓库 URL 待回填、Additional file 1 待制作）"
        "经裁决为提交前流程待办，P2 两条；Seed 自报 P1 两条，其中 first systematic audit 经回读 0 命中且新颖性已限定检索库，不成立为 P1，"
        "W4 已标仅作完整性图示并删行业份额，部分成立降级 P2（P2 两条，另一条 coverage overlap 脚注已存在于 Table 4 表注 L210）。"
        "裁决后新增 P1 为零，P2 去重后 13 条（采纳 8、部分采纳或保留 4、已存在 1），均不阻断；三家建议均为 Minor revision，"
        "Q4 为 DeepSeek Borderline but likely within scope、Zhipu 与 Seed Clear fit。新建 `对抗自审_BMCPublicHealth_v2.md`（19,679 字节，"
        "SHA-256 `72b82a8629cc9c7c51fff744e65aa667d4cea36389b39c71e17f11f0b476a79a`），三项门禁通过：writing_check 通过"
        "（10,347 字，引号 0 对，破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 / WARN 0（11,855 字），writing-gate PASS_WITH_WARN"
        "（AI 率 55.3 low，7 处 limitation_marker 警告，无阻断项），日志 `gateB_ridhist_v2_record_gates_log.json` 存 `_src/round024_ridhist/stage3/`。"
        "未改 `Manuscript_draft_v0.2.md`、`Title_Page_BMCPublicHealth.md`、`STROBE_checklist_en_v2_BMCPublicHealth.md`、数字溯源与对账、"
        "`figures/` 11 个文件、阶段 1 与 2 文件、`results_stage2.json`、18 个面板、`创新性评估.md`、推进计划、`stage3_input_manifest.json`、"
        "Fire Technology v0.5 与 JOMT v3 文件、其他候选目录、投稿包、公开仓库、投稿锁、投稿台账、看板、`PENDING.md`、期刊登记表与退稿处理车道文件，"
        "未投稿，未上锁，未推飞书。下一步：复测 Springer Nature 入口，恢复即提交 Fire Technology v0.5 或 JOMT v3；仍 503 则制作 v0.2 校样 DOCX 与 PDF "
        "并跑门 A 逐页目检与门 C，建公开仓库匿名回读后回填 Title Page URL，制作 Additional file 1（数据字典与代码本与六组检索式），"
        "重建 BMC Public Health 投稿包并提交。本轮无新增硬阻塞。")

txt = P.read_text(encoding="utf-8")
if LINE[:40] in txt:
    print("already present, skip")
else:
    if not txt.endswith("\n"):
        txt += "\n"
    txt += LINE + "\n"
    P.write_text(txt, encoding="utf-8", newline="\n")
    print("appended", len(LINE), "chars")
