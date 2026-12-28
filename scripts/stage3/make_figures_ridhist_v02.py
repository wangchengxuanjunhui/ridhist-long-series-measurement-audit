#!/usr/bin/env python3
"""Create the three main figures for the HSE RIDHIST long-series measurement audit.

All values are read directly from the frozen stage-2 panels and results_stage2.json.
Outputs 600-dpi PNG and TIFF at 170 mm width, one source-data CSV per figure,
figure_captions.md and figure_sources.json in the stage-3 figures directory.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import NullFormatter
from PIL import Image

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE2 = ROOT / "论文流水线" / "阶段2-B-RIDDOR长序列测量审计"
STAGE3 = ROOT / "论文流水线" / "阶段3-B-RIDDOR长序列测量审计"
OUT = STAGE3 / "figures"
OUT.mkdir(parents=True, exist_ok=True)

with open(STAGE2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)

W_MM = 170.0
TARGET_W_PX = 4016  # 170 mm at 600 dpi

BLUE = "#0072B2"
ORANGE = "#E69F00"
VERMILION = "#D55E00"
GREEN = "#009E73"
GREY = "#7F7F7F"
LIGHT_BLUE = "#9ECAE1"
LIGHT_ORANGE = "#F6D58E"
LIGHT_GREY = "#E8E8E8"
DARK = "#1A1A1A"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 8.2,
        "axes.labelsize": 8.4,
        "xtick.labelsize": 7.0,
        "ytick.labelsize": 7.0,
        "legend.fontsize": 6.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.8,
        "lines.linewidth": 1.4,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
    }
)


def read_csv(name: str) -> list[dict[str, str]]:
    with open(STAGE2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def normalize_width(path: Path, target_w: int = TARGET_W_PX) -> None:
    im = Image.open(path)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    w, h = im.size
    if w > target_w:
        new_h = int(round(h * target_w / w))
        im = im.resize((target_w, new_h), Image.Resampling.LANCZOS)
    elif w < target_w:
        canvas = Image.new("RGB", (target_w, h), "white")
        canvas.paste(im, ((target_w - w) // 2, 0))
        im = canvas
    if path.suffix.lower() == ".png":
        im.save(path, dpi=(600, 600), optimize=True)
    else:
        im.save(path, dpi=(600, 600), compression="tiff_lzw")


def save(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUT / f"{stem}.png", dpi=600, bbox_inches="tight", pad_inches=0.04)
    fig.savefig(
        OUT / f"{stem}.tif",
        dpi=600,
        bbox_inches="tight",
        pad_inches=0.04,
        pil_kwargs={"compression": "tiff_lzw", "dpi": (600, 600)},
    )
    plt.close(fig)
    normalize_width(OUT / f"{stem}.png")
    normalize_width(OUT / f"{stem}.tif")


def write_csv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def num(s: str):
    s = (s or "").strip()
    return float(s) if s != "" else None


# ---------------------------------------------------------------------------
# Load panels and verify against results_stage2.json headline
# ---------------------------------------------------------------------------
t1 = read_csv("annual_table1_fatal.csv")
t2 = read_csv("annual_table2_public.csv")
t3 = read_csv("annual_table3_nonfatal.csv")
intervals = read_csv("comparability_intervals.csv")
lfs = read_csv("external_lfs_annual_panel.csv")
shifts = read_csv("shift_share_summary_panel.csv")
robs = read_csv("robustness_summary_panel.csv")
breaks = read_csv("break_episode_panel.csv")

H = R["headline"]
assert len(t1) == 52 and len(t3) == 52 and len(t2) == 45
assert len(intervals) == 18 and len(lfs) == 26 and len(shifts) == 4 and len(robs) == 9
assert len(breaks) == 15

years = [r["year"] for r in t1]
assert [r["year"] for r in t3] == years
assert years[0] == "1974" and years[-1] == "2025/26"
idx = {y: i for i, y in enumerate(years)}
X = np.arange(len(years))

emp = [num(r["fatal_employees"]) if r["year"] in years[:7] else np.nan for r in t1]
wrk = [num(r["fatal_workers"]) if r["workers_series_available"] == "1" else np.nan for r in t1]
fatal_emp_all = [num(r["fatal_employees"]) for r in t1]
public = [np.nan] * len(years)
for r in t2:
    public[idx[r["year"]]] = num(r["total_public"])
nonfatal = [num(r["employee_total"]) for r in t3]
nf_rate = [num(r["rate_employee_total"]) for r in t3]

# panel vs headline cross-checks (fail loudly if the frozen stage-2 inputs disagree)
assert fatal_emp_all[0] == H["table1_fatal_employees_1974"] == 651
assert wrk[idx["1981"]] == H["table1_fatal_workers_1981"] == 495
assert wrk[idx["2025/26"]] == H["table1_fatal_workers_2025_26"] == 126
assert public[idx["1996/97"]] == H["table2_public_1996_97"] == 367
assert public[idx["2014/15"]] == H["table2_public_2014_15"] == 127
assert nonfatal[idx["1985"]] == H["table3_nonfatal_1985"] == 13175
assert nonfatal[idx["1986/87"]] == H["table3_nonfatal_1986_87"] == 179706
assert nonfatal[idx["2011/12"]] == H["table3_nonfatal_2011_12"] == 111299
assert nonfatal[idx["2012/13"]] == H["table3_nonfatal_2012_13"] == 79166
assert nonfatal[idx["2014/15"]] == H["table3_nonfatal_2014_15"] == 75919
assert nonfatal[idx["2025/26"]] == H["table3_nonfatal_2025_26"] == 58298
assert nf_rate[idx["2025/26"]] == H["table3_rate_2025_26"] == 203

BREAK_YEARS = ["1981", "1986/87", "1996/97", "2012/13", "2014/15"]
BREAK_IDX = [idx[y] for y in BREAK_YEARS]


def shade_intervals(ax, applies: str, label_ids: bool = False) -> None:
    ivs = [r for r in intervals if r["applies_to"] == applies]
    narrow_count = 0
    for k, r in enumerate(ivs):
        i0, i1 = idx[r["start_year"]], idx[r["end_year"]]
        if k % 2 == 0:
            ax.axvspan(i0 - 0.5, i1 + 0.5, color=LIGHT_GREY, alpha=0.75, lw=0, zorder=0)
        if label_ids:
            yy = 0.028
            if i1 - i0 <= 0:
                yy = 0.028 if narrow_count % 2 == 0 else 0.070
                narrow_count += 1
            ax.text(
                (i0 + i1) / 2.0,
                yy,
                "S" + r["interval_id"][1:],
                transform=ax.get_xaxis_transform(),
                ha="center",
                va="bottom",
                fontsize=5.2,
                color="#5A5A5A",
                zorder=1,
            )


def draw_break_lines(ax) -> None:
    for b in BREAK_IDX:
        ax.axvline(b, color="#8C8C8C", lw=0.55, ls=(0, (2.2, 2.0)), zorder=1)


# ---------------------------------------------------------------------------
# Figure 1 - three annual series with comparable-interval shading
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(3, 1, figsize=(6.69, 8.05), sharex=True)
fig.subplots_adjust(hspace=0.16, left=0.11, right=0.985, top=0.975, bottom=0.073)
ax1, ax2, ax3 = axes

# Panel A: fatal injuries to workers
shade_intervals(ax1, "Table1_Table3", label_ids=True)
draw_break_lines(ax1)
ax1.plot(
    X[:7], emp[:7], color=BLUE, lw=1.3, ls=(0, (3.0, 2.0)), marker="o", ms=3.1,
    mfc="white", mec=BLUE, mew=0.9, zorder=3,
    label="Employees only, 1974–1980 (open circles)",
)
ax1.plot(
    X[7:], wrk[7:], color=BLUE, lw=1.5, marker="o", ms=2.6, mfc=BLUE, mec=BLUE, zorder=3,
    label="Workers (employees + self-employed), 1981–2025/26",
)
ax1.axvline(idx["1981"], color=BLUE, lw=0.8, ls="--", alpha=0.75, zorder=2)
ax1.annotate(
    "1974: 651\n(employees only)", xy=(0, 651), xytext=(1.2, 705),
    fontsize=5.9, color=DARK, ha="left", va="bottom",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax1.annotate(
    "1981: 495", xy=(idx["1981"], 495), xytext=(8.6, 600),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax1.annotate(
    "2025/26: 126\n(−74.55% since 1981)", xy=(idx["2025/26"], 126), xytext=(42.0, 235),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax1.set_ylim(0, 810)
ax1.set_yticks([0, 200, 400, 600])
ax1.set_ylabel("Fatal injuries\nto workers")
ax1.legend(loc="upper right", frameon=False, handlelength=2.2, borderaxespad=0.3)
ax1.text(-0.085, 1.02, "A", transform=ax1.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

# Panel B: public fatalities
shade_intervals(ax2, "Table2")
draw_break_lines(ax2)
ax2.plot(X, public, color=VERMILION, lw=1.5, marker="o", ms=2.5, mfc=VERMILION, mec=VERMILION, zorder=3)
ax2.annotate(
    "1996/97: 367\nrailway deaths included", xy=(idx["1996/97"], 367), xytext=(idx["1996/97"] - 10.5, 335),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax2.annotate(
    "2014/15: 127\nrailway suicides removed;\nCQC deaths excluded from 2015/16",
    xy=(idx["2014/15"], 127), xytext=(idx["2014/15"] + 1.8, 250),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax2.set_ylim(0, 470)
ax2.set_yticks([0, 100, 200, 300, 400])
ax2.set_ylabel("Fatal injuries\nto members of the public")
ax2.text(-0.085, 1.02, "B", transform=ax2.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

# Panel C: non-fatal injuries to employees (log scale)
shade_intervals(ax3, "Table1_Table3")
draw_break_lines(ax3)
ax3.plot(X, nonfatal, color=GREEN, lw=1.5, marker="o", ms=2.5, mfc=GREEN, mec=GREEN, zorder=3)
ax3.set_yscale("log")
ax3.annotate(
    "1981: 12,316\nmajor-injury-only\nbasis (−95.14%)", xy=(idx["1981"], 12316), xytext=(0.2, 16500),
    fontsize=5.7, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax3.annotate(
    "1986/87: 179,706\nover-3-day reporting introduced (+1,263.99%)",
    xy=(idx["1986/87"], 179706), xytext=(14.5, 560000),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax3.annotate(
    "2012/13: 79,166\nthreshold changed\nfrom over 3 to over 7 days (−28.87%)",
    xy=(idx["2012/13"], 79166), xytext=(19.5, 21500),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax3.annotate(
    "2014/15–2025/26:\n−23.21%", xy=(idx["2014/15"], 75919), xytext=(43.2, 93000),
    fontsize=5.9, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
ax3.set_ylim(8.0e3, 9.5e5)
ax3.set_yticks([1e4, 2e4, 5e4, 1e5, 2e5, 5e5])
ax3.set_yticklabels(["10,000", "20,000", "50,000", "100,000", "200,000", "500,000"])
ax3.yaxis.set_minor_formatter(NullFormatter())
ax3.set_ylabel("Reported non-fatal\ninjuries (employees, log scale)")
ax3.set_xlabel("Reporting year")
ax3.text(-0.085, 1.02, "C", transform=ax3.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

tick_years = ["1974", "1981", "1986/87", "1991/92", "1996/97", "2001/02", "2006/07", "2011/12", "2016/17", "2021/22", "2025/26"]
ax3.set_xticks([idx[y] for y in tick_years])
ax3.set_xticklabels(tick_years, rotation=35, ha="right")
ax3.set_xlim(-0.8, 51.8)

fig.savefig(OUT / "Figure1_RIDDOR_long_series.png", dpi=600, bbox_inches="tight", pad_inches=0.04)
fig.savefig(
    OUT / "Figure1_RIDDOR_long_series.tif", dpi=600, bbox_inches="tight", pad_inches=0.04,
    pil_kwargs={"compression": "tiff_lzw", "dpi": (600, 600)},
)
plt.close(fig)
normalize_width(OUT / "Figure1_RIDDOR_long_series.png")
normalize_width(OUT / "Figure1_RIDDOR_long_series.tif")

rows1 = []
iv_lookup = {}
for r in intervals:
    if r["applies_to"] == "Table1_Table3":
        for y in years[idx[r["start_year"]] : idx[r["end_year"]] + 1]:
            iv_lookup[y] = "S" + r["interval_id"][1:]
for i, y in enumerate(years):
    rows1.append(
        [
            y,
            iv_lookup[y],
            "" if fatal_emp_all[i] is None else int(fatal_emp_all[i]),
            "" if np.isnan(wrk[i]) else int(wrk[i]),
            "" if np.isnan(public[i]) else int(public[i]),
            int(nonfatal[i]),
            "" if nf_rate[i] is None else f"{nf_rate[i]:g}",
        ]
    )
write_csv(
    OUT / "Figure1_source.csv",
    ["year", "interval_id", "table1_fatal_employees", "table1_fatal_workers", "table2_public", "table3_nonfatal_employee_total", "table3_rate_employee_total"],
    rows1,
)

# ---------------------------------------------------------------------------
# Figure 2 - LFS coverage bounds (A) and 2012/13 counterfactual bounds (B)
# ---------------------------------------------------------------------------
fig, (axA, axB) = plt.subplots(1, 2, figsize=(6.69, 4.15), gridspec_kw={"width_ratios": [1.0, 1.05], "wspace": 0.80})
fig.subplots_adjust(left=0.085, right=0.985, top=0.93, bottom=0.35)

xl = np.arange(len(lfs))
lower = [float(r["coverage_indicator_lower_pct"]) for r in lfs]
upper = [float(r["coverage_indicator_upper_pct"]) for r in lfs]
assert lower[-1] == R["external_lfs"]["summary"]["latest_2025_26"]["ratio_lower_pct"] == 28.5
assert upper[-1] == R["external_lfs"]["summary"]["latest_2025_26"]["ratio_upper_pct"] == 40.2

axA.fill_between(xl, lower, upper, color=LIGHT_BLUE, alpha=0.55, lw=0, zorder=1)
axA.plot(xl, upper, color=BLUE, lw=1.5, zorder=3, label="Upper coverage indicator: all reported non-fatal injuries")
axA.plot(xl, lower, color=ORANGE, lw=1.5, zorder=3, label="Lower coverage indicator: over-threshold component only")
axA.axvline(11.5, color="#4D4D4D", lw=0.8, ls="--", zorder=2)
axA.text(11.75, 2.2, "Threshold change (2012/13)", ha="left", va="bottom", fontsize=5.6, color=DARK)

m_over3 = R["external_lfs"]["summary"]["over3_era_2000_01_to_2011_12"]["ratio_upper_mean_pct"]
m_over7 = R["external_lfs"]["summary"]["over7_era_2012_13_to_2025_26"]["ratio_upper_mean_pct"]
assert m_over3 == 47.4 and m_over7 == 46.2
axA.plot([0, 11], [m_over3, m_over3], color=BLUE, lw=0.8, ls=(0, (4.0, 2.5)), alpha=0.8, zorder=2)
axA.plot([12, 25], [m_over7, m_over7], color=BLUE, lw=0.8, ls=(0, (4.0, 2.5)), alpha=0.8, zorder=2)
axA.annotate(
    "2025/26: 40.2% upper indicator\n28.5% lower indicator",
    xy=(25, 40.2), xytext=(13.0, 13.0),
    fontsize=5.7, color=DARK, ha="left", va="center",
    arrowprops=dict(arrowstyle="-", lw=0.55, color="#5A5A5A"),
)
axA.set_ylim(0, 82)
axA.set_yticks([0, 20, 40, 60, 80])
axA.set_xlim(-0.6, 25.6)
xt = [0, 3, 6, 9, 12, 15, 18, 21, 25]
axA.set_xticks(xt)
axA.set_xticklabels([lfs[i]["year"] for i in xt], rotation=38, ha="right", fontsize=6.2)
axA.set_ylabel("Coverage overlap indicator\n(% of LFS self-reported estimate)")
axA.set_xlabel("Reporting year")
handles_A = [
    Line2D([0], [0], color=BLUE, lw=1.5, label="Upper coverage indicator: all reported non-fatal injuries"),
    Line2D([0], [0], color=ORANGE, lw=1.5, label="Lower coverage indicator: over-threshold component only"),
    Line2D([0], [0], color=BLUE, lw=0.8, ls=(0, (4.0, 2.5)), label="Era mean upper indicator (47.4% / 46.2%)"),
]
axA.legend(handles=handles_A, loc="upper center", bbox_to_anchor=(0.46, -0.30), frameon=False, fontsize=5.5, handlelength=1.9, labelspacing=0.32)
axA.text(-0.155, 1.03, "A", transform=axA.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

sc = R["counterfactual"]["threshold_2012_13"]["scenarios"]
assert len(sc) == 4
cf_vals = [float(r["counterfactual_value"]) for r in read_csv("counterfactual_bounds_panel.csv") if r["break_year"] == "2012/13"]
assert all(abs(a - b) < 1e-6 for a, b in zip(cf_vals, [s["counterfactual_2011_12"] for s in sc]))
obs0 = sc[0]["observed_2012_13"]
assert obs0 == 79166
ys = np.arange(len(sc))[::-1]
cf_labels = ["CF-01 min ratio", "CF-02 median ratio", "CF-03 max ratio", "CF-04 recent ratio"]
axB.axvline(obs0, color=VERMILION, lw=0.9, ls="--", zorder=2)
axB.text(obs0 - 400, 3.62, "Observed 2012/13 = 79,166", rotation=90, ha="right", va="top", fontsize=5.4, color=VERMILION)
for y, s, lab in zip(ys, sc, cf_labels):
    v = s["counterfactual_2011_12"]
    axB.plot([obs0, v], [y, y], color=GREY, lw=0.8, zorder=2)
    axB.plot(v, y, marker="o", ms=4.2, color=BLUE, zorder=3)
    axB.text(
        v + 450, y,
        f"{v:,.1f}\npred {s['predicted_change_pct']:+.2f}%; residual {s['residual_pct']:+.2f}%",
        fontsize=5.3, va="center", ha="left", color=DARK, linespacing=1.15,
    )
axB.set_yticks(ys)
axB.set_yticklabels(cf_labels, fontsize=6.4)
axB.set_xlim(76200, 111000)
axB.set_ylim(-0.55, 3.75)
axB.set_xticks([80000, 90000, 100000, 110000])
axB.set_xticklabels(["80,000", "90,000", "100,000", "110,000"])
axB.set_xlabel("Simulated reported non-fatal injuries, 2011/12")
axB.text(-0.20, 1.03, "B", transform=axB.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

fig.savefig(OUT / "Figure2_LFS_coverage_counterfactual.png", dpi=600, bbox_inches="tight", pad_inches=0.04)
fig.savefig(
    OUT / "Figure2_LFS_coverage_counterfactual.tif", dpi=600, bbox_inches="tight", pad_inches=0.04,
    pil_kwargs={"compression": "tiff_lzw", "dpi": (600, 600)},
)
plt.close(fig)
normalize_width(OUT / "Figure2_LFS_coverage_counterfactual.png")
normalize_width(OUT / "Figure2_LFS_coverage_counterfactual.tif")

rows2 = []
for i, r in enumerate(lfs):
    rows2.append(["A", "lower_bound", r["year"], r["lfs_definition"], lower[i]])
    rows2.append(["A", "upper_bound", r["year"], r["lfs_definition"], upper[i]])
rows2.append(["A", "upper_era_mean", "2000/01-2011/12", "over-3-day", m_over3])
rows2.append(["A", "upper_era_mean", "2012/13-2025/26", "over-7-day", m_over7])
for s in sc:
    rows2.append(["B", "counterfactual_2011_12", s["scenario_id"], s["variant"], s["counterfactual_2011_12"]])
    rows2.append(["B", "observed_2012_13", s["scenario_id"], s["variant"], s["observed_2012_13"]])
    rows2.append(["B", "predicted_change_pct", s["scenario_id"], s["variant"], s["predicted_change_pct"]])
    rows2.append(["B", "residual_pct", s["scenario_id"], s["variant"], s["residual_pct"]])
write_csv(OUT / "Figure2_source.csv", ["panel", "series", "year_or_scenario", "definition_or_variant", "value"], rows2)

# ---------------------------------------------------------------------------
# Figure 3 - shift-share shares (A) and robustness summary (B)
# ---------------------------------------------------------------------------
fig, (axC, axD) = plt.subplots(1, 2, figsize=(6.69, 3.80), gridspec_kw={"width_ratios": [1.18, 1.0], "wspace": 0.84})
fig.subplots_adjust(left=0.135, right=0.985, top=0.91, bottom=0.33)

sh = R["shift_share"]
assert len(sh) == 4
win_labels = ["W1 T3 2004/05-2011/12", "W2 T3 2014/15-2025/26", "W3 T1 2004/05-2011/12", "W4* T1 2014/15-2025/26"]
yw = np.arange(4)[::-1]
within = [w["within_share_of_delta_pct"] for w in sh]
between = [w["between_share_of_delta_pct"] for w in sh]
inter = [100.0 - a - b for a, b in zip(within, between)]
assert abs(within[0] - 94.27) < 1e-9 and abs(between[0] - 7.95) < 1e-9
assert abs(within[1] - 93.88) < 1e-9 and abs(between[3] - 58.68) < 1e-9
for y, w, b, t in zip(yw, within, between, inter):
    axC.barh(y, w, height=0.56, color=BLUE, zorder=3)
    axC.barh(y, b, left=w, height=0.56, color=ORANGE, zorder=3)
    axC.barh(y, t, left=w + b, height=0.56, color="#9E9E9E", zorder=3)
    axC.text(w / 2.0, y, f"{w:.2f}%", ha="center", va="center", fontsize=5.6, color="white")
    if b >= 20:
        axC.text(w + b / 2.0, y, f"{b:.2f}%", ha="center", va="center", fontsize=5.6, color="white")
    else:
        axC.text(102.5, y, f"between {b:.2f}%", ha="left", va="center", fontsize=5.5, color=DARK)
axC.axvline(100, color="#4D4D4D", lw=0.7, zorder=2)
axC.set_xlim(0, 142)
axC.set_ylim(-0.55, 3.55)
axC.set_yticks(yw)
axC.set_yticklabels(win_labels, fontsize=6.3)
axC.set_xticks([0, 25, 50, 75, 100])
axC.set_xlabel("Share of modelled rate decline (%)")
legend_handles = [
    Patch(color=BLUE, label="Within-industry rate"),
    Patch(color=ORANGE, label="Between-industry composition"),
    Patch(color="#9E9E9E", label="Interaction (residual to 100%)"),
]
axC.legend(handles=legend_handles, loc="upper center", bbox_to_anchor=(0.46, -0.28), ncol=2, frameon=False, fontsize=5.3, handlelength=1.2, columnspacing=0.9, handletextpad=0.4)
axC.text(-0.20, 1.03, "A", transform=axC.transAxes, fontsize=9.2, fontweight="bold", va="bottom")
fig.text(0.135, 0.015, "*W4 rests on 16 fewer deaths; shown for completeness only and not interpreted.", fontsize=5.2, color=DARK)

rb = R["robustness"]
rob_ids = [r["scenario_id"] for r in robs]
assert len(rob_ids) == 9
rob_short = [
    "S1 Pandemic exclusion",
    "S2 Revised/provisional",
    "S3 Endpoint smoothing",
    "S4 Counts vs rates",
    "S5 Excl. 1974-1980",
    "S6 Counterfactual",
    "S7 External LFS",
    "S8 Shift-share",
    "S9 Railway comparator",
]
status = [r["direction_consistent"] for r in robs]
assert status.count("yes") == 7 and status.count("partial") == 2
for i, s in enumerate(status):
    assert rb[rob_ids[i]]["direction_consistent"] == s
yr = np.arange(9)[::-1]
vals = [1.0 if s == "yes" else 0.58 for s in status]
cols = [GREEN if s == "yes" else ORANGE for s in status]
axD.barh(yr, vals, height=0.56, color=cols, zorder=3)
for y, s in zip(yr, status):
    axD.text((1.0 if s == "yes" else 0.58) + 0.035, y, "Yes" if s == "yes" else "Partial", va="center", ha="left", fontsize=5.6, color=DARK)
axD.set_xlim(0, 1.33)
axD.set_ylim(-0.6, 8.6)
axD.set_yticks(yr)
axD.set_yticklabels(rob_short, fontsize=6.2)
axD.set_xticks([])
axD.set_xlabel("Direction criterion")
axD.set_title("7 yes, 2 partial", fontsize=6.3, loc="right", pad=3, color="#333333")
axD.text(-0.36, 1.03, "B", transform=axD.transAxes, fontsize=9.2, fontweight="bold", va="bottom")

fig.savefig(OUT / "Figure3_shiftshare_robustness.png", dpi=600, bbox_inches="tight", pad_inches=0.04)
fig.savefig(
    OUT / "Figure3_shiftshare_robustness.tif", dpi=600, bbox_inches="tight", pad_inches=0.04,
    pil_kwargs={"compression": "tiff_lzw", "dpi": (600, 600)},
)
plt.close(fig)
normalize_width(OUT / "Figure3_shiftshare_robustness.png")
normalize_width(OUT / "Figure3_shiftshare_robustness.tif")

rows3 = []
for w, a, b, t in zip(sh, within, between, inter):
    rows3.append(["A", w["window_id"], f"{w['table']} {w['start_year']}-{w['end_year']}", f"{a:.2f}", f"{b:.2f}", f"{t:.2f}", "", ""])
for sid, s in zip(rob_ids, status):
    rows3.append(["B", sid, rob_short[len([r for r in rows3 if r[0] == "B"])], "", "", "", s, "1.00" if s == "yes" else "0.58"])
write_csv(
    OUT / "Figure3_source.csv",
    ["panel", "id", "label", "within_share_pct", "between_share_pct", "interaction_share_pct", "direction_consistent", "plotted_value"],
    rows3,
)

# ---------------------------------------------------------------------------
# figure_captions.md
# ---------------------------------------------------------------------------
captions = f"""# Figure captions

