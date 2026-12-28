# -*- coding: utf-8 -*-
"""Build zhipu retry prompt (v2) with an explicit output-format requirement."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
p = HERE / "gateB_ridhist_v2_prompt_zhipu.txt"
t = p.read_text(encoding="utf-8")
add = """

IMPORTANT OUTPUT FORMAT REQUIREMENT (v2 retry): Your previous reply was too short. You MUST provide, after the four question answers:
(1) A severity-classified list of issues (P0 must-fix, P1 major revision, P2 minor), each with location and concrete fix; if none, write "P0: none" explicitly;
(2) Your overall recommendation (Accept / Minor revision / Major revision / Reject before submission);
(3) A final line exactly in the format: P0_REMAINS: yes or P0_REMAINS: no.
Verify the key numeric values listed in the role instructions before writing.
"""
out = HERE / "gateB_ridhist_v2_prompt_zhipu_r2.txt"
out.write_text(t + add, encoding="utf-8", newline="\n")
print("wrote", out, len(t + add))
