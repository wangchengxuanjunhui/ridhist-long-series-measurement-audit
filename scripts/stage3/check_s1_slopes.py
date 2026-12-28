# -*- coding: utf-8 -*-
import csv, math

p = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-RIDDOR长序列测量审计\annual_table1_fatal.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8")))


def slope(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_t = sum((y - my) ** 2 for y in ys)
    ss_r = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    return (math.exp(b) - 1) * 100, 1 - ss_r / ss_t


for label, sel in [
    ("excl pandemic", [r for r in rows if int(r["seq"]) in range(41, 53) and r["year"] not in ("2020/21", "2021/22")]),
    ("all", [r for r in rows if int(r["seq"]) in range(41, 53)]),
]:
    print(label, len(sel), sel[0]["year"], sel[-1]["year"])
    for col in ("fatal_workers", "rate_fatal_workers"):
        xs = list(range(1, len(sel) + 1))
        ys = [math.log(float(r[col])) for r in sel]
        s, r2 = slope(xs, ys)
        print(" ", col, "renumbered", round(s, 3), round(r2, 3))
        xs2 = [int(r["seq"]) for r in sel]
        s2, r22 = slope(xs2, ys)
        print(" ", col, "original_seq", round(s2, 3), round(r22, 3))