**Figure 1. Three long-run series from the HSE RIDHIST workbook, 1974 to 2025/26, with comparable reporting intervals and principal rule breaks.**
(A) Fatal injuries to workers. The 1974 to 1980 points (open circles, dashed line) are employees only, because the worker series including the self-employed starts in 1981; the 1974 value was 651 and the 1981 worker value was 495, falling to 126 in 2025/26 (−74.55% on the worker basis and −80.65% across the mixed 1974 to 2025/26 base). (B) Fatal injuries to members of the public, 1981 to 2025/26; public deaths rose from 86 in 1995/96 to 367 in 1996/97 when railway deaths were included, and fell from 291 in 2013/14 to 127 in 2014/15 after railway suicides were removed (with Care Quality Commission registered settings excluded from 2015/16). (C) Reported non-fatal injuries to employees on a logarithmic axis; the 1981 value of 12,316 reflects the major-injury-only basis (−95.14% from 1980), the 1986/87 value of 179,706 follows the introduction of over-3-day reporting (+1,263.99%), and the 2012/13 value of 79,166 follows the change of threshold from over 3 days to over 7 days (−28.87%); the 2014/15 to 2025/26 change was −23.21%. Light grey bands mark the ten homogeneous comparability intervals in Tables 1 and 3 (S01 to S10, labelled in panel A), and the eight Table 2 intervals are shaded in panel B. Vertical dotted lines mark five principal reporting-rule breaks (1981, 1986/87, 1996/97, 2012/13 and 2014/15). Rates, versions and code changes are documented in Additional file 1 and the source workbook.

