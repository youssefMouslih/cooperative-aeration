#!/usr/bin/env python3
"""Agreement and Cohen's kappa for the blind audit of the screening sample.

Design (the same one stated in the article): each of the three authors screens
one of the three blind parts, without seeing the assistant's decision; the
reference is the assistant's decision stored in audit_key.csv. The script
pools the three parts, so the reported figure is raw agreement and Cohen's
kappa between the authors' decisions and the assistant's.

Reads the three completed blind parts plus the key, and prints raw agreement,
Cohen's kappa for the keep/reject decision, and the confusion matrix.

Usage
-----
    python3 compute_kappa.py                     # uses the files in this folder
    python3 compute_kappa.py --dir .             # explicit folder
    python3 compute_kappa.py --selftest          # toy example, no files needed

Only rows whose reviewer_decision is non-empty are scored, so a partially
returned part is reported as such rather than silently counted as agreement.

The key (audit_key.csv) holds the decisions of the assistant that screened the
records. It must not be shown to a reviewer before the part is returned.
"""

import argparse
import csv
import os
import sys

KEEP = "keep"
REJECT = "reject"
DECISIONS = (KEEP, REJECT)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def load_key(folder):
    key = {}
    for row in read_csv(os.path.join(folder, "audit_key.csv")):
        decision = (row.get("ai_decision") or "").strip().lower()
        if decision in DECISIONS:
            key[row["record_id"]] = decision
    return key


def load_reviews(folder):
    reviews, total, blank = {}, 0, 0
    for part in ("audit_blind_part1.csv", "audit_blind_part2.csv", "audit_blind_part3.csv"):
        path = os.path.join(folder, part)
        if not os.path.exists(path):
            print(f"warning: {part} missing, skipped")
            continue
        for row in read_csv(path):
            total += 1
            decision = (row.get("reviewer_decision") or "").strip().lower()
            if decision in DECISIONS:
                reviews[row["record_id"]] = decision
            else:
                blank += 1
    return reviews, total, blank


def cohen_kappa(pairs):
    """pairs: list of (reviewer, key) with values in DECISIONS."""
    n = len(pairs)
    if n == 0:
        return None, None, {}
    agree = sum(1 for a, b in pairs if a == b)
    po = agree / n
    # confusion[a][b]
    conf = {a: {b: 0 for b in DECISIONS} for a in DECISIONS}
    for a, b in pairs:
        conf[a][b] += 1
    pe = 0.0
    for d in DECISIONS:
        row = sum(conf[d][b] for b in DECISIONS) / n
        col = sum(conf[a][d] for a in DECISIONS) / n
        pe += row * col
    kappa = 0.0 if pe == 1 else (po - pe) / (1 - pe)
    return po, kappa, conf


def report(pairs, label=""):
    if not pairs:
        print("no completed rows: nothing to score")
        return
    po, kappa, conf = cohen_kappa(pairs)
    n = len(pairs)
    print(f"\n{label}scored rows: {n}")
    print(f"raw agreement: {po:.4f}  ({sum(1 for a, b in pairs if a == b)}/{n})")
    print(f"Cohen's kappa (keep/reject): {kappa:.4f}")
    print("\nconfusion matrix  (rows = reviewer, columns = assistant)")
    print(f"{'':10s}{'keep':>8s}{'reject':>8s}")
    for a in DECISIONS:
        print(f"{a:10s}{conf[a][KEEP]:>8d}{conf[a][REJECT]:>8d}")


def selftest():
    # Toy example: 10 records, 8 agreements, 2 disagreements, known kappa.
    reviewer = ["keep"] * 5 + ["reject"] * 5
    assistant = ["keep"] * 4 + ["reject"] + ["reject"] * 4 + ["keep"]
    pairs = list(zip(reviewer, assistant))
    po, kappa, conf = cohen_kappa(pairs)
    expected_po = 0.8
    # pe = 0.5*0.5 + 0.5*0.5 = 0.5  ->  kappa = (0.8-0.5)/0.5 = 0.6
    expected_kappa = 0.6
    assert abs(po - expected_po) < 1e-9, po
    assert abs(kappa - expected_kappa) < 1e-9, kappa
    assert conf[KEEP][KEEP] == 4 and conf[REJECT][KEEP] == 1
    # perfect agreement -> kappa 1
    po2, k2, _ = cohen_kappa(list(zip(reviewer, reviewer)))
    assert abs(po2 - 1.0) < 1e-9 and abs(k2 - 1.0) < 1e-9
    # chance-level agreement -> kappa 0
    po3, k3, _ = cohen_kappa([("keep", "keep"), ("keep", "reject"),
                              ("reject", "keep"), ("reject", "reject")])
    assert abs(po3 - 0.5) < 1e-9 and abs(k3) < 1e-9, (po3, k3)
    print("selftest passed: po=0.8 kappa=0.6 on the toy file; perfect=1.0; chance=0.0")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        selftest()
        return 0

    key = load_key(args.dir)
    reviews, total, blank = load_reviews(args.dir)
    if not key:
        print("error: audit_key.csv is empty or unreadable")
        return 2
    print(f"key rows: {len(key)}   blind rows: {total}   completed: {len(reviews)}   blank: {blank}")
    missing = sorted(set(key) - set(reviews))
    if missing:
        print(f"not yet returned ({len(missing)}): {', '.join(missing[:10])}"
              + (" ..." if len(missing) > 10 else ""))
    pairs = [(reviews[rid], key[rid]) for rid in sorted(set(key) & set(reviews))]
    report(pairs)
    reasons = {}
    for part in ("audit_blind_part1.csv", "audit_blind_part2.csv", "audit_blind_part3.csv"):
        path = os.path.join(args.dir, part)
        if not os.path.exists(path):
            continue
        for row in read_csv(path):
            r = (row.get("reviewer_reason") or "").strip().upper()
            if r:
                reasons[r] = reasons.get(r, 0) + 1
    if reasons:
        print("\nreviewer reason codes:", dict(sorted(reasons.items())))
    print("\nreminder: the article reports this number only after all three authors return their parts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
