"""Reproduce the synthetic customer-rating column from the original 21-field CSV.
Usage: python add_customer_ratings.py <original.csv> <new.csv>
"""
import csv
import hashlib
import random
import sys
from pathlib import Path

SHA = "39ec50492f5aa3f95f6b9e99f90396d0f37c502508af0eef2b02ee9f27b8d13e"
FIELD = "оценка_клиента_из_10"
# Bounds and target in tenths, beta shape parameters and independent seeds.
CONFIG = {"Да": (60, 85, 75, 3, 2, 64101), "Нет": (80, 100, 93, 2.6, 1.4, 64102)}

def simulate(n, mode):
    lo, hi, mean, a, b, seed = CONFIG[mode]
    rng = random.Random(seed)
    # Include the exact endpoints. Correct the rounding/sampling residual in tenths.
    scores = [lo, hi] + [round(lo + (hi-lo)*rng.betavariate(a,b)) for _ in range(n-2)]
    gap = n*mean - sum(scores)
    while gap:
        i = rng.randrange(2, n)
        step = 1 if gap > 0 else -1
        if lo <= scores[i] + step <= hi:
            scores[i] += step
            gap -= step
    rng.shuffle(scores)
    assert (min(scores), max(scores), sum(scores)) == (lo, hi, n*mean)
    return [f"{x//10}.{x%10}" for x in scores]

def main(src,dst):
    if src.resolve() == dst.resolve():
        raise ValueError("Choose a separate destination to preserve the source.")
    if hashlib.sha256(src.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected the original, unchanged P641 bank-chat CSV. See README.md.")
    with src.open(encoding="utf-8-sig", newline="") as f:
        data = csv.DictReader(f)
        rows = list(data)
        fields = data.fieldnames
    assert len(rows) == 1400 and len(fields) == 21
    for mode in CONFIG:
        group = sorted((r for r in rows if r["использован_ИИ"]==mode), key=lambda r:r["chat_id"])
        assert len(group) == 700
        for r, rating in zip(group, simulate(len(group),mode),strict=True):
            r[FIELD] = rating
    with dst.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields+[FIELD])
        w.writeheader()
        w.writerows(rows)
if __name__ == "__main__":
    main(*map(Path,sys.argv[1:]))
