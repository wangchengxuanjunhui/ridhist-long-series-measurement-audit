# -*- coding: utf-8 -*-
"""Append the stage-2 RIDHIST round line to PROGRESS.md."""
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
PROGRESS = BASE / "论文流水线" / "PROGRESS.md"
now = datetime.now().strftime("%Y-%m-%d %H:%M")
line = (
    f"- {now} ｜ 论文流水线轮次（自动事件）A 车道：先复测 Springer Nature 投稿门户，submission.springernature.com、"
    "submission.nature.com、link.springer.com 与 www.springernature.com 16:47 至 16:50 本地 HEAD 均 HTTP 503"
    "（外部服务故障未缓解，未多路径空转、未重复推飞书、未投稿、未上锁）。按上一轮下一步「仍 503 则换用其他可用工作」，"
    "完成 round-024 候选 2（英国 HSE RIDHIST 报告工伤长序列 1974–2025/26 测量审计）阶段 2 数据准备、全量分析、"
    "外部对照与独立复核：新建 论文流水线/阶段2-B-RIDDOR长序列测量审计/ 与 _src/round024_ridhist/stage2/，"
    "缓存冻结 4 文件合计 1,189,296 字节（hse_ridhist.xlsx 256,597 字节 SHA 39892df118591eca2d9e44d86a4069aead362ff4b894965b0ee18d43ef8389b0 "
    "与阶段 1 一致，mismatches_vs_stage1=0，lfsinjind.xlsx 837,910 字节 261dbaa7…，lfsinjsum.xlsx 38,005 字节 f1803a55…，"
    "LFS 页面快照 56,784 字节 bb2af161…），stage2_ridhist_cache_manifest.json 1,974 字节 7fdfb8d9…；"
    "构建脚本 build_stage2_ridhist.py（ef981cd8…）78 项断言 0 失败，写出 18 个 CSV 面板合计 91,925 字节、"
    "results_stage2.json 88,760 字节 SHA d9a364c82f226a9db1e09e6210e239fd0981e261612b9a6d7109c3b95dcc25ea、"
    "build_meta.json 3,647 字节 3b497af7…；独立复核 verify_stage2_ridhist.py（2fa8635e…）用 zipfile 与 ElementTree "
    "直接解析 OOXML 重算，157 项检查 0 失败（verify_stage2_result.json 22,577 字节 c3518f0c…，0.6 秒）。"
    "核心结果：Table 1 52 年、Table 2 45 年、Table 3 雇员 52 年与自雇 45 年，法规切换 7、分类切换 5、分母切换 3，"
    "Table 1 与 Table 3 代码三元组逐年一致，10 个同质区间覆盖 52 年，Table 2 8 个区间覆盖 45 年；"
    "246 行闭合对账全部通过（Table 2 行业加总 45 年精确，Table 3 分项闭合 45 年零失败，Table 1 2012/13 起 Missing Industry 仅 2025/26 为 1）；"
    "15 个断点事件年，1981 非致命 -95.14%、1986/87 +1,263.99%（新增 over-3-day 159,011 占总增量 95.48%）、"
    "1996/97 major +68.78% 而总数 +5.50%（major 应有 17,480.0 超出 10,484.0 即 59.98%）、"
    "2011/12 至 2012/13 -28.87%（major 仅 -9.89%）、2013/14 至 2014/15 公众 -56.36%（服务业 -60.5% 占减量 103.66%）、"
    "2014/15 至 2025/26 非致命 -23.21% 率 -30.48%、2024/25 -3.97%、2025/26 -2.72%；"
    "致命 1974 雇员 651 对 2025/26 雇员 86 为 -86.79%、1981 至 2025/26 workers 495 至 126 为 -74.55%、"
    "跨口径 651 至 126 为 -80.65% 差 6.14 个百分点、致命率 -82.38%、2014/15 至 2024/25 workers 合计 1,497；"
    "LFS 外部对照覆盖上界均值 over-3-day 期 47.4% 与 over-7-day 期 46.2%，2025/26 上界 40.2% 下界 28.5% combined 41.4%"
    "（LFS over-7 145 千例对 RIDDOR 58,298），LFS over-7/over-3 比值 23 年 0.6596 至 0.7941 中位 0.7452 近三年 0.6915，"
    "2012/13 反事实界 80,931.3 至 92,933.3 例、预测 -27.28% 至 -16.50%、残差 -2.18% 至 -14.81%（近三年比值残差 -5.51%），"
    "行业三年平均 RIDDOR/LFS over-7 覆盖制造业 71.3% 建筑业 31.9% 服务业 47.1% 至 64.1% 全部 50.6%（含自雇 52.1%）；"
    "shift-share 非致命率下降行业内项占 94.27% 与 93.88%，致命 2014/15 至 2025/26 结构项 58.68% 高于行业内项 44.50%；"
    "稳健性 S1 至 S9 全部完成（剔除疫情年、剔除修订与临时年、端点平滑 27/29 同向、计数率方向 2004/05 后全部一致、"
    "剔除 1974 至 1980 斜率 -4.21 对 -4.20、ONR 上限 4.03%、铁路时期非服务业可比组对比）。"
    "五份文档 分析计划.md 与 数据字典.md 与 结果.md 与 独立复核记录.md 与 数字对账.md 全部通过 writing_check"
    "（引号 0 破折号 0 分号 0 省略号 0 AI 腔无）、gate_text FAIL 0 / WARN 0、writing-gate PASS"
    "（AI 率 46.5 与 47.8 与 41.6 与 42.4 与 46.2 low，无阻断无警告），"
    "对账脚本 reconcile_stage2_numbers.py 162 项 0 失败且 2,811 个数字 token 未匹配 0（stage2_numbers_reconciliation.json）。"
    "未改阶段 1 文件、v0.5 与 JOMT v3 稿件与投稿包与公开仓库、投稿锁、投稿台账、看板、PENDING.md、期刊登记表与退稿处理车道文件，"
    "未投稿，未上锁，未推飞书。下一步：复测 Springer Nature 入口，恢复即按填报信息表提交 Fire Technology v0.5 或 JOMT v3；"
    "仍 503 则推进本候选阶段 3（按质量标准第十三节把创新性实质自评由 35/40 补强到至少 36/40，"
    "含反事实界与 LFS 外部对照的正文融合、配图、主稿与 STROBE 适配清单，随后门 B 三家与 paper_quality_gate）。本轮无新增硬阻塞。"
)
with open(PROGRESS, "a", encoding="utf-8") as f:
    f.write(line + "\n")
print("APPENDED", len(line), "chars at", now)
