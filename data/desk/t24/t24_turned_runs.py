"""Test 24, the desk's made-up runs: what version 5's scorer returns if the lines have turned.

EVERYTHING THIS WRITES IS SYNTHETIC. It is not a forecast and not a record.

It takes the form of test 22's hand-back (labels, spans, times) and replaces every monitor outcome
with made-up ones. Each span's two states sit where test 22's card put them, turned about the scan's
centre by TURN degrees, the scan's two lines turned with them (its phi0 is moved by the same angle).
The state switches between sweeps with each span's own duty and a correlation time of eight sweeps.
So it asks one question: with test 22's lengths, weights and duties, and only the direction changed,
which bets does the hashed scorer read? It does not say how likely any turn is.

Usage
  python3 -B t24_turned_runs.py make --t22 T22_HANDBACK --v5 V5_FOLDER --turn DEG --seed N --out NEW_FOLDER
  python3 -B t24_turned_runs.py table --t22 T22_HANDBACK --v5 V5_FOLDER --src PACKAGE/src --reps N --out TABLE.json
"""
import argparse, collections, json, math, os, sys, tempfile
sys.dont_write_bytecode = True
import numpy as np

LAG = 8.0
JOBS = {1: "m0_spans", 3: "M1", 4: "M2"}


def turned(x, y, c, deg):
    a = math.radians(deg); u, v = x - c, y - c
    return c + u * math.cos(a) - v * math.sin(a), c + u * math.sin(a) + v * math.cos(a)


def make(t22, turn, seed, out):
    rng = np.random.default_rng(seed)
    os.makedirs(out)
    card = json.load(open(f"{t22}/sandhi-v5-card-t22.json"))
    fits = json.load(open(f"{t22}/fits-t22-job2.json"))
    P = fits["jobs"]["2"]["analysis"]["fits"]["P"]["params"]
    c = P["c"]
    P["phi0_rad"] = (P["phi0_rad"] + math.radians(turn)) % (2 * math.pi)
    fits["synthetic"] = True
    json.dump(fits, open(f"{out}/fits-t22-job2.json", "w"))
    for f in ("counts-t22-job2.json", "stamps-t22.json"):
        d = json.load(open(f"{t22}/{f}")); d["synthetic"] = True
        json.dump(d, open(f"{out}/{f}", "w"))
    for job, key in JOBS.items():
        recs = card["m0_spans"] if job == 1 else [s for s in card["monitor_spans"] if s["job"] == key]
        d = json.load(open(f"{t22}/counts-t22-job{job}.json")); d["synthetic"] = True
        home = {}
        for s in d["execution_metadata"]["execution_spans"]:
            for p in s["positions"]:
                home[p] = s["span"]
        state, em = {}, {}
        for r in recs:
            st = np.empty(1000, bool); st[0] = rng.random() < r["duty"]
            for i in range(1, 1000):
                st[i] = rng.random() < r["duty"] if rng.random() < 1 - math.exp(-1 / LAG) else st[i - 1]
            state[r["span"]] = st
            em[r["span"]] = (turned(r["XH"], r["YH"], c, turn), turned(r["XL"], r["YL"], c, turn))
        arrays = {}
        for p, lab in enumerate(d["labels"]):
            if lab["block"] == "monitor":
                q = 0 if lab["quadrature"] == "X" else 1
                H, L = em[home[p]]
                prob = np.where(state[home[p]], H[q], L[q])
            else:
                prob = np.full(1000, 0.002 if lab["circuit"] == "P10" else 0.995)
            arrays[f"p{p:03d}"] = (rng.random(1000) < prob).astype(np.uint8)
            k = int(arrays[f"p{p:03d}"].sum())
            d["counts"][p] = {"0": 1000 - k, "1": k}
        json.dump(d, open(f"{out}/counts-t22-job{job}.json", "w"))
        np.savez_compressed(f"{out}/shots-t22-job{job}.npz", **arrays)
        m = json.load(open(f"{t22}/shots-t22-job{job}-meta.json")); m["synthetic"] = True
        json.dump(m, open(f"{out}/shots-t22-job{job}-meta.json", "w"))


def read(folder, V, W):
    mon = lambda j: (f"{folder}/counts-t22-job{j}.json", f"{folder}/shots-t22-job{j}.npz")
    return V.score(f"{folder}/counts-t22-job2.json", f"{folder}/fits-t22-job2.json", "2", mon(3), mon(4), mon(1), f"{folder}/stamps-t22.json", W, np)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("make", "table"))
    for k in ("--t22", "--v5", "--src", "--out"):
        ap.add_argument(k)
    ap.add_argument("--turn", type=float); ap.add_argument("--seed", type=int); ap.add_argument("--reps", type=int)
    a = ap.parse_args()
    if a.mode == "make":
        make(a.t22, a.turn, a.seed, a.out); return
    sys.path[:0] = [a.v5, a.src]
    import score_sandhi_v5 as V
    from manacitra import wait as W
    rows = []
    for turn in [0, 10, 20, 40, 60, 80, 90, 100, 120, 140, 160, 180] + [-2, -4, -6, -8, -10, -12, -14, -20, -28, -60, -80, -100]:
        words = {k: collections.Counter() for k in ("bet_3_1_direction", "bet_3_2_duty", "bet_3_3_gap", "section_4_M0")}
        n_read, apart = [], None
        for r in range(a.reps):
            with tempfile.TemporaryDirectory() as t:
                make(a.t22, turn, [24000, turn + 360, r], t + "/x")
                card = read(t + "/x", V, W)
            for k in words:
                words[k][card[k]["word"]] += 1
            n_read.append(sum(s["read"] for s in card["monitor_spans"])); apart = card["scan"]["y_apart"]
        rows.append(dict(turn_deg=turn, high_line_deg=None, scan_lines_apart_in_Y=round(apart, 3), scan_usable=card["scan"]["usable"],
                         mean_spans_read_of_6=sum(n_read) / len(n_read), words={k: dict(v) for k, v in words.items()}))
        rows[-1].pop("high_line_deg")
        print(json.dumps(rows[-1]), flush=True)
    json.dump(dict(synthetic=True, reps=a.reps, numpy=np.__version__, rows=rows), open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
