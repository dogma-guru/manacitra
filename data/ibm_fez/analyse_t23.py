"""Test 23: the analysis, fixed with the rule. Mantri, 17 December 2026 (UTC).

It reads one job's counts file and writes one card. It names no cause for anything it reads.

Usage
  python3 analyse_t23.py COUNTS.json CARD.json

COUNTS.json holds:
  "backend": "ibm_fez"; "job_id": a string; "qubits_read": a list of whole numbers;
  "positions": a list, in the order run, each {"circuit": "S0" | "S1" | "SH", "repeat": a whole number,
      "shots": a whole number, "ones": {"<qubit>": the number of shots that read 1 on that qubit}};
  "published": {"<qubit>": {"prob_meas1_prep0": a number, "prob_meas0_prep1": a number}}, the table in
      force when the job was submitted. A qubit with no entry, or a missing value, is left out of the
      published reading only.

For each qubit read, over all positions of the job:
  e01 = ones in the S0 shots / S0 shots;   e10 = zeros in the S1 shots / S1 shots;
  a   = (e01 - e10) / 2, the measured asymmetry;
  b   = ones in the SH shots / SH shots - 1/2, the bias.
The reading of a prediction p of b, over a set of qubits:
  c = the median of b over the set, computed once;
  D = mean |b - p| - mean |b - c|;
  10,000 resamples of the set with replacement, numpy.random.default_rng(23301).integers(0, n, (10000, n)),
  D recomputed on each with c kept; the interval is numpy.percentile of those at 2.5 and 97.5.
  BETTER THAN A CONSTANT if the interval's upper end is below 0; WORSE THAN A CONSTANT if its lower
  end is above 0; NOT SEPARATED FROM A CONSTANT otherwise. The ends are compared with 0 as computed.
Each reading is made twice: on every qubit of its set, and with the qubit of largest |b| left out
(the lowest numbered if two are equal). Where the two words differ, the card says ONE QUBIT DECIDES.
"""
import json
import math
import sys

import numpy as np

BOOT, SEED = 10_000, 23301
RESIDUAL_FLOOR = 0.005
WORDS = ("BETTER THAN A CONSTANT", "WORSE THAN A CONSTANT", "NOT SEPARATED FROM A CONSTANT")


class Refused(Exception):
    pass


def reading(b, p):
    b, p = np.asarray(b, float), np.asarray(p, float)
    n = len(b)
    if n < 10:
        return dict(word="NOT READ", why=f"{n} qubits; ten are needed", n=n)
    c = float(np.median(b))
    D = float(np.mean(np.abs(b - p)) - np.mean(np.abs(b - c)))
    idx = np.random.default_rng(SEED).integers(0, n, size=(BOOT, n))
    d = np.mean(np.abs(b[idx] - p[idx]), axis=1) - np.mean(np.abs(b[idx] - c), axis=1)
    lo, hi = (float(v) for v in np.percentile(d, [2.5, 97.5]))
    word = WORDS[0] if hi < 0 else WORDS[1] if lo > 0 else WORDS[2]
    return dict(word=word, n=n, constant=c, mae_prediction=float(np.mean(np.abs(b - p))), mae_constant=float(np.mean(np.abs(b - c))),
                D=D, interval_95=[lo, hi])


def ranks(x):
    x = np.asarray(x, float)
    order = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(x, y):
    rx, ry = ranks(x), ranks(y)
    sx, sy = rx - rx.mean(), ry - ry.mean()
    den = math.sqrt(float(sx @ sx) * float(sy @ sy))
    return float(sx @ sy) / den if den > 0 else None


