"""Test 23: a made-up job for the rehearsal. Everything in it is synthetic. Usage: python3 make_rehearsal_t23.py K62.json OUT.json"""
import json, sys
import numpy as np
q = json.load(open(sys.argv[1]))["survey"]["qubits"]
get = (lambda i: q[str(i)]) if isinstance(q, dict) else (lambda i: q[i])
n = 156
e01 = np.array([get(i)["P1_given_0"] for i in range(n)]); e10 = np.array([get(i)["P0_given_1"] for i in range(n)])
rng = np.random.default_rng(23001)
bias = (e01 - e10) / 2 + rng.normal(0, 0.006, n)          # the formula plus an independent part
pos = []
for rep in (1, 2, 3, 4):
    for circ, shots, p in (("S0", 12500, e01), ("S1", 12500, 1 - e10), ("SH", 70000, np.clip(0.5 + bias, 0, 1))):
        pos.append(dict(circuit=circ, repeat=rep, shots=shots, ones={str(i): int(v) for i, v in enumerate(rng.binomial(shots, p))}))
pub = {str(i): dict(prob_meas1_prep0=get(i)["published"]["prob_meas1_prep0"], prob_meas0_prep1=get(i)["published"]["prob_meas0_prep1"]) for i in range(n)}
del pub["7"]                                                 # one qubit with no published values
json.dump(dict(backend="ibm_fez", job_id="made-up-for-the-rehearsal", qubits_read=list(range(n)), positions=pos, published=pub,
               note="synthetic: the 15 October survey's measured errors as the truth, a made-up bias, the 15 October published table"),
          open(sys.argv[2], "w"), indent=0)