**Figure 2. External LFS comparison and the 2012/13 threshold counterfactual bounds.**
(A) Coverage overlap indicators: reported non-fatal employee injuries as a percentage of the Labour Force Survey self-reported estimate, 2000/01 to 2025/26. The upper coverage indicator is all reported non-fatal injuries divided by the LFS estimate and the lower indicator is the over-threshold component (over-3-day through 2011/12 and over-7-day from 2012/13) divided by the LFS estimate. Mean upper coverage was 47.4% in the over-3-day era and 46.2% in the over-7-day era, and was 40.2% in 2025/26 with a lower indicator of 28.5%. (B) Counterfactual 2011/12 reported non-fatal injuries under four LFS over-7-day to over-3-day ratios (minimum 0.6596, median 0.7452, maximum 0.7941 and the 2023/24 to 2025/26 average 0.6915), giving values of 80,931.3 to 92,933.3 against the observed 2012/13 value of 79,166. Predicted changes of −27.28% to −16.50% leave residuals of −2.18% to −14.81% relative to the observed −28.87% change. The dashed vertical line marks the observed 2012/13 value.

**Figure 3. Shift-share decomposition and direction consistency of the nine robustness checks.**
(A) Share of the modelled long-run decline in published rates accounted for by the within-industry rate component, the between-industry composition component and the interaction component for four windows: W1 and W2 for Table 3 non-fatal employee rates (2004/05 to 2011/12 and 2014/15 to 2025/26) and W3 and W4 for Table 1 fatal worker rates over the same windows. The within-industry component accounted for 94.27% and 93.88% of the non-fatal rate decline. W4 (44.50% within-industry, 58.68% composition) rests on 16 fewer deaths and is shown for completeness only, not interpreted. (B) Whether each pre-specified robustness check met its direction criterion: seven checks were classified as yes (S1, S2, S5, S6, S7, S8 and S9) and two as partial (S3, 27 of 29 endpoint signs matching; S4, counts and rates agreeing in most intervals but disagreeing in S03 and S05). Bars are coloured green for yes and amber for partial.
"""
cap_path = OUT / "figure_captions.md"
cap_path.write_text(captions, encoding="utf-8")

# ---------------------------------------------------------------------------
# figure_sources.json
# ---------------------------------------------------------------------------
fig_meta = []
for stem, csv_name in [
    ("Figure1_RIDDOR_long_series", "Figure1_source.csv"),
    ("Figure2_LFS_coverage_counterfactual", "Figure2_source.csv"),
    ("Figure3_shiftshare_robustness", "Figure3_source.csv"),
]:
    png = OUT / f"{stem}.png"
    tif = OUT / f"{stem}.tif"
    with Image.open(png) as im:
        wp, hp = im.size
        dpi_png = im.info.get("dpi")
    with Image.open(tif) as im:
        wt, ht = im.size
        dpi_tif = im.info.get("dpi")
    csvp = OUT / csv_name
    fig_meta.append(
        {
            "figure": stem,
            "png": {
                "file": png.name,
                "bytes": png.stat().st_size,
                "sha256": sha256_file(png),
                "width_px": wp,
                "height_px": hp,
                "dpi": [float(x) for x in dpi_png] if dpi_png else None,
            },
            "tif": {
                "file": tif.name,
                "bytes": tif.stat().st_size,
                "sha256": sha256_file(tif),
                "width_px": wt,
                "height_px": ht,
                "dpi": [float(x) for x in dpi_tif] if dpi_tif else None,
            },
            "source_csv": csvp.name,
            "source_csv_bytes": csvp.stat().st_size,
            "source_csv_sha256": sha256_file(csvp),
            "source_json": "阶段2-B-RIDDOR长序列测量审计/results_stage2.json",
        }
    )

sources = {
    "figures": fig_meta,
    "source_results_sha256": sha256_file(STAGE2 / "results_stage2.json"),
    "captions_sha256": sha256_file(cap_path),
    "captions_bytes": cap_path.stat().st_size,
    "generated_by": "make_figures_ridhist_v02.py",
    "generated_script_sha256": sha256_file(Path(__file__)),
}
with open(OUT / "figure_sources.json", "w", encoding="utf-8") as fh:
    json.dump(sources, fh, ensure_ascii=False, indent=2)

print("figures written to", OUT)
for f in fig_meta:
    print(f["figure"], f["png"]["width_px"], "x", f["png"]["height_px"], "png dpi", f["png"]["dpi"], "tif dpi", f["tif"]["dpi"])
print("captions bytes", cap_path.stat().st_size)
print("sources written", (OUT / "figure_sources.json").stat().st_size)