def slope(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    sx = x - x.mean()
    den = float(sx @ sx)
    return float(sx @ (y - y.mean())) / den if den > 0 else None


def twice(qubits, b, p):
    """The reading on every qubit of the set, and with the qubit of largest |b| left out."""
    b, p = np.asarray(b, float), np.asarray(p, float)
    out = dict(all=reading(b, p), spearman=spearman(p, b) if len(b) > 2 else None, slope_of_b_on_prediction=slope(p, b) if len(b) > 2 else None)
    if len(b) >= 2:
        k = int(np.argmax(np.abs(b)))            # the first of equals, and the qubits are in rising order
        keep = np.arange(len(b)) != k
        out.update(left_out=int(qubits[k]), without_it=reading(b[keep], p[keep]),
                   spearman_without_it=spearman(p[keep], b[keep]) if keep.sum() > 2 else None,
                   slope_without_it=slope(p[keep], b[keep]) if keep.sum() > 2 else None)
        out["one_qubit_decides"] = bool(out["all"]["word"] != out["without_it"]["word"])
    return out


def whole(v, what):
    if not isinstance(v, int) or isinstance(v, bool) or v < 0:
        raise Refused(f"{what} is not a whole number")
    return v


def load(path):
    def no_twice(pairs):
        d = {}
        for k, v in pairs:
            if k in d:
                raise Refused(f"the key {k!r} is given twice")
            d[k] = v
        return d
    try:
        with open(path) as fh:
            return json.load(fh, object_pairs_hook=no_twice)
    except (OSError, ValueError) as e:
        raise Refused(f"the counts file cannot be read as JSON: {e}")


def analyse(c):
    if not isinstance(c, dict) or c.get("backend") != "ibm_fez" or not isinstance(c.get("job_id"), str) or not c["job_id"]:
        raise Refused("the counts file does not name ibm_fez and a job id")
    qubits = c.get("qubits_read")
    if not isinstance(qubits, list) or not qubits or sorted(set(qubits)) != qubits or not all(isinstance(q, int) and not isinstance(q, bool) and q >= 0 for q in qubits):
        raise Refused("qubits_read is not a rising list of distinct whole numbers")
    pos = c.get("positions")
    if not isinstance(pos, list) or not pos:
        raise Refused("no positions")
    ones = {k: np.zeros(len(qubits), dtype=np.int64) for k in ("S0", "S1", "SH")}
    shots = {k: 0 for k in ones}
    per_repeat = {}
    for i, p in enumerate(pos):
        if not isinstance(p, dict) or p.get("circuit") not in ones:
            raise Refused(f"position {i} names no circuit of S0, S1, SH")
        n = whole(p.get("shots"), f"position {i}'s shots")
        o = p.get("ones")
        if n == 0 or not isinstance(o, dict) or set(o) != {str(q) for q in qubits}:
            raise Refused(f"position {i} does not give ones for exactly the qubits read")
        v = np.array([whole(o[str(q)], f"position {i}'s ones") for q in qubits], dtype=np.int64)
        if (v > n).any():
            raise Refused(f"position {i} has more ones than shots")
        ones[p["circuit"]] += v
        shots[p["circuit"]] += n
        if p["circuit"] == "SH":
            r = whole(p.get("repeat"), f"position {i}'s repeat")
            a, m = per_repeat.get(r, (np.zeros(len(qubits), dtype=np.int64), 0))
            per_repeat[r] = (a + v, m + n)
    if not all(shots.values()):
        raise Refused("a circuit of S0, S1, SH has no shots")
    e01 = ones["S0"] / shots["S0"]
    e10 = 1 - ones["S1"] / shots["S1"]
    a = (e01 - e10) / 2
    b = ones["SH"] / shots["SH"] - 0.5
    r = b - a
    se = np.sqrt((0.5 + b) * (0.5 - b) / shots["SH"] + (e01 * (1 - e01) / shots["S0"] + e10 * (1 - e10) / shots["S1"]) / 4)
    pub = c.get("published") if isinstance(c.get("published"), dict) else {}
    a_pub, has = [], []
    for q in qubits:
        e = pub.get(str(q))
        ok = isinstance(e, dict) and all(isinstance(e.get(k), (int, float)) and not isinstance(e.get(k), bool) and math.isfinite(e[k]) and 0 <= e[k] <= 1
                                         for k in ("prob_meas1_prep0", "prob_meas0_prep1"))
        has.append(ok)
        a_pub.append((e["prob_meas1_prep0"] - e["prob_meas0_prep1"]) / 2 if ok else float("nan"))
    a_pub, has = np.array(a_pub), np.array(has)
    qa = np.array(qubits)
    card = dict(test=23, backend="ibm_fez", job_id=c["job_id"], qubits_read=len(qubits), shots=shots,
                measured=twice(qa, b, a),
                published=twice(qa[has], b[has], a_pub[has]) if has.sum() >= 2 else dict(all=dict(word="NOT READ", why="fewer than two qubits have published values")),
                qubits_with_no_published_values=[int(q) for q in qa[~has]],
                beside=dict(median_abs_bias=float(np.median(np.abs(b))), median_abs_measured_asymmetry=float(np.median(np.abs(a))),
                            median_abs_published_asymmetry=float(np.median(np.abs(a_pub[has]))) if has.any() else None,
                            residuals_beyond_0p005_and_3_se=int(np.sum((np.abs(r) > RESIDUAL_FLOOR) & (np.abs(r) > 3 * se))),
                            largest_change_of_b_between_repeats=None),
                per_qubit=[dict(qubit=int(q), e01=float(e01[i]), e10=float(e10[i]), a=float(a[i]), b=float(b[i]), residual=float(r[i]), se=float(se[i]),
                                a_published=float(a_pub[i]) if has[i] else None) for i, q in enumerate(qubits)])
    if len(per_repeat) >= 2:
        B = np.array([v / m - 0.5 for v, m in (per_repeat[k] for k in sorted(per_repeat))])
        span = B.max(axis=0) - B.min(axis=0)
        k = int(np.argmax(span))
        card["beside"]["largest_change_of_b_between_repeats"] = dict(qubit=int(qubits[k]), change=float(span[k]))
    return card


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 1
    try:
        card, code = analyse(load(argv[1])), 0
    except Refused as e:
        card, code = dict(test=23, word="INPUT REFUSED", why=str(e)), 2
    card["versions"] = dict(python=sys.version.split()[0], numpy=np.__version__)
    with open(argv[2], "w") as fh:
        json.dump(card, fh, indent=1, allow_nan=False)
    if code:
        print("INPUT REFUSED:", card["why"])
    else:
        for k in ("measured", "published"):
            x = card[k]
            print(k, "|", x["all"].get("word"), "| D", x["all"].get("D"), x["all"].get("interval_95"), "| without qubit", x.get("left_out"), ":",
                  x.get("without_it", {}).get("word"), "| one qubit decides:", x.get("one_qubit_decides"), "| spearman", x.get("spearman"), "slope", x.get("slope_of_b_on_prediction"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
