"""Test 23, Mantri's desk check before the hash (17 December 2026, UTC). Synthetic jobs only.
The asymmetries are the 15 October survey's measured values (Kickoff 62, public file). Usage:
  python3 desk-check-t23-mantri.py PATH/k62-peak-check.json
"""
import json, sys
import numpy as np

N_S, N_H = 50_000, 280_000

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse_t23 as A
def statistic(b, pred, const):
    return np.mean(np.abs(b - pred)) - np.mean(np.abs(b - const))

def word(b, pred):
    r = A.reading(b, pred)
    return r["word"], r["D"], r["interval_95"][0], r["interval_95"][1]

def both(b, pred):
    r = A.twice(np.arange(len(b)), b, pred)
    return r["all"]["word"], r["without_it"]["word"]

def job(rng, e01, e10, bias_true):
    s0 = rng.binomial(N_S, e01) / N_S; s1 = rng.binomial(N_S, e10) / N_S
    h = rng.binomial(N_H, np.clip(0.5 + bias_true, 0, 1)) / N_H
    return (s0 - s1) / 2, h - 0.5

q = json.load(open(sys.argv[1]))["survey"]["qubits"]
get = (lambda i: q[str(i)]) if isinstance(q, dict) else (lambda i: q[i])
n = 156
e01 = np.array([get(i)["P1_given_0"] for i in range(n)]); e10 = np.array([get(i)["P0_given_1"] for i in range(n)])
p01 = np.array([get(i)["published"]["prob_meas1_prep0"] for i in range(n)]); p10 = np.array([get(i)["published"]["prob_meas0_prep1"] for i in range(n)])
a_true, a_pub = (e01 - e10) / 2, (p01 - p10) / 2
print("15 October: median |measured asymmetry| %.4f; median |published asymmetry| %.4f" % (np.median(np.abs(a_true)), np.median(np.abs(a_pub))))
rng = np.random.default_rng(23999)
cases = {
 "1 the formula holds": lambda: a_true,
 "2 the bias is the asymmetries dealt to other qubits": lambda: rng.permutation(a_true),
 "3 no bias at all": lambda: np.zeros(n),
 "4 the formula plus an independent part, sd 0.006": lambda: a_true + rng.normal(0, 0.006, n),
 "5 the formula plus an independent part, sd 0.02": lambda: a_true + rng.normal(0, 0.02, n),
 "6 half the formula": lambda: a_true / 2,
}
for name, f in cases.items():
    tally = {}; flag = 0
    for _ in range(100):
        a_hat, b = job(rng, e01, e10, f())
        w, w2 = both(b, a_hat)
        tally[w] = tally.get(w, 0) + 1; flag += (w != w2)
    print(name, "|", {k: tally[k] for k in sorted(tally)}, "| one qubit decides:", flag)
# the published table of 15 October set against a bias that follows the measured asymmetry
tally = {}
for _ in range(100):
    a_hat, b = job(rng, e01, e10, a_true)
    w = word(b, a_pub)[0]; tally[w] = tally.get(w, 0) + 1
print("7 the formula holds; the prediction is 15 October's published table |", tally)
