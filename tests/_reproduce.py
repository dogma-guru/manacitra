# Copyright 2026 Dogma LLC
# SPDX-License-Identifier: Apache-2.0
"""The acceptance bar: recompute archived statistics from the archived counts and compare them, field by field.

What is compared is listed in tests/expected_fields.json, not inferred: for each case, every archived field it
recomputes, by its path in the data file, with the path of the recomputed value where the two differ (a rename). What
is not compared is listed, with a reason each, in tests/excluded_fields.json. tests/test_field_inventory.py checks
that every field of every data file is in exactly one of the two.

The comparison is strict (Amendment A4, R3). A listed field fails when it is missing on either side; when its type
differs (a number against None, a string or a list; a list of another length; a dictionary with other keys); when a
recomputed number is not finite; or when the difference exceeds the tolerance, 10⁻⁶ for every field but the seeded
resampling fields, which tests/expected_fields.json marks one by one ("compare"; Amendments A7 and A8).

Each case returns its headline rows (name, archived, reproduced) and the comparison of every listed field, as
(absolute difference, path); a failure of any other kind is reported as an infinite difference with the reason in the
path. Used by tests/test_reproduction.py and tools/acceptance_table.py.
"""

from __future__ import annotations

import json
import math
from datetime import datetime
from functools import cache
from pathlib import Path

import _reuse_runs as reuse
import numpy as np

from manacitra import archive as ar
from manacitra import stats
from manacitra.verdicts import leave_one_out, persistence_analysis

HERE = Path(__file__).resolve().parent
TOL = 1e-6
INF = float("inf")

#: The seeded resampling fields, whose draws come from numpy's random generators (Amendment A7, the author's ruling of
#: 7 October 2026). numpy does not keep a generator's stream the same across versions, and a multinomial draw can turn
#: on the last bit of a probability, which differs between platforms. Each such field is marked in
#: tests/expected_fields.json, on the field itself (Amendment A8, R6: a mark, not a pattern on the name, so that no
#: field is relaxed without someone deciding so):
#: * "compare": "resampled-shots", an interval that also resamples shots (multinomial draws, 2,000 per interval), is
#:   compared at 10⁻³; the largest difference seen between platforms is 3.2·10⁻⁴, below a 2,000-draw percentile's own
#:   Monte Carlo error;
#: * "compare": "resampled-bootstrap", Kickoff 42's bootstrap SDs (binomial draws), which match on every platform with
#:   numpy 2.5, the runs' version, is compared at 10⁻⁶ there and named as not compared under an older numpy.
#: Every other field is compared at 10⁻⁶, everywhere.
COMPARE_MODES = ("resampled-shots", "resampled-bootstrap")
RESAMPLED_SHOTS_TOL = 1e-3
RESAMPLED_BOOT_NUMPY = (2, 5)


def _numpy_at_least(version) -> bool:
    return tuple(int(x) for x in np.__version__.split(".")[:2]) >= version


def resampling_rule(diff: float, path: str, mode: str | None, numpy_ok: bool | None = None) -> tuple[float, str]:
    """A compared leaf under its field's mark: a "resampled-shots" field within 10⁻³ counts as agreeing (difference 0,
    the measured difference named in the path); a "resampled-bootstrap" field under a numpy older than 2.5 is not
    compared (difference 0, the reason in the path). An unmarked field is compared as it is, whatever its name. A
    difference that is infinite (a missing field, a type change, a value that is not finite) is never relaxed."""
    if diff == INF or mode is None:
        return diff, path
    if mode == "resampled-shots" and diff <= RESAMPLED_SHOTS_TOL:
        return 0.0, f"{path} (seeded resampling: compared at 1e-3, difference {diff:.3g})"
    ok = _numpy_at_least(RESAMPLED_BOOT_NUMPY) if numpy_ok is None else numpy_ok
    if mode == "resampled-bootstrap" and not ok:
        return 0.0, f"{path} (seeded bootstrap: not compared under numpy {np.__version__}; compared under 2.5 or later)"
    return diff, path


# --------------------------------------------------------------------------- the inventory
def load_inventory() -> dict:
    inv = json.loads((HERE / "expected_fields.json").read_text())
    if inv["tolerance"] != TOL:
        raise ValueError(f"expected_fields.json states tolerance {inv['tolerance']}, the comparison uses {TOL}")
    for case, groups in inv["cases"].items():
        for g in groups:
            for field, opt in g["fields"].items():
                if set(opt) - {"as", "compare"}:
                    raise ValueError(
                        f"{case}: {g['file']}: {field}: unknown option {sorted(set(opt) - {'as', 'compare'})}"
                    )
                if opt.get("compare", COMPARE_MODES[0]) not in COMPARE_MODES:
                    raise ValueError(f"{case}: {g['file']}: {field}: unknown compare mark {opt['compare']!r}")
    return inv


def load_exclusions() -> dict:
    return json.loads((HERE / "excluded_fields.json").read_text())


def split(path: str) -> list:
    return [int(p[1:-1]) if p.startswith("[") else p for p in path.split("/") if p]


def get(tree, path: str):
    """The value at a path ('archived/analysis/S1/r_split_A/pearson', '[3]' for a list index). KeyError if absent."""
    for part in split(path):
        try:
            tree = tree[part]
        except (KeyError, IndexError, TypeError):
            raise KeyError(path) from None
    return tree


def _is_number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _is_list(v) -> bool:
    return isinstance(v, (list, tuple, np.ndarray))


def _kind(v) -> str:
    if v is None:
        return "None"
    if isinstance(v, (bool, np.bool_)):
        return "bool"
    if _is_number(v):
        return "number"
    if isinstance(v, str):
        return "string"
    if _is_list(v):
        return "list"
    if isinstance(v, dict):
        return "dictionary"
    return type(v).__name__


def leaf_diffs(mine, archived, path="", out=None):
    """Compare a recomputed value with an archived one, strictly, as (absolute difference, path) per leaf.

    Dictionaries must have the same keys and lists the same length; a key on one side only, a type that differs, or a
    recomputed number that is not finite is reported as an infinite difference, with the reason in the path."""
    out = [] if out is None else out
    km, ka = _kind(mine), _kind(archived)
    if km != ka:
        out.append((INF, f"{path} (type: recomputed {km}, archived {ka})"))
    elif km == "dictionary":
        for k in mine:
            if k not in archived:
                out.append((INF, f"{path}.{k} (missing on the archived side)"))
        for k in archived:
            if k not in mine:
                out.append((INF, f"{path}.{k} (missing on the recomputed side)"))
            else:
                leaf_diffs(mine[k], archived[k], f"{path}.{k}", out)
    elif km == "list":
        if len(mine) != len(archived):
            out.append((INF, f"{path} (length {len(mine)} against {len(archived)})"))
        for i, (a, b) in enumerate(zip(mine, archived)):
            leaf_diffs(a, b, f"{path}[{i}]", out)
    elif km == "number":
        if not math.isfinite(float(mine)):
            out.append((INF, f"{path} (recomputed value {float(mine)} is not finite)"))
        elif not math.isfinite(float(archived)):
            out.append((INF, f"{path} (archived value {float(archived)} is not finite)"))
        else:
            out.append((abs(float(mine) - float(archived)), path))
    elif km in ("bool", "string"):
        out.append(
            (0.0 if mine == archived else INF, path if mine == archived else f"{path} ({mine!r} against {archived!r})")
        )
    elif km == "None":
        out.append((0.0, f"{path} (None on both sides)"))
    else:
        out.append((INF, f"{path} (cannot compare {km})"))
    return out


def compare(case: str, recomputed: dict, docs: dict) -> list:
    """Every field the inventory lists for this case: the archived value (from docs, the data files as loaded) against
    the recomputed one (from recomputed, keyed by file in the same way), strictly."""
    leaves = []
    for g in load_inventory()["cases"][case]:
        f = g["file"]
        for field, opt in g["fields"].items():
            where = f"{f}: {field}"
            try:
                a = get(docs[f], field)
            except KeyError:
                leaves.append((INF, f"{where} (missing in the archived file)"))
                continue
            try:
                m = get(recomputed[f], opt.get("as", field))
            except KeyError:
                leaves.append((INF, f"{where} (missing on the recomputed side, as {opt.get('as', field)})"))
                continue
            leaves += [resampling_rule(d, p, opt.get("compare")) for d, p in leaf_diffs(m, a, where)]
    return leaves


def _is_array(v) -> bool:
    return _is_list(v) and all(_is_number(x) or x is None or (_is_list(x) and _is_array(x)) for x in v)


def data_fields(doc, path=()):
    """Every field of a data file, as a path: a scalar, or a list of numbers (or of lists of numbers) taken whole.
    Dictionaries and other lists are descended into."""
    if isinstance(doc, dict):
        for k, v in doc.items():
            yield from data_fields(v, (*path, str(k)))
    elif _is_list(doc) and not _is_array(doc):
        for i, v in enumerate(doc):
            yield from data_fields(v, (*path, f"[{i}]"))
    else:
        yield "/".join(path)


def _rows(build) -> list:
    """The headline rows. If an archived field they show is missing or of another type, one row says so; the field
    comparison names the field."""
    try:
        return build()
    except (KeyError, IndexError, TypeError):
        return [("headline rows", "an archived field they show is missing or of another type", "see the comparison")]


def _pearson(d):
    return d["pearson"]


def _hours(t0: str, t1: str) -> float:
    def t(s):
        return datetime.fromisoformat(s.replace("Z", "+00:00"))

    return (t(t1) - t(t0)).total_seconds() / 3600


# --------------------------------------------------------------------------- the cases
def clear_caches() -> None:
    """Forget every recomputed case, so the next call loads the data again (the mutation tests use it)."""
    for fn in (
        k31,
        k31_baseline,
        k32,
        k31_map,
        k33,
        k36,
        k36_persistence,
        k34b,
        k34b_after_the_fact,
        k37_recomputed,
        k37,
        k37_after_the_fact,
        k35_recomputed,
        k35,
        k38,
        k40_stage1,
        k40_stage2,
        k40_stage3,
        k40_placement,
        k40_map,
        k40_after_the_fact,
        k40_payoff,
        k40_inputs,
        k41_today,
        k41_map,
        k41_payoff,
        k41_inputs,
        k41_partB,
        k42_scan,
        k42_day1,
        k42_day2,
        k42_after_the_fact,
        k42_inputs,
        reuse_doc,
        k43_map,
        k43_run_recomputed,
        k44_recomputed,
        k45_recomputed,
        k46_recomputed,
        k47_recomputed,
        k48_recomputed,
        k49_recomputed,
        k50_recomputed,
        k51_recomputed,
        k52_recomputed,
        k53_recomputed,
        k54_recomputed,
        k55_recomputed,
        k56_recomputed,
        k57_recomputed,
        k58_recomputed,
        k59_recomputed,
        k61_recomputed,
        k62_recomputed,
        t9_recomputed,
        t10_recomputed,
        t11_recomputed,
    ):
        fn.cache_clear()


@cache
def k31(processor):
    f = ar.fez_or_kingston(processor)
    m, s = f["k31-map"], f["k29-settle"]
    prev = ar.previous_k_for(m, s)
    an = ar.map_from_record(m, prev_k=prev)
    an["S4"].update(
        {
            "hours_since_previous_run": _hours(s["timestamps"]["running"], m["timestamps"]["running"]),
            "previous_run_utc": s["timestamps"]["running"],
        }
    )
    P = ar.p11_table(m)
    loo = leave_one_out(
        P,
        m["order"],
        x=m["published_at_submission"] and [r["x"] for r in m["published_at_submission"]],
        seed=m["meta"].get("permutation_seed", 31),
        prev_k=prev,
        shots=m["meta"]["shots_per_circuit"],
    )
    robustness = {
        "dropped_pair": m["pairs"][loo["dropped_index"]],
        "r_split_A": loo["S1"]["r_split_A"],
        "r_AB": loo["S2"]["r_AB"],
        "p_AB": loo["S2"]["p_one_sided"],
        "r_Ax": loo["S3"]["r_Ax"],
        "r_AB_given_x": loo["S3"]["r_AB_given_x"],
        "S4": loo["S4"]["r_vs_previous"],
        "verdict_rule_applied": loo["verdict"]["verdict"],
    }
    file = f"{processor}/k31-map.json"
    leaves = compare(
        f"Kickoff 31, {processor}",
        {file: {"archived": {"analysis": an, "robustness": robustness}, "per_circuit_P11": P.tolist()}},
        {file: m},
    )
    arch = m["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", arch["verdict"], an["verdict"]["verdict"]),
            ("r_split(k_A)", _pearson(arch["S1"]["r_split_A"]), _pearson(an["S1"]["r_split_A"])),
            ("r_AB", _pearson(arch["S2"]["r_AB"]), _pearson(an["S2"]["r_AB"])),
            ("p(r_AB), one-sided", arch["S2"]["p_one_sided"], an["S2"]["p_one_sided"]),
            ("r_Ax", _pearson(arch["S3"]["r_Ax"]), _pearson(an["S3"]["r_Ax"])),
            ("r_AB.x", arch["S3"]["r_AB_given_x"], an["S3"]["r_AB_given_x"]),
            ("mean k_A", arch["mean_kA"], an["mean_kA"]),
            (
                "S4: r against the settling run",
                _pearson(arch["S4"]["r_vs_5_october"]),
                _pearson(an["S4"]["r_vs_previous"]),
            ),
        ]
    )
    return rows, leaves


@cache
def k31_baseline(processor):
    """Kickoff 29's settling run (its own analysis, recomputed from its P(11) table) and Kickoff 31's step 0."""
    s = ar.fez_or_kingston(processor)["k29-settle"]
    b = ar.settle_baseline(s)
    settle = ar.settle_analysis(s)
    file = f"{processor}/k29-settle.json"
    leaves = compare(
        f"Kickoff 29 settling run and Kickoff 31 step 0, {processor}",
        {file: {"archived": {**settle, "k31_baseline": b}}},
        {file: s},
    )
    arch, a = s["archived"]["k31_baseline"], s["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("settling verdict", a["verdict"], settle["analysis"]["verdict"]),
            ("settling mean d", a["mean_d"], settle["analysis"]["mean_d"]),
            ("settling z", a["z"], settle["analysis"]["z"]),
            ("baseline r_split", _pearson(arch["r_split"]), _pearson(b["r_split"])),
            ("baseline r(k, x)", _pearson(arch["r_k_x"]), _pearson(b["r_k_x"])),
        ]
    )
    return rows, leaves


@cache
def k32(processor):
    f = ar.fez_or_kingston(processor)
    m, i = f["k31-map"], f["k32-isolation"]
    iso = ar.isolation_analysis(i, m["pairs"], m["archived"]["analysis"]["kA"])
    an31 = k31_map(processor)
    k31_of = {tuple(p): (an31["kA"][j], an31["kB"][j]) for j, p in enumerate(m["pairs"])}
    selection = {
        side: [
            {"kA_31": k31_of[tuple(r["pair"])][0], "kB_31": k31_of[tuple(r["pair"])][1]} for r in i["selection"][side]
        ]
        for side in ("worst6", "best6")
    }
    recomputed = {"archived": {"analysis": dict(iso)}, "selection": selection, "per_circuit_P11": ar.isolation_p11(i)}
    rows16 = [r for r in iso["rows"] if tuple(r["pair"]) == (16, 23)]
    if rows16:  # ibm_kingston archived the worst pair of its map on its own line
        r = rows16[0]
        recomputed["archived"]["analysis"]["pair_16_23"] = {
            "kD": r["kD"],
            "kA31": k31_of[(16, 23)][0],
            "kS": r["kS"],
            "delta": r["delta"],
            "se_delta": r["se_delta"],
        }
    file = f"{processor}/k32-isolation.json"
    leaves = compare(f"Kickoff 32, {processor}", {file: recomputed}, {file: i})
    arch = i["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", arch["verdict"], iso["verdict"]),
            ("Gap_D", arch["gap_D"], iso["gap_D"]),
            ("Gap_S", arch["gap_S"], iso["gap_S"]),
            ("F", arch["F"], iso["F"]),
        ]
    )
    return rows, leaves, iso


@cache
def k31_map(processor):
    f = ar.fez_or_kingston(processor)
    m, s = f["k31-map"], f["k29-settle"]
    return ar.map_from_record(m, prev_k=ar.previous_k_for(m, s))


@cache
def k33(processor):
    f = ar.fez_or_kingston(processor)
    iso = k32(processor)[2]
    p, i = f["k33-payoff"], f["k32-isolation"]
    pay = ar.payoff_from_record(p, iso["kD_all27"], iso["L_D_all27"], ar.workload_ideal(), shots_interval=True)
    pay["kickoff32_job"] = i["meta"]["job_id"]
    pay["hours_since_kickoff32_job"] = _hours(i["timestamps"]["running"], p["timestamps"]["running"])
    file = f"{processor}/k33-payoff.json"
    leaves = compare(f"Kickoff 33, {processor}", {file: {"archived": {"analysis": pay}}}, {file: p})
    arch = p["archived"]["analysis"]
    c, ca = pay["correlations"]["W"], arch["correlations"]["W"]
    rows = _rows(
        lambda: [
            ("verdict", arch["verdict"], pay["verdict"]["verdict"]),
            ("G (top 8 by map minus top 8 by x)", arch["gains"]["k_prior"]["G"], pay["gains"]["k_prior"]["G"]),
            ("G 90% interval, low", arch["gains"]["k_prior"]["ci90"][0], pay["gains"]["k_prior"]["ci90"][0]),
            ("G 90% interval, high", arch["gains"]["k_prior"]["ci90"][1], pay["gains"]["k_prior"]["ci90"][1]),
            ("r(W, k_prior)", _pearson(ca["k_prior"]), _pearson(c["k_prior"])),
            ("partial r(W, k_prior | x)", ca["partial_k_prior_given_x"], c["partial_k_prior_given_x"]),
            ("p(partial), one-sided", ca["p_partial_one_sided"], c["p_partial_one_sided"]),
            ("mean W", arch["mean_W"], pay["mean_W"]),
        ]
    )
    return rows, leaves, pay


@cache
def k36(arm):
    file = f"simulated/k36-arm{arm}.json"
    r = ar.load(file)
    an = ar.map_from_record(r)
    recomputed = {"archived": {"analysis": an}, "per_circuit_P11": ar.p11_table(r).tolist()}
    if "r_kA_delta" in r:  # arm 2: the map against the planted error per pair
        planted = {json.dumps(d["pair"]): d["delta_rad"] for d in ar.load("simulated/k36-planted.json")["deltas"]}
        delta = [planted[json.dumps(p["qubits"])] for p in r["pairs"]]
        recomputed["r_kA_delta"] = stats.corr(an["kA"], delta)
        recomputed["r_kB_delta"] = stats.corr(an["kB"], delta)
    leaves = compare(f"Kickoff 36, arm {arm}", {file: recomputed}, {file: r})
    arch = r["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", arch["verdict"], an["verdict"]["verdict"]),
            ("r_split(k_A)", _pearson(arch["S1"]["r_split_A"]), _pearson(an["S1"]["r_split_A"])),
            ("r_AB", _pearson(arch["S2"]["r_AB"]), _pearson(an["S2"]["r_AB"])),
            ("r_Ax", _pearson(arch["S3"]["r_Ax"]), _pearson(an["S3"]["r_Ax"])),
            ("r_AB.x", arch["S3"]["r_AB_given_x"], an["S3"]["r_AB_given_x"]),
        ]
    )
    return rows, leaves


@cache
def k36_persistence(kind):
    file = "simulated/k36-persistence.json"
    doc = ar.load(file)
    p = doc[kind]
    a = persistence_analysis(p["days"])
    leaves = compare(f"Kickoff 36, persistence, {kind} days", {file: {kind: {"analysis": a}}}, {file: doc})
    arch = p["analysis"]
    rows = _rows(
        lambda: [
            ("verdict, original rule", arch["verdict"], a["original_rule"]["verdict"]),
            ("corrected r(k2, k3)", arch["across"]["corrected"]["23"], a["across"]["corrected"]["23"]),
        ]
    )
    return rows, leaves, a


@cache
def k34b():
    main, screen = f"{ar.RIGETTI}/main.json", f"{ar.RIGETTI}/screen.json"
    m, s = ar.load(main), ar.load(screen)
    r = ar.rigetti_map(m, s)
    an, arch = r["analysis"], m["archived"]
    d = r["descriptive"]
    Ls = {tuple(c["pair"]): c["L_s"] for c in s["pair_rule"]["candidates"]}
    shared = arch["descriptive"]["across_runs"]
    recomputed_main = {
        "per_circuit_P11": r["P"].tolist(),
        "bit_order_check": r["bit_order_check"],
        "archived": {
            "analysis": an,
            "dead_pair_filter": {
                **an["dead_pair_filter"],
                "excluded_pairs": [
                    {"pair": list(r["pairs"][j]), "mean_P11_A_no": an["dead_pair_filter"]["mean_P_A_no"][j]}
                    for j in an["dead_pair_filter"]["excluded"]
                ],
                "working_pairs": [list(p) for p in r["working_pairs"]],
            },
            "robustness": {
                "dropped_pair": list(r["leave_one_out"]["dropped_pair"]),
                "r_split_A": r["leave_one_out"]["S1"]["r_split_A"],
                "r_AB": r["leave_one_out"]["S2"]["r_AB"],
                "p_AB": r["leave_one_out"]["S2"]["p_one_sided"],
                "verdict_rule_applied": r["leave_one_out"]["verdict"]["verdict"],
            },
            "descriptive": {
                "r_Ls_vs_Lmain": {"r": d["r_Ls_vs_Lmain"]},
                "r_kA_vs_Ls": {"r": d["r_kA_vs_Ls"]},
                "r_Lwave1_vs_Lwave2": {"L_wave1": d["L_wave1"], "L_wave2": d["L_wave2"], "r": d["r_Lwave1_vs_Lwave2"]},
                "across_runs": {
                    "test_vs_screen_27_test_pairs": {
                        "test_low_pairs_still_below_0_5": {
                            key: Ls[tuple(int(q) for q in key.split("-"))] < 0.5
                            for key in shared["test_vs_screen_27_test_pairs"]["test_low_pairs_still_below_0_5"]
                        }
                    },
                    "shared_pairs_in_all_three_runs": {
                        "screen_18_54": [Ls[tuple(p)] for p in shared["shared_pairs_in_all_three_runs"]["pairs"]],
                        "main_22_14_to_22_29": d["main_shared"],
                        "r_test_main": d["r_test_main"],
                        "r_screen_main": d["r_screen_main"],
                        "r_test_screen": d["r_test_screen"],
                    },
                    "screen_vs_main_all_27_chosen": {"r": d["r_screen_main_all_27_chosen"]},
                },
            },
        },
    }
    leaves = compare(
        "Kickoff 34b, Rigetti Cepheus-1-108Q",
        {main: recomputed_main, screen: {"pair_rule": ar.screen_pair_rule(s)}},
        {main: m, screen: s},
    )
    a = arch["analysis"]
    ra, da = arch["robustness"], arch["descriptive"]
    loo = r["leave_one_out"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], an["verdict"]["verdict"]),
            ("working pairs", float(len(a["kA"])), float(len(r["working_pairs"]))),
            ("r_split(k_A)", _pearson(a["S1"]["r_split_A"]), _pearson(an["S1"]["r_split_A"])),
            ("r_AB", _pearson(a["S2"]["r_AB"]), _pearson(an["S2"]["r_AB"])),
            ("p(r_AB), one-sided", a["S2"]["p_one_sided"], an["S2"]["p_one_sided"]),
            ("mean k_A", a["mean_kA"], an["mean_kA"]),
            ("leave-one-out (without 101-102): verdict", ra["verdict_rule_applied"], loo["verdict"]["verdict"]),
            ("leave-one-out: r_split(k_A)", _pearson(ra["r_split_A"]), _pearson(loo["S1"]["r_split_A"])),
            ("leave-one-out: r_AB", _pearson(ra["r_AB"]), _pearson(loo["S2"]["r_AB"])),
            ("r(L_s, L_main)", _pearson(da["r_Ls_vs_Lmain"]["r"]), _pearson(d["r_Ls_vs_Lmain"])),
            ("r(L_wave1, L_wave2)", _pearson(da["r_Lwave1_vs_Lwave2"]["r"]), _pearson(d["r_Lwave1_vs_Lwave2"])),
        ]
    )
    return rows, leaves, r


@cache
def k34b_after_the_fact():
    """Computed after seeing the data, outside the verdict: the rule without 13-14 and 101-102."""
    file = f"{ar.RIGETTI}/after-the-fact.json"
    doc = ar.load(file)
    arch = doc["without_13-14_and_101-102"]
    a = k34b()[2]["after_the_fact_20"]
    mine = {
        "n": a["n_pairs"],
        "r_split_A": a["S1"]["r_split_A"],
        "r_split_B": a["S1"]["r_split_B"],
        "r_AB": a["S2"]["r_AB"],
        "p_AB": a["S2"]["p_one_sided"],
        "mean_kA": a["mean_kA"],
        "mean_kB": a["mean_kB"],
        "sd_kA": a["sd_kA_between_pairs"],
        "verdict_rule_applied": a["verdict"]["verdict"],
    }
    leaves = compare("Kickoff 34b, after the fact: 20 pairs", {file: {"without_13-14_and_101-102": mine}}, {file: doc})
    rows = _rows(
        lambda: [
            ("verdict, rule applied", arch["verdict_rule_applied"], a["verdict"]["verdict"]),
            ("r_split(k_A)", _pearson(arch["r_split_A"]), _pearson(a["S1"]["r_split_A"])),
            ("r_AB", _pearson(arch["r_AB"]), _pearson(a["S2"]["r_AB"])),
            ("p(r_AB), one-sided", arch["p_AB"], a["S2"]["p_one_sided"]),
        ]
    )
    return rows, leaves


@cache
def k37_recomputed():
    R = ar.RIGETTI
    return ar.placement_or_drift(
        ar.load(f"{R}/k37-placement.json"), ar.load(f"{R}/main.json"), ar.load(f"{R}/screen.json")
    )


@cache
def k37():
    """Kickoff 37: the measures, the verdict, the gap, the run order and the descriptive lines, from the counts."""
    file = f"{ar.RIGETTI}/k37-placement.json"
    doc = ar.load(file)
    r = k37_recomputed()
    recomputed = {
        "per_task_P11": r["per_task_P11"],
        "archived": {k: r[k] for k in ("measures", "verdict", "gap", "completion_order", "descriptive")},
    }
    leaves = compare("Kickoff 37, Rigetti Cepheus-1-108Q", {file: recomputed}, {file: doc})
    a, m = doc["archived"], r["measures"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"]["on_pearson"], r["verdict"]["on_pearson"]),
            *(
                (name, _pearson(a["measures"][name]), _pearson(m[name]))
                for name in ("c_1", "c_2", "d_1", "d_2", "t27", "t53")
            ),
            ("gap, minutes", a["gap"]["minutes"], r["gap"]["minutes"]),
            (
                "wave 1 P27 against 34b's main-job A no",
                _pearson(a["descriptive"]["r_T1w1_vs_34b_main_A_no_mean_of_four"]),
                _pearson(r["descriptive"]["r_T1w1_vs_34b_main_A_no_mean_of_four"]),
            ),
            (
                "wave 1 P53 against 34b's screen",
                _pearson(a["descriptive"]["r_T2w1_vs_34b_screen"]),
                _pearson(r["descriptive"]["r_T2w1_vs_34b_screen"]),
            ),
        ]
    )
    return rows, leaves, r


@cache
def k37_after_the_fact():
    """Computed after seeing the data, outside the verdict."""
    file = f"{ar.RIGETTI}/k37-after-the-fact.json"
    doc = ar.load(file)
    a = k37_recomputed()["after_the_fact"]
    leaves = compare("Kickoff 37, after the fact", {file: a}, {file: doc})
    w, s = doc["without_34b_five_low_pairs"], doc["t53_split"]
    rows = _rows(
        lambda: [
            (
                "without the five: r(T1, T2), wave 1",
                _pearson(w["d_1_pearson_T1_vs_T2"]),
                _pearson(a["without_34b_five_low_pairs"]["d_1_pearson_T1_vs_T2"]),
            ),
            (
                "without the five: r(T1, T2), wave 2",
                _pearson(w["d_2_pearson_T1_vs_T2"]),
                _pearson(a["without_34b_five_low_pairs"]["d_2_pearson_T1_vs_T2"]),
            ),
            ("without the five: t27", _pearson(w["t27"]), _pearson(a["without_34b_five_low_pairs"]["t27"])),
            (
                "t53 on the other 26 pairs",
                _pearson(s["on_the_26_other_pairs"]),
                _pearson(a["t53_split"]["on_the_26_other_pairs"]),
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- Amendment A7
@cache
def k35_recomputed():
    return ar.full_chip_persistence({d: ar.load(f"ibm_fez/k35-day{d}.json") for d in (1, 2, 3)})


@cache
def k35():
    """Kickoff 35: each day's statistics from its counts, the across-day analysis and both verdicts, Amendment A1's
    lines and the descriptive checks."""
    r = k35_recomputed()
    a, lv = r["analysis"], r["levels"]
    docs = {f"ibm_fez/k35-day{d}.json": ar.load(f"ibm_fez/k35-day{d}.json") for d in (1, 2, 3)}
    file = "ibm_fez/k35-persistence.json"
    docs[file] = ar.load(file)
    recomputed = {}
    for d in (1, 2, 3):
        pd, rec = a["per_day"][str(d)], docs[f"ibm_fez/k35-day{d}.json"]
        recomputed[f"ibm_fez/k35-day{d}.json"] = {
            "per_circuit_P11": [p11_from(c, len(rec["rounds"][rn])) for (rn, _), c in zip(rec["order"], rec["counts"])],
            "archived": {
                "analysis": {
                    "edges": [list(e) for e in ar.full_chip_day(rec)["edges"]],
                    "k": pd["k"],
                    "k_first": pd["k_first_copies"],
                    "k_second": pd["k_second_copies"],
                    **lv[d],
                    "mean_k": pd["mean_k"],
                    "sd_k_between_edges": pd["sd_k_between_edges"],
                    "mean_shot_se": pd["shot_noise_sd"],
                    "r_split": pd["r_split"],
                    "reliability_spearman_brown": pd["reliability"],
                    "r_k_x": pd["r_k_x"],
                }
            },
        }
    ac = a["across"]
    pairs = {
        f"{k[0]}-{k[1]}": {
            "r_k": ac["raw"][k]["pearson"],
            "rho_k": ac["raw"][k]["spearman"],
            "corrected_r_k": ac["corrected"][k],
            "r_x": ac["x_raw"][k]["pearson"],
            "rho_x": ac["x_raw"][k]["spearman"],
        }
        for k in ac["raw"]
    }
    v1 = a["verdict"]["inputs"]
    rel = {d: a["per_day"][d]["reliability"] for d in a["per_day"]}

    def a1_pair(key):
        days = v1[f"{key}_pair"]
        p = f"{days[0]}-{days[1]}"
        return {"days": days, **{f: pairs[p][f] for f in ("r_k", "rho_k", "corrected_r_k")}}

    recomputed[file] = {
        "archived": {
            "across": {
                "days_present": [int(d) for d in a["per_day"]],
                "n_common_edges": ac["edges_on_all_days"],
                "pairs": pairs,
                "decile_size": ac["decile_size"],
                "worst_decile_overlap_1_to_3": ac["worst_decile_overlap_13"],
                "best_decile_overlap_1_to_3": ac["best_decile_overlap_13"],
                "verdict": a["original_rule"]["verdict"],
                "map_or_ibm_persists_more": {
                    f"{k[0]}-{k[1]}": {"published score": "IBM's x", "map": "the map"}[v]
                    for k, v in ac["map_or_score_persists_more"].items()
                },
            },
            "amendment_A1": {
                "days_present": [int(d) for d in a["per_day"]],
                "per_day": {
                    d: {
                        "reliability_spearman_brown": rel[d],
                        "passes_floor": rel[d] >= 0.5,
                        "rank_based_reliability_descriptive": r["rank_based_reliability"][int(d)],
                    }
                    for d in rel
                },
                "days_passing": v1["days_passing"],
                "n_common_edges": ac["edges_on_all_days"],
                "decile_size": ac["decile_size"],
                "fades_pair": a1_pair("fades"),
                "holds_pair": a1_pair("holds"),
                "worst_decile_overlap_holds_pair": v1["worst_decile_overlap_holds_pair"],
                "verdict": a["verdict"]["verdict"],
            },
            "robustness": r["robustness"],
        }
    }
    leaves = compare("Kickoff 35, ibm_fez", recomputed, docs)
    arch = docs[file]["archived"]
    fl = r["robustness"]["without_ibm_flagged_edges"]
    rows = _rows(
        lambda: [
            ("verdict", arch["across"]["verdict"], a["original_rule"]["verdict"]),
            ("verdict, Amendment A1", arch["amendment_A1"]["verdict"], a["verdict"]["verdict"]),
            *(
                (
                    f"corrected r(k{p[0]}, k{p[2]})",
                    arch["across"]["pairs"][p]["corrected_r_k"],
                    pairs[p]["corrected_r_k"],
                )
                for p in ("1-2", "2-3", "1-3")
            ),
            (
                "worst-decile overlap, Day 1 to Day 3",
                arch["across"]["worst_decile_overlap_1_to_3"],
                ac["worst_decile_overlap_13"],
            ),
            (
                "best-decile overlap, Day 1 to Day 3",
                arch["across"]["best_decile_overlap_1_to_3"],
                ac["best_decile_overlap_13"],
            ),
            (
                "without the 4 flagged edges: corrected r(k1, k3)",
                arch["robustness"]["without_ibm_flagged_edges"]["pairs"]["1-3"]["corrected_r_k"],
                fl["pairs"]["1-3"]["corrected_r_k"],
            ),
        ]
    )
    return rows, leaves, r


@cache
def k38():
    """Kickoff 38: the levels, the measures, the verdict, the run order, the descriptive lines and the P53i builder's
    checks, from the counts, the task times and the three programs as sent."""
    R = ar.RIGETTI
    file = f"{R}/k38-activity.json"
    doc = ar.load(file)
    r = ar.footprint_or_activity(doc, ar.load(f"{R}/k37-placement.json"), ar.load(f"{R}/main.json"))
    texts = {
        n: ar.resolve(f"{R}/{n}").read_text() for n in ("k37-P27-A-no.qasm", "k37-P53-A-no.qasm", "k38-P53i-A-no.qasm")
    }
    checks = ar.p53i_checks(*texts.values(), doc["programs"]["P27"]["pairs"], doc["programs"]["P53"]["pairs"])
    recomputed = {"per_task_P11": r["per_task_P11"], "p53i_builder": checks, "archived": r}
    leaves = compare("Kickoff 38, Rigetti Cepheus-1-108Q", {file: recomputed}, {file: doc})
    a, m = doc["archived"], r["measures"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"]["on_pearson"], r["verdict"]["on_pearson"]),
            ("Spearman reading", a["verdict"]["spearman_reading_beside"], r["verdict"]["spearman_reading_beside"]),
            *((name, _pearson(a["measures"][name]), _pearson(m[name])) for name in "cdfa"),
            ("P53i builder: all five checks", doc["p53i_builder"]["all_five_pass"], checks["all_five_pass"]),
        ]
    )
    return rows, leaves, r


def _compiled(kick: str, stage: str) -> dict:
    d = ar.data_dir() / ar.RIGETTI / "compiled" / kick / stage
    return {p.stem: p.read_text() for p in sorted(d.glob("*.quil"))}


def _rig(name):
    return f"{ar.RIGETTI}/{name}"


@cache
def k40_stage1():
    return ar.braket_placement(
        ar.load(_rig("k40-placement.json")), _compiled("k40", "stage1"), ar.load(_rig("k37-placement.json"))
    )


@cache
def k40_stage2():
    figs = ar.load(_rig("k40-figures.json"))["stage2"]
    return ar.braket_map(
        ar.load(_rig("k40-map.json")), figs, _compiled("k40", "stage2"), ar.load(_rig("main.json")), k40_stage1()
    )


@cache
def k40_stage3():
    figs = ar.load(_rig("k40-figures.json"))["stage3"]
    ideal = ar.load(_rig("k40-ideal.json"))["R"]
    return ar.braket_payoff(
        ar.load(_rig("k40-payoff.json")), figs, k40_stage2()["k_prior_for_stage3"], ideal, _compiled("k40", "stage3")
    )


@cache
def k40_placement():
    """Kickoff 40, stage 1: the levels, c and d, the records check on every compiled program, and the reading."""
    file = _rig("k40-placement.json")
    doc, r = ar.load(file), k40_stage1()
    leaves = compare("Kickoff 40, stage 1, placement", {file: {"archived": r}}, {file: doc})
    a = doc["archived"]
    rows = _rows(
        lambda: [
            ("verdict", a["reading"], r["reading"]),
            ("c = r(X1, X4)", _pearson(a["c"]), _pearson(r["c"])),
            ("d = r(mean X, Y and Y')", _pearson(a["d"]), _pearson(r["d"])),
            ("every record matches its names", a["records_match_names"], r["records_match_names"]),
            (
                "against Kickoff 37's 27-pair program",
                _pearson(a["descriptive_outside_reading"]["r_X_vs_k37_27pair_program"]),
                _pearson(r["descriptive_outside_reading"]["r_X_vs_k37_27pair_program"]),
            ),
            (
                "against Kickoff 37's 53-pair program",
                _pearson(a["descriptive_outside_reading"]["r_X_vs_k37_53pair_program"]),
                _pearson(r["descriptive_outside_reading"]["r_X_vs_k37_53pair_program"]),
            ),
        ]
    )
    return rows, leaves


@cache
def k40_map():
    """Kickoff 40, stage 2: the dead-pair filter, the statistics, the verdict, the sealed leave-one-out, the line
    against Kickoff 34b and the records check, from the counts and the figures at submission."""
    file = _rig("k40-map.json")
    doc, r = ar.load(file), k40_stage2()
    recomputed = {"archived": {"analysis": r, "records": r["records"]}}
    leaves = compare("Kickoff 40, stage 2, the map", {file: recomputed}, {file: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], r["verdict"]),
            ("working pairs", float(a["n_working"]), float(r["n_working"])),
            ("working pairs with x", float(a["n_working_with_x"]), float(r["n_working_with_x"])),
            *(
                (name, _pearson(f(a["verdict_stats"])), _pearson(f(r["verdict_stats"])))
                for name, f in (
                    ("r_split(k_A)", lambda s: s["S1"]["r_split_A"]),
                    ("r_AB", lambda s: s["S2"]["r_AB"]),
                    ("r_Ax", lambda s: s["S3"]["r_Ax"]),
                )
            ),
            ("r_AB.x", a["verdict_stats"]["S3"]["r_AB_given_x"], r["verdict_stats"]["S3"]["r_AB_given_x"]),
            ("leave-one-out: r_AB", _pearson(a["leave_one_out"]["r_AB"]), _pearson(r["leave_one_out"]["r_AB"])),
            (
                "k_A against Kickoff 34b's, shared working pairs",
                _pearson(a["descriptive"]["r_kA_vs_34b_kA_shared_working"]),
                _pearson(r["descriptive"]["r_kA_vs_34b_kA_shared_working"]),
            ),
        ]
    )
    return rows, leaves


@cache
def k40_after_the_fact():
    """Computed after seeing the data, outside the verdict: stage 2's verdict set without 42-43 and 94-95."""
    file = _rig("k40-after-the-fact.json")
    doc = ar.load(file)
    s = ar.braket_map_without(
        k40_stage2(), ar.load(_rig("k40-map.json")), ar.load(_rig("k40-figures.json"))["stage2"], [[42, 43], [94, 95]]
    )
    mine = {
        "n": s["n_pairs"],
        "r_split_A": s["S1"]["r_split_A"],
        "r_AB": s["S2"]["r_AB"],
        "p_AB": s["S2"]["p_one_sided"],
        "r_Ax": s["S3"]["r_Ax"],
        "r_AB_given_x": s["S3"]["r_AB_given_x"],
        "rule_applied": s["verdict"]["verdict"],
        "mean_kA": s["mean_kA"],
        "sd_kA": s["sd_kA_between_pairs"],
    }
    leaves = compare("Kickoff 40, after the fact", {file: mine}, {file: doc})
    rows = _rows(
        lambda: [
            ("rule applied", doc["rule_applied"], mine["rule_applied"]),
            ("r_AB", _pearson(doc["r_AB"]), _pearson(mine["r_AB"])),
        ]
    )
    return rows, leaves


@cache
def k40_payoff():
    """Kickoff 40, stage 3: W per pair, the correlations, picks and gains on the pairs with x, and the verdict."""
    file = _rig("k40-payoff.json")
    doc, r = ar.load(file), k40_stage3()
    leaves = compare(
        "Kickoff 40, stage 3, the payoff", {file: {"archived": {"analysis": r, "records": r["records"]}}}, {file: doc}
    )
    a = doc["archived"]["analysis"]
    c, ca = r["correlations_on_S"]["W"], a["correlations_on_S"]["W"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], r["verdict"]),
            ("mean W on S", a["mean_W_on_S"], r["mean_W_on_S"]),
            ("r(W, k_prior)", _pearson(ca["k_prior"]), _pearson(c["k_prior"])),
            ("partial r(W, k_prior | x)", ca["partial_k_prior_given_x"], c["partial_k_prior_given_x"]),
            ("r(W, L_prior)", _pearson(ca["L_prior"]), _pearson(c["L_prior"])),
            ("G, k pick against x pick", a["gains"]["k_prior"]["G"], r["gains"]["k_prior"]["G"]),
            (
                "relative error reduction, k pick",
                a["gains"]["k_prior"]["relative_error_reduction"],
                r["gains"]["k_prior"]["relative_error_reduction"],
            ),
            (
                "relative error reduction, L pick",
                a["gains"]["L_prior"]["relative_error_reduction"],
                r["gains"]["L_prior"]["relative_error_reduction"],
            ),
        ]
    )
    return rows, leaves


def _figures_recomputed(figs: dict) -> dict:
    c = ar.braket_figures_check(figs)
    return {
        "figures_at_submission": c["per_pair"],
        "placeholder_count_at_submission": {"in_our_set": c["in_our_set"], "our_pairs_hit": c["our_pairs_hit"]},
    }


def _ideal_recomputed(doc: dict) -> dict:
    """The ideal values from the circuits' exact unitaries, and the random circuits drawn again with seed 33."""
    from manacitra.circuits import ideal_exact
    from manacitra.workload import draw_unitaries, ideal_distributions

    sv = {k: ideal_exact(k) for k in doc["A_B"]}
    U = draw_unitaries(33)
    return {
        "A_B": {k: {"statevector_P11": sv[k], "diff": sv[k] - doc["A_B"][k]["kickoff"]} for k in doc["A_B"]},
        "max_abs_diff_A_B": max(abs(sv[k] - doc["A_B"][k]["kickoff"]) for k in doc["A_B"]),
        "R": [{"ideal": q.tolist()} for q in ideal_distributions(33)],
        "unitaries": [[{"re": u.real.tolist(), "im": u.imag.tolist()} for u in us] for us in U],
    }


@cache
def k40_inputs():
    """Kickoff 40's figures and ideal values, read back: x from Braket's figures by published_score_braket with the
    placeholder rule, at discovery and at each stage's submission; the ideal values from the circuits' unitaries; and
    the random circuits, drawn again (they are Kickoff 33's)."""
    files = {k: _rig(f"k40-{k}.json") for k in ("pairs", "figures", "ideal")}
    docs = {f: ar.load(f) for f in files.values()}
    pairs = docs[files["pairs"]]
    pc = ar.braket_figures_check(pairs["per_pair"])
    recomputed = {
        files["pairs"]: {
            "per_pair": pc["per_pair"],
            "n_with_x": pc["n_with_x"],
            "placeholder_count": {"in_our_set": pc["in_our_set"], "our_pairs_hit": pc["our_pairs_hit"]},
        },
        files["figures"]: {s: _figures_recomputed(docs[files["figures"]][s]) for s in ("stage1", "stage2", "stage3")},
        files["ideal"]: _ideal_recomputed(docs[files["ideal"]]),
    }
    leaves = compare("Kickoff 40, figures and ideal values", recomputed, docs)
    rows = _rows(lambda: [("pairs with x at discovery", float(pairs["n_with_x"]), float(pc["n_with_x"]))])
    return rows, leaves


@cache
def k41_today():
    figs = ar.load(_rig("k41-figures.json"))["A"]
    return ar.braket_map(
        ar.load(_rig("k41-map.json")), figs, _compiled("k41", "partA"), ar.load(_rig("main.json")), k40_stage1()
    )


@cache
def k41_map():
    """Kickoff 41, Part A: today's map by Kickoff 40's analysis, and the persistence measures against Kickoff 40."""
    file = _rig("k41-map.json")
    doc, today = ar.load(file), k41_today()
    f41, f40 = ar.load(_rig("k41-figures.json"))["A"], ar.load(_rig("k40-figures.json"))["stage2"]
    seed = doc["meta"]["permutation_seed"]
    pm = ar.pinned_map_persistence(today, k40_stage2(), f41, f40, doc["pairs"], seed)
    recomputed = {
        "archived": {
            "analysis": {**pm, "today": today},
            "records": today["records"],
            "records_all_match_names": all(r["matches_names"] for r in today["records"].values()),
        }
    }
    leaves = compare("Kickoff 41, Part A, the map a day later", {file: recomputed}, {file: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], pm["verdict"]),
            ("today's map", a["today"]["verdict"], today["verdict"]),
            ("p_k", _pearson(a["p_k"]["r"]), _pearson(pm["p_k"]["r"])),
            ("p_k'", _pearson(a["p_k_prime"]["r"]), _pearson(pm["p_k_prime"]["r"])),
            ("p_L", _pearson(a["p_L"]), _pearson(pm["p_L"])),
            (
                "today: r_split(k_A)",
                _pearson(a["today"]["verdict_stats"]["S1"]["r_split_A"]),
                _pearson(today["verdict_stats"]["S1"]["r_split_A"]),
            ),
            (
                "today: r_AB",
                _pearson(a["today"]["verdict_stats"]["S2"]["r_AB"]),
                _pearson(today["verdict_stats"]["S2"]["r_AB"]),
            ),
            (
                "today: r_AB on all 24 working pairs",
                _pearson(a["today"]["all_working"]["S2"]["r_AB"]),
                _pearson(today["all_working"]["S2"]["r_AB"]),
            ),
        ]
    )
    return rows, leaves


@cache
def k41_partB():
    figs = ar.load(_rig("k41-figures.json"))["B"]
    ideal = ar.load(_rig("k40-ideal.json"))["R"]
    return ar.day_old_payoff(
        ar.load(_rig("k41-payoff.json")), figs, k40_stage2(), ideal, k41_today(), _compiled("k41", "partB")
    )


@cache
def k41_payoff():
    """Kickoff 41, Part B: W per pair, both day-old scores' lines, and the same-day ceiling beside them."""
    file = _rig("k41-payoff.json")
    doc = ar.load(file)
    r = k41_partB()
    recomputed = {
        "archived": {
            "analysis": r,
            "records": r["records"],
            "records_all_match_names": all(x["matches_names"] for x in r["records"].values()),
        }
    }
    leaves = compare("Kickoff 41, Part B, the payoff with the day-old scores", {file: recomputed}, {file: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["level"]["verdict"], r["level"]["verdict"]),
            ("kept share's verdict", a["kept_share"]["verdict"], r["kept_share"]["verdict"]),
            ("mean W", a["mean_W"], r["mean_W"]),
            *(
                (f"{name}: {k}", a[name][k], r[name][k])
                for name in ("level", "kept_share")
                for k in ("partial_r_given_x", "G", "relative_error_reduction")
            ),
            ("level: G interval, low", a["level"]["ci90"][0], r["level"]["ci90"][0]),
            ("level: G interval, high", a["level"]["ci90"][1], r["level"]["ci90"][1]),
            (
                "same day: level, relative error reduction",
                a["same_day"]["level"]["relative_error_reduction"],
                r["same_day"]["level"]["relative_error_reduction"],
            ),
            (
                "same day: kept share, relative error reduction",
                a["same_day"]["kept_share"]["relative_error_reduction"],
                r["same_day"]["kept_share"]["relative_error_reduction"],
            ),
        ]
    )
    return rows, leaves


@cache
def k41_inputs():
    """Kickoff 41's figures, read back, and the programs it sent: each file's SHA-256 recomputed from Kickoff 40's
    programs as archived in programs/k40/."""
    import hashlib

    file = _rig("k41-figures.json")
    doc = ar.load(file)
    root = ar.data_dir() / ar.RIGETTI
    programs = {
        p: [{"sha256": hashlib.sha256((root / r["file"]).read_bytes()).hexdigest()} for r in doc["programs"][p]]
        for p in "AB"
    }
    recomputed = {
        **{p: _figures_recomputed(doc[p]) for p in "AB"},
        "programs": programs,
        "programs_all_match_kickoff40": all(
            m["sha256"] == r["sha256"] for p in "AB" for m, r in zip(programs[p], doc["programs"][p])
        ),
    }
    leaves = compare("Kickoff 41, figures and programs", {file: recomputed}, {file: doc})
    rows = _rows(
        lambda: [
            (
                "every program matched Kickoff 40's",
                doc["programs_all_match_kickoff40"],
                recomputed["programs_all_match_kickoff40"],
            )
        ]
    )
    return rows, leaves


@cache
def k42_scan():
    days = (ar.load(_rig("k42-day1.json")), ar.load(_rig("k42-day2.json")))
    compiled = {d: _compiled("k42", d) for d in ("day1", "day2")}
    return ar.offset_scan(*days, ar.load(_rig("k42-figures.json")), k40_stage2(), compiled, k41_partB())


def _scan_rows(a, r, names):
    return [(f"{v}: verdict", a[v]["verdict"], r[v]["verdict"]) for v in names]


@cache
def k42_day1():
    """Kickoff 42, Day 1: every P(11), the fits and their bootstrap SD, V1 to V3 and the lines beside them."""
    file = _rig("k42-day1.json")
    doc, r = ar.load(file), k42_scan()["day1"]
    recomputed = {
        "archived": {
            "analysis": r,
            "records": r["records"],
            "records_all_match_names": all(x["matches_names"] for x in r["records"].values()),
        }
    }
    leaves = compare("Kickoff 42, Day 1", {file: recomputed}, {file: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["V1"]["verdict"], r["V1"]["verdict"]),
            ("working pairs", float(len(a["working"])), float(len(r["working"]))),
            ("V1: SD of delta_A", a["V1"]["sd_deltaA_across_working"], r["V1"]["sd_deltaA_across_working"]),
            ("V2: r(delta_A, delta_B)", _pearson(a["V2"]["r"]), _pearson(r["V2"]["r"])),
            ("V2: mean |delta_A - delta_B|", a["V2"]["mean_abs_dA_minus_dB"], r["V2"]["mean_abs_dA_minus_dB"]),
            (
                "V3: r(delta_A, Kickoff 40's k_A)",
                _pearson(a["V3"]["r_deltaA_vs_k40_kA"]),
                _pearson(r["V3"]["r_deltaA_vs_k40_kA"]),
            ),
            ("shape check", a["beside"]["shape_fraction_rms_le_2_shot"], r["beside"]["shape_fraction_rms_le_2_shot"]),
            *_scan_rows(a, r, ("V2", "V3")),
        ]
    )
    return rows, leaves


@cache
def k42_day2():
    """Kickoff 42, Day 2: as Day 1, with V4 under both rules, V5, the switch and the line against Kickoff 41."""
    file = _rig("k42-day2.json")
    doc, sc = ar.load(file), k42_scan()
    r = sc["day2"]
    recomputed = {
        "archived": {
            "analysis": r,
            "records": r["records"],
            "records_all_match_names": all(x["matches_names"] for x in r["records"].values()),
            "V4_amended_governs": sc["V4_amended_governs"],
            "V4_original_rule": sc["V4_original_rule"],
            "V4": sc["V4_amended_governs"],
            "V5": sc["V5"],
            "beside_k41": sc["beside_k41"],
        }
    }
    leaves = compare("Kickoff 42, Day 2", {file: recomputed}, {file: doc})
    a = doc["archived"]
    v4, v4o, v5 = sc["V4_amended_governs"], sc["V4_original_rule"], sc["V5"]
    rows = _rows(
        lambda: [
            ("verdict", a["V4_amended_governs"]["verdict"], v4["verdict"]),
            ("V4, original rule", a["V4_original_rule"]["verdict"], v4o["verdict"]),
            ("V5", a["V5"]["verdict"], v5["verdict"]),
            ("the switch", a["V5"]["switch"]["verdict"], v5["switch"]["verdict"]),
            *((f"V4 amended: r, {f}", _pearson(a["V4_amended_governs"][f]["r"]), _pearson(v4[f]["r"])) for f in "AB"),
            *((f"V4 original: r, {f}", _pearson(a["V4_original_rule"][f]["r"]), _pearson(v4o[f]["r"])) for f in "AB"),
            ("V5: pooled r", _pearson(a["V5"]["p_F"]), _pearson(v5["p_F"])),
            ("V5: median per-pair r", a["V5"]["median_per_pair_r"], v5["median_per_pair_r"]),
            (
                "shape check",
                a["analysis"]["beside"]["shape_fraction_rms_le_2_shot"],
                r["beside"]["shape_fraction_rms_le_2_shot"],
            ),
        ]
    )
    return rows, leaves


@cache
def k42_after_the_fact():
    """Computed after seeing Day 1, outside the verdicts."""
    file = _rig("k42-after-the-fact.json")
    doc = ar.load(file)
    a = ar.scan_after_the_fact(k42_scan()["day1"], k40_stage2())
    leaves = compare("Kickoff 42, after the fact", {file: a}, {file: doc})
    rows = _rows(
        lambda: [("r(delta_A, delta_B) without the edge fits", _pearson(doc["r_dA_dB"]), _pearson(a["r_dA_dB"]))]
    )
    return rows, leaves


@cache
def k42_inputs():
    """Kickoff 42's ideal curve from the circuits' own unitaries, its figures read back, and its programs: the task
    order drawn again with seed 42, and every file's SHA-256 recomputed from the programs archived in programs/."""
    import hashlib

    import numpy as np

    files = {k: _rig(f"k42-{k}.json") for k in ("ideal", "figures")}
    docs = {f: ar.load(f) for f in files.values()}
    ideal = docs[files["ideal"]]
    fams = {}
    worst = 0.0
    for f, fam in ideal["families"].items():
        rows = []
        for row in fam["rows"]:
            ex = ar.scan_ideal(f, row["offset"])
            rows.append({"exact_P11": ex, "exact_minus_mantri": ex - row["mantri"]})
            worst = max(worst, abs(round(ex, 3) - row["mantri"]))
        fams[f] = {"rows": rows, "peak_on_scan": max(ar.SCAN[f]["offsets"], key=lambda a: ar.scan_ideal(f, a))}
    figs = docs[files["figures"]]
    root = ar.data_dir() / ar.RIGETTI

    def sha(path):
        return hashlib.sha256((root / path).read_bytes()).hexdigest()

    rng = np.random.default_rng(ar.SCAN_SEED)
    pa, pb = rng.permutation(9), rng.permutation(9)
    order = []
    for k in range(9):
        order += [f"A{ar.SCAN['A']['offsets'][pa[k]]:+.2f}", f"B{ar.SCAN['B']['offsets'][pb[k]]:+.2f}"]
    by_label = {f"{p['family']}{p['offset']:+.2f}": p for p in figs["programs"]["files"]}
    shared = {
        k: {
            "sha256": sha(by_label[k]["file"]),
            "kickoff40_sha256": sha(v["file"]),
            "byte_identical": (root / by_label[k]["file"]).read_bytes() == (root / v["file"]).read_bytes(),
        }
        for k, v in figs["programs"]["shared_with_kickoff40"].items()
    }
    recomputed = {
        files["ideal"]: {"families": fams, "max_abs_rounded_exact_minus_mantri": worst},
        files["figures"]: {
            **{d: _figures_recomputed(figs[d]) for d in ("day1", "day2")},
            "programs": {
                "order_rule": {"A_perm": pa.tolist(), "B_perm": pb.tolist()},
                "order": order,
                "files": [{"sha256": sha(p["file"])} for p in figs["programs"]["files"]],
                "shared_with_kickoff40": shared,
                "shared_all_identical": all(
                    v["byte_identical"] and v["sha256"] == v["kickoff40_sha256"] for v in shared.values()
                ),
            },
        },
    }
    leaves = compare("Kickoff 42, ideal values, figures and programs", recomputed, docs)
    rows = _rows(
        lambda: [
            *(
                (f"ideal A at {row['offset']:+.2f}", row["exact_P11"], r["exact_P11"])
                for row, r in zip(ideal["families"]["A"]["rows"], fams["A"]["rows"])
            ),
            (
                "the five shared programs are Kickoff 40's",
                figs["programs"]["shared_all_identical"],
                recomputed[files["figures"]]["programs"]["shared_all_identical"],
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- Kickoffs 43 to 47 (Amendment A17)
#: The six records of findings 11 to 13 and the coupling map Kickoff 43's chain search reads
K43_MAP, K43_RUN, K44, K45, K46, K47 = (
    f"ibm_fez/{n}.json" for n in ("k43-map", "k43-reuse", "k44-reset", "k45-collapse", "k46-middle", "k47-wait")
)
FEZ_MAP = "ibm_fez/coupling-map.json"


@cache
def reuse_doc(file: str) -> dict:
    return ar.load(file)


def _xor5() -> dict:
    """Kickoff 43's XOR_5: the classical bits it measures and its exact ideal, which Kickoffs 45 to 47 score against."""
    return reuse_doc(K43_RUN)["circuits"]["XOR_5"]


@cache
def k43_map():
    """Kickoff 43, Job 1: the whole-chip map, its statistics, the dead-pair filter and its verdict, from the counts."""
    doc = reuse_doc(K43_MAP)
    an = reuse.k43_map(doc)
    P = [p11_from(c, len(doc["rounds"][rn])) for (rn, _), c in zip(doc["order"], doc["counts"])]
    leaves = compare(
        "Kickoff 43, Job 1, the map", {K43_MAP: {"per_circuit_P11": P, "archived": {"analysis": an}}}, {K43_MAP: doc}
    )
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["map_verdict_all_edges"]["verdict"], an["map_verdict_all_edges"]["verdict"]),
            (
                "verdict after the dead-pair filter",
                a["map_verdict_after_filter"]["verdict"],
                an["map_verdict_after_filter"]["verdict"],
            ),
            ("r_split(k)", _pearson(a["r_split"]), _pearson(an["r_split"])),
            ("r(k, x)", _pearson(a["r_k_x"]), _pearson(an["r_k_x"])),
            ("working couplers", float(a["n_working_pairs"]), float(an["n_working_pairs"])),
        ]
    )
    return rows, leaves


@cache
def k43_run_recomputed() -> tuple[dict, dict]:
    run = reuse_doc(K43_RUN)
    pl = reuse.k43_placements(reuse_doc(K43_MAP), run, reuse_doc(FEZ_MAP))
    for cell, by in reuse.k43_resets_on(run).items():
        for p, resets in by.items():
            pl[cell][p]["resets_on_physical_qubit"] = resets
    return reuse.k43_reuse(run), pl


def k43_run():
    """Kickoff 43, Job 2: the map placement's chain search under Amendment A1's score (and the two rules beside it),
    F per cell, G and its interval, the verdict, and what the run reported beside it, from the counts."""
    run = reuse_doc(K43_RUN)
    an, pl = k43_run_recomputed()
    leaves = compare(
        "Kickoff 43, Job 2, the run", {K43_RUN: {"placements": pl, "archived": {"analysis": an}}}, {K43_RUN: run}
    )
    a = run["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], an["verdict"]),
            ("G_reuse", a["G_reuse"]["point"], an["G_reuse"]["point"]),
            ("G_reuse 90% interval, low", a["G_reuse"]["ci90"][0], an["G_reuse"]["ci90"][0]),
            ("G_reuse 90% interval, high", a["G_reuse"]["ci90"][1], an["G_reuse"]["ci90"][1]),
            ("G_no_reuse", a["G_no_reuse"]["point"], an["G_no_reuse"]["point"]),
            *(
                (f"G_reuse, {c}", a["per_circuit"][c]["G_reuse"]["point"], an["per_circuit"][c]["G_reuse"]["point"])
                for c in reuse.CIRCS
            ),
            *(
                (
                    f"{cell}: chain under the as-fixed rule",
                    "-".join(map(str, run["placements"][cell]["beside_not_run"]["as_fixed"]["chain"])),
                    "-".join(map(str, pl[cell]["beside_not_run"]["as_fixed"]["chain"])),
                )
                for cell in run["placements"]
            ),
        ]
    )
    return rows, leaves


@cache
def k44_recomputed() -> dict:
    return reuse.k44_probe(reuse_doc(K44))


def k44():
    """Kickoff 44: e_m, eps and c per instance and per qubit, D and its interval, the verdict, the probe's verdict, and
    the lines beside them (the T1 correction after the data among them), from the counts."""
    doc, r = reuse_doc(K44), k44_recomputed()
    leaves = compare("Kickoff 44, the reuse-cost probe", {K44: {"archived": {"analysis": r}}}, {K44: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], r["verdict"]),
            ("D (c)", a["D"]["c"]["point"], r["D"]["c"]["point"]),
            ("D 90% interval, low", a["D"]["c"]["ci90"][0], r["D"]["c"]["ci90"][0]),
            ("D 90% interval, high", a["D"]["c"]["ci90"][1], r["D"]["c"]["ci90"][1]),
            (
                "D (c), T1-corrected after the data",
                a["beside_after_data"]["t1_decay_in_R0"]["D_c_with_T1_adjusted_eps"],
                r["beside_after_data"]["t1_decay_in_R0"]["D_c_with_T1_adjusted_eps"],
            ),
            *(
                (f"probe verdict, {k}", a["probe_verdict"][k]["verdict"], r["probe_verdict"][k]["verdict"])
                for k in ("e_m", "eps")
            ),
        ]
    )
    return rows, leaves


@cache
def k45_recomputed() -> dict:
    return reuse.k45_collapse(reuse_doc(K45), _xor5())


def k45():
    """Kickoff 45: Part A's cells, the collapse and the patterns; Part B's idle losses, residuals and mid-circuit
    errors, H_idle and H_repeat, and the lines beside them, from the counts."""
    doc, r = reuse_doc(K45), k45_recomputed()
    leaves = compare("Kickoff 45, the collapse taken apart", {K45: {"archived": {"analysis": r}}}, {K45: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["part_A"]["collapse"], r["part_A"]["collapse"]),
            *(
                (f"F, cell {c}", a["part_A"]["cells"][c]["F"], r["part_A"]["cells"][c]["F"])
                for c in a["part_A"]["cells"]
            ),
            *(
                (f"{h}: verdict", a["part_B"]["verdicts"][h]["verdict"], r["part_B"]["verdicts"][h]["verdict"])
                for h in ("H_idle", "H_repeat")
            ),
            *(
                (f"{h}: D", a["part_B"]["verdicts"][h]["D"], r["part_B"]["verdicts"][h]["D"])
                for h in ("H_idle", "H_repeat")
            ),
        ]
    )
    return rows, leaves


@cache
def k46_recomputed() -> dict:
    return reuse.k46_middle(reuse_doc(K46), _xor5())


def k46():
    """Kickoff 46: Part A's six chains and the fixed patterns; Part B's d, i and c's errors, H_spectator, and the
    spectator's loss in S0 beside them, from the counts."""
    doc, r = reuse_doc(K46), k46_recomputed()
    leaves = compare("Kickoff 46, the middle line", {K46: {"archived": {"analysis": r}}}, {K46: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["part_B"]["H_spectator"]["verdict"], r["part_B"]["H_spectator"]["verdict"]),
            ("H_spectator: D", a["part_B"]["H_spectator"]["D"], r["part_B"]["H_spectator"]["D"]),
            *(
                (f"F, cell {c}", a["part_A"]["cells"][c]["F"], r["part_A"]["cells"][c]["F"])
                for c in a["part_A"]["cells"]
            ),
            ("patterns", "; ".join(a["part_A"]["patterns"]), "; ".join(r["part_A"]["patterns"])),
        ]
    )
    return rows, leaves


@cache
def k47_recomputed() -> dict:
    r = reuse.k47_wait(reuse_doc(K47), _xor5())
    r["beside_after_data"] = reuse.k47_beside(reuse_doc(K47), r, k46_recomputed())
    return r


def k47():
    """Kickoff 47: Part A's cells without and with refocusing, H_phase and the gains; Part B's Ramsey and echo P(1),
    the kind of loss on 143 and the fits, from the counts."""
    doc, r = reuse_doc(K47), k47_recomputed()
    leaves = compare("Kickoff 47, the wait", {K47: {"archived": {"analysis": r}}}, {K47: doc})
    a = doc["archived"]["analysis"]
    q, qa = r["part_B"]["qubits"]["143"], a["part_B"]["qubits"]["143"]
    rows = _rows(
        lambda: [
            ("verdict", a["part_A"]["H_phase"], r["part_A"]["H_phase"]),
            *(
                (f"F, cell {c}", a["part_A"]["cells"][c]["F"], r["part_A"]["cells"][c]["F"])
                for c in a["part_A"]["cells"]
            ),
            ("143: kind of loss", qa["kind_of_loss"], q["kind_of_loss"]),
            ("143: Ramsey loss at 3.4 us", qa["r_3p4"], q["r_3p4"]),
            ("143: echo loss at 3.4 us", qa["e_3p4"], q["e_3p4"]),
            ("143: fitted offset (MHz)", qa["ramsey_fit"]["f_MHz"], q["ramsey_fit"]["f_MHz"]),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- Kickoff 48 (Amendment A19)
K48 = "ibm_fez/k48-wait-test.json"


@cache
def k48_recomputed() -> dict:
    return reuse.k48_wait_test(reuse_doc(K48))


def k48():
    """Kickoff 48: the wait test's F on five chains without and with refocusing; Part B's Ramsey and echo P(1), losses
    and kinds; the prediction from each waiting qubit's Ramsey loss at the circuit's wait, d_M with the joint
    bootstrap, and H48, from the counts."""
    doc, r = reuse_doc(K48), k48_recomputed()
    leaves = compare("Kickoff 48, the wait test on hardware", {K48: {"archived": {"analysis": r}}}, {K48: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["H48"], r["H48"]),
            ("informative chains", ", ".join(a["informative_chains"]), ", ".join(r["informative_chains"])),
            *((f"d_M, M = {n}", a["prediction"][n]["d_M"], r["prediction"][n]["d_M"]) for n in a["prediction"]),
            ("143: kind of loss at 3.4 us", a["part_B"]["143"]["kind_of_loss"], r["part_B"]["143"]["kind_of_loss"]),
            (
                "143: fitted offset (MHz)",
                a["part_B"]["143"]["ramsey_fit"]["f_MHz"],
                r["part_B"]["143"]["ramsey_fit"]["f_MHz"],
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- Kickoffs 49 to 53 (Amendment A22)
K49 = "ibm_fez/k49-wait-test.json"
K50 = "ibm_fez/k50-neighbour-test.json"
K51 = "ibm_fez/k51-known-offset.json"
K52 = "ibm_fez/k52-phase-sweep.json"
K53 = "ibm_fez/k53-revised-check.json"


@cache
def k49_recomputed() -> dict:
    return reuse.k49_wait_test(reuse_doc(K49), reuse_doc(K48))


def k49():
    """Kickoff 49: Kickoff 48's analysis, unchanged, on a second day's counts: F on five chains, Part B, the prediction,
    d_M and H48, and what the run reported beside the verdict against Kickoff 48's archive."""
    doc, r = reuse_doc(K49), k49_recomputed()
    leaves = compare("Kickoff 49, the wait test on a second day", {K49: {"archived": {"analysis": r}}}, {K49: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["H48"], r["H48"]),
            ("informative chains", ", ".join(a["informative_chains"]), ", ".join(r["informative_chains"])),
            *((f"d_M, M = {n}", a["prediction"][n]["d_M"], r["prediction"][n]["d_M"]) for n in a["prediction"]),
            ("143: kind of loss at 3.4 us", a["part_B"]["143"]["kind_of_loss"], r["part_B"]["143"]["kind_of_loss"]),
        ]
    )
    return rows, leaves


@cache
def k50_recomputed() -> dict:
    return reuse.k50_neighbour(reuse_doc(K50))


def k50():
    """Kickoff 50: per waiting qubit, F_no and F_ref, M's losses in R0 to R3, E0, E1; Delta_active, d0 and d1, with the
    joint bootstrap; H50 on 144, the gap first."""
    doc, r = reuse_doc(K50), k50_recomputed()
    leaves = compare("Kickoff 50, the neighbour test", {K50: {"archived": {"analysis": r}}}, {K50: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["H50"], r["H50"]),
            ("verdict, with the gap", a["verdict"], r["verdict"]),
            *(
                (f"Delta_active, M = {n}", a["per_M"][n]["delta_active"], r["per_M"][n]["delta_active"])
                for n in a["per_M"]
            ),
            *((f"d1, M = {n}", a["per_M"][n]["d1"], r["per_M"][n]["d1"]) for n in a["per_M"]),
        ]
    )
    return rows, leaves


@cache
def k51_recomputed() -> dict:
    return reuse.k51_known_offset(reuse_doc(K51))


def k51():
    """Kickoff 51: per waiting qubit and known phase, F_no and the Ramseys' losses; the residuals, the swings A, A1 and
    A2, the three-point fits; H51."""
    doc, r = reuse_doc(K51), k51_recomputed()
    leaves = compare("Kickoff 51, a known offset", {K51: {"archived": {"analysis": r}}}, {K51: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], r["verdict"]),
            *((f"A, M = {n}", a["per_M"][n]["A"], r["per_M"][n]["A"]) for n in a["per_M"]),
        ]
    )
    return rows, leaves


@cache
def k52_recomputed() -> dict:
    return reuse.k52_phase_sweep(reuse_doc(K52))


def k52():
    """Kickoff 52: per waiting qubit, the six-phase fits of the wait test and both Ramseys, Delta = theta_W - theta_R0
    and its two parts, the residuals, with the joint bootstrap refitted on every resample; H52a and H52b."""
    doc, r = reuse_doc(K52), k52_recomputed()
    leaves = compare("Kickoff 52, the phase sweep", {K52: {"archived": {"analysis": r}}}, {K52: doc})
    a = doc["archived"]["analysis"]

    def both(x):
        return f"{x['H52a']} on 143, {x['H52b']} on 144"

    rows = _rows(
        lambda: [
            ("verdict", both(a), both(r)),
            *(
                (f"Delta, M = {n}", a["per_M"][n]["Delta_W_minus_R0"]["deg"], r["per_M"][n]["Delta_W_minus_R0"]["deg"])
                for n in a["per_M"]
            ),
        ]
    )
    return rows, leaves


@cache
def k53_recomputed() -> dict:
    return reuse.k53_revised_check(reuse_doc(K53))


def k53():
    """Kickoff 53: on the four drawn chains at two phases, F_no, F_ref and both Ramseys' losses; the revised residual d1
    and the original d0; H53 on the cells informative by R1, and the original rule's verdict beside it."""
    doc, r = reuse_doc(K53), k53_recomputed()
    leaves = compare("Kickoff 53, the revised check on new chains", {K53: {"archived": {"analysis": r}}}, {K53: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["H53"], r["H53"]),
            ("informative cells", ", ".join(a["informative_cells"]), ", ".join(r["informative_cells"])),
            ("the original rule, beside", a["beside"]["original_rule_verdict"], r["beside"]["original_rule_verdict"]),
            *((f"d1, cell {c['cell']}", c["d1"], d["d1"]) for c, d in zip(a["cells"], r["cells"])),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- Kickoffs 54 and 55 (Amendment A23)
K54 = "ibm_fez/k54-revised-check-day-2.json"
K55 = "ibm_kingston/k55-revised-check.json"


def _revised_rows(a: dict, r: dict, verdict: str) -> list:
    return _rows(
        lambda: [
            ("verdict", a[verdict], r[verdict]),
            ("informative cells", ", ".join(a["informative_cells"]), ", ".join(r["informative_cells"])),
            (
                "the original rule, beside",
                a["original_rule_and_comparison"]["original_rule_verdict"],
                r["original_rule_and_comparison"]["original_rule_verdict"],
            ),
            *((f"d1, cell {c['cell']}", c["d1"], d["d1"]) for c, d in zip(a["cells"], r["cells"])),
        ]
    )


@cache
def k54_recomputed() -> dict:
    return reuse.k54_day_two(reuse_doc(K54))


def k54():
    """Kickoff 54, Day 2: Kickoff 53's analysis on the six fixed chains; H54, the original rule beside it and the lean;
    and, from their own bootstrap, P(0|1), the pulses' cost, the R1 fits and the single-neighbour shifts."""
    doc, r = reuse_doc(K54), k54_recomputed()
    leaves = compare("Kickoff 54, the revised check on a second day", {K54: {"archived": {"analysis": r}}}, {K54: doc})
    return _revised_rows(doc["archived"]["analysis"], r, "H54"), leaves


@cache
def k55_recomputed() -> dict:
    return reuse.k55_kingston(reuse_doc(K55))


def k55():
    """Kickoff 55, ibm_kingston: Kickoff 53's analysis on the four drawn chains; H55, the original rule beside it and
    the lean; and, from their own bootstrap, P(0|1) and the R1 fits."""
    doc, r = reuse_doc(K55), k55_recomputed()
    leaves = compare("Kickoff 55, the revised check on ibm_kingston", {K55: {"archived": {"analysis": r}}}, {K55: doc})
    return _revised_rows(doc["archived"]["analysis"], r, "H55"), leaves


# --------------------------------------------------------------------------- Kickoffs 56 to 62 (Amendment A24)
K56 = "ibm_kingston/k56-phase-sweep.json"
K57 = "ibm_kingston/k57-peak-check.json"
K58 = "ibm_kingston/k58-placement-comparison.json"
K59 = "ibm_kingston/k59-peak-check-day-2.json"
K61 = "ibm_fez/k61-readout-check.json"
K62 = "ibm_fez/k62-peak-check.json"


@cache
def k56_recomputed() -> dict:
    return reuse.k56_phase_sweep(reuse_doc(K56))


def k56():
    """Kickoff 56: per waiting qubit, the six-phase fits of the wait test and both Ramseys, the leftover L = theta_W -
    theta_R1 and the differences beside it, the residuals and the lean, the pulse cost; H56a to H56c."""
    doc, r = reuse_doc(K56), k56_recomputed()
    leaves = compare("Kickoff 56, the phase sweep on ibm_kingston", {K56: {"archived": {"analysis": r}}}, {K56: doc})
    a = doc["archived"]["analysis"]

    def three(x):
        return f"{x['H56a']} on 7, {x['H56b']} on 43, {x['H56c']} on 18"

    rows = _rows(
        lambda: [
            ("verdict", three(a), three(r)),
            *(
                (f"L, M = {n}", a["per_M"][n]["L_W_minus_R1"]["deg"], r["per_M"][n]["L_W_minus_R1"]["deg"])
                for n in a["per_M"]
            ),
        ]
    )
    return rows, leaves


def _peak_rows(a: dict, r: dict, verdict: str) -> list:
    return _rows(
        lambda: [
            ("verdict", a[verdict], r[verdict]),
            ("phi*", str(a["phi_star_deg"]), str(r["phi_star_deg"])),
            ("informative cells", ", ".join(a["informative_cells"]), ", ".join(r["informative_cells"])),
            ("the check at +90, beside", a["check_at_plus90"]["verdict"], r["check_at_plus90"]["verdict"]),
            *(
                (f"d1, cell {c['M']} at phi*", c["d1"], d["d1"])
                for c, d in zip(a["cells_phi_star"], r["cells_phi_star"])
            ),
        ]
    )


@cache
def k57_recomputed() -> dict:
    return reuse.k57_peak_check(reuse_doc(K57))


def k57():
    """Kickoff 57: phi* from job 1's sweep; Kickoff 53's analysis on the four phi* cells; H57, and beside it the check
    at +90, the original rule, job 1's fits and the drift."""
    doc, r = reuse_doc(K57), k57_recomputed()
    leaves = compare("Kickoff 57, the check at the peak phase", {K57: {"archived": {"analysis": r}}}, {K57: doc})
    return _peak_rows(doc["archived"]["analysis"], r, "H57"), leaves


@cache
def k58_recomputed() -> dict:
    return reuse.k58_placement(reuse_doc(K58))


def k58():
    """Kickoff 58: per chain, d1 at phi* and at +90 in one job and D = |d1(+90)| - |d1(phi*)|; H58a to H58c."""
    doc, r = reuse_doc(K58), k58_recomputed()
    leaves = compare("Kickoff 58, the placement comparison", {K58: {"archived": {"analysis": r}}}, {K58: doc})
    a = doc["archived"]["analysis"]

    def three(x):
        return f"{x['H58a']} on 7, {x['H58b']} on 43, {x['H58c']} on 18"

    rows = _rows(
        lambda: [
            ("verdict", three(a), three(r)),
            *((f"D, M = {n}", a["per_chain"][n]["D"], r["per_chain"][n]["D"]) for n in a["per_chain"]),
        ]
    )
    return rows, leaves


@cache
def k59_recomputed() -> dict:
    return reuse.k59_peak_check_day_two(reuse_doc(K59))


def k59():
    """Kickoff 59: Kickoff 57's analysis on a second calibration day, with the zero-wait baselines; H59."""
    doc, r = reuse_doc(K59), k59_recomputed()
    leaves = compare(
        "Kickoff 59, the check at the peak phase on a second day", {K59: {"archived": {"analysis": r}}}, {K59: doc}
    )
    return _peak_rows(doc["archived"]["analysis"], r, "H59"), leaves


@cache
def k61_recomputed() -> dict:
    return reuse.k61_readout(reuse_doc(K61))


def k61():
    """Kickoff 61: per qubit of the sixteen, the measured readout error e with its interval, against the published
    readout error at each stamp in force; H61; the qubits alone against together and the zero-wait baselines."""
    doc, r = reuse_doc(K61), k61_recomputed()
    leaves = compare("Kickoff 61, the readout check on ibm_fez", {K61: {"archived": {"analysis": r}}}, {K61: doc})
    a = doc["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["H61"], r["H61"]),
            (
                "inconsistent qubits",
                ", ".join(a["comparisons"]["at submission"]["inconsistent"]),
                ", ".join(r["comparisons"]["at submission"]["inconsistent"]),
            ),
            *((f"e, qubit {q}", a["per_qubit"][q]["e"], r["per_qubit"][q]["e"]) for q in a["per_qubit"]),
        ]
    )
    return rows, leaves


@cache
def k62_recomputed() -> dict:
    return reuse.k62_peak_check_fez(reuse_doc(K62))


def k62():
    """Kickoff 62: the survey's measured readout against the published table; phi* from job 1; Kickoff 53's analysis on
    the four phi* cells; H62, and beside it the check at +90, the original rule, job 1's fits, the drift and each M's
    readout measured alone."""
    doc, r = reuse_doc(K62), k62_recomputed()
    leaves = compare(
        "Kickoff 62, the check at the peak phase on ibm_fez", {K62: {"archived": {"analysis": r}}}, {K62: doc}
    )
    return _peak_rows(doc["archived"]["analysis"], r, "H62"), leaves


# --------------------------------------------------------------------------- test 7 (Amendment A25)
T7 = "ibm_fez/t7-ramsey-xy.json"


@cache
def t7_recomputed() -> tuple[dict, dict, dict]:
    doc = reuse_doc(T7)
    analysis, boot = reuse.t7_ramsey_xy(doc)
    return analysis, boot, reuse.t7_readings(doc, analysis)


def t7():
    """Test 7: the S and P fits, their held-out errors, the bootstrap's intervals and the verdict, by the package's
    ramsey_xy_fit with the rule's thresholds passed in; the items beside the verdict as the run's analysis fixed them;
    and the readings after the data (the copies' agreement, the weight in execution order, the two halves, the envelope
    centred on P's c)."""
    doc = reuse_doc(T7)
    analysis, boot, readings = t7_recomputed()
    leaves = compare(
        "Test 7, two frequencies on qubit 143",
        {T7: {"archived": {"analysis": analysis, "bootstrap": boot, "readings_after_the_data": readings}}},
        {T7: doc},
    )
    a, r = doc["archived"]["analysis"], analysis
    ra, rr = doc["archived"]["readings_after_the_data"], readings
    rows = _rows(
        lambda: [
            ("verdict", a["verdict"], r["verdict"]),
            ("held-out error, S", a["deciding"]["held_out_error_S"], r["deciding"]["held_out_error_S"]),
            ("held-out error, P", a["deciding"]["held_out_error_P"], r["deciding"]["held_out_error_P"]),
            ("delta, kHz", a["beside"]["3_beat_nodes"]["delta_P_kHz"], r["beside"]["3_beat_nodes"]["delta_P_kHz"]),
            ("b", a["beside"]["2_weight"]["b"], r["beside"]["2_weight"]["b"]),
            (
                "sum of z², Ramsey copies",
                ra["A_copy_agreement"]["ramsey"]["sum_z2"],
                rr["A_copy_agreement"]["ramsey"]["sum_z2"],
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- test 7's execution spans (Amendment A26)
T7_SPANS = "ibm_fez/spans-t7.json"
T7_SPAN_READINGS = "ibm_fez/t7-span-readings.json"


@cache
def t7_spans_recomputed() -> tuple[dict, dict]:
    spans = reuse_doc(T7_SPANS)
    return reuse.t7_spans(spans), reuse.t7_span_readings(reuse_doc(T7), spans)


def t7_spans():
    """Test 7's execution spans: the durations, runs of positions and gaps the span record derives from the provider's
    starts, stops and positions; and the readings against the spans (the weight per span, the boundaries' blocks and
    neighbours, the copies check split by span)."""
    derived, readings = t7_spans_recomputed()
    docs = {T7_SPANS: reuse_doc(T7_SPANS), T7_SPAN_READINGS: reuse_doc(T7_SPAN_READINGS)}
    leaves = compare("Test 7, the execution spans", {T7_SPANS: derived, T7_SPAN_READINGS: readings}, docs)
    a = docs[T7_SPAN_READINGS]
    rows = _rows(
        lambda: [
            *(
                (f"weight, span {x['span']}", x["weighted_mean"], y["weighted_mean"])
                for x, y in zip(a["weight_per_span"], readings["weight_per_span"])
            ),
            (
                "sum of z², same span",
                a["copies_by_span"]["same_span"]["sum_z2"],
                readings["copies_by_span"]["same_span"]["sum_z2"],
            ),
            (
                "sum of z², cross span",
                a["copies_by_span"]["cross_span"]["sum_z2"],
                readings["copies_by_span"]["cross_span"]["sum_z2"],
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- tests 8 to 11 (A27, finding 29)
T9_SCAN = "ibm_kingston/t9-day2-scan.json"
T8_T9_SPANS = "ibm_kingston/spans-t8-t9.json"
T10_MONITOR = "ibm_kingston/t10-monitor.json"
T11_MONITOR = "ibm_fez/t11-day2-monitor.json"


@cache
def t10_recomputed() -> dict:
    return reuse.t10_monitor(reuse_doc(T10_MONITOR))


@cache
def t11_recomputed() -> tuple[dict, dict]:
    doc = reuse_doc(T11_MONITOR)
    return reuse.t11_job1(doc), reuse.t11_monitor(doc)


@cache
def t9_recomputed() -> dict:
    return reuse.t9_job1_43_134(reuse_doc(T9_SCAN))


def t10():
    """Test 10, the phase monitor: every qubit's phase switches within spans and at their boundaries, its levels,
    slopes and verdict per job, the counts of verdicts and the verdicts pooled over jobs 1 and 2, from the counts and
    the provider's span record by manacitra.wait.monitor_phase."""
    m = t10_recomputed()
    docs = {T10_MONITOR: reuse_doc(T10_MONITOR)}
    leaves = compare("Test 10, the phase monitor", {T10_MONITOR: {"archived": {"analysis": m}}}, docs)
    a = docs[T10_MONITOR]["archived"]["analysis"]
    rows = _rows(
        lambda: [
            (f"job {j}, {w}", a["count_by_job"][j][w], m["count_by_job"][j][w])
            for j in ("1", "2", "3")
            for w in ("QUIET", "SWITCHES AT BOUNDARIES ONLY", "SWITCHES WITHIN SPANS", "NOT USABLE")
        ]
    )
    return rows, leaves


def t11():
    """Test 11, day 2 and the monitor: job 1's fits, held-out errors, bootstrap, verdict, readings and weight per
    span by the functions the run used (t7_ramsey_xy, t7_readings, t7_spans, t7_span_readings) with its seeds; jobs
    2 and 3's phase and weight per repeat, switches, weight per span, boundary table and verdicts by
    manacitra.wait.monitor_phase and monitor_weight; the pooled verdicts and the gap between the jobs."""
    j1, mon = t11_recomputed()
    docs = {T11_MONITOR: reuse_doc(T11_MONITOR)}
    mine = {"jobs": {"1": j1, **mon["jobs"]}, "pooled": mon["pooled"], "gap_between_jobs_2_and_3": mon["gap"]}
    leaves = compare("Test 11, day 2 and the monitor", {T11_MONITOR: {"archived": {"analysis": mine}}}, docs)
    a = docs[T11_MONITOR]["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("job 1, verdict", a["jobs"]["1"]["verdict"], j1["verdict"]),
            (
                "job 1, delta (MHz)",
                a["jobs"]["1"]["analysis"]["fits"]["P"]["params"]["delta_MHz"],
                j1["analysis"]["fits"]["P"]["params"]["delta_MHz"],
            ),
            (
                "job 1, b",
                a["jobs"]["1"]["analysis"]["fits"]["P"]["params"]["b"],
                j1["analysis"]["fits"]["P"]["params"]["b"],
            ),
            *((f"job {j}, phase", a["jobs"][j]["phase_verdict"], mon["jobs"][j]["phase_verdict"]) for j in ("2", "3")),
            *(
                (f"job {j}, weight", a["jobs"][j]["weight_verdict"], mon["jobs"][j]["weight_verdict"])
                for j in ("2", "3")
            ),
        ]
    )
    return rows, leaves


def t9_job1():
    """Test 9, job 1 on 43 and 134: test 7's rule on day 2 by manacitra.wait.ramsey_xy_fit with the rule's thresholds
    and the run's seeds, the verdict read from its clauses."""
    m = t9_recomputed()
    docs = {T9_SCAN: reuse_doc(T9_SCAN)}
    leaves = compare("Test 9, job 1 on 43 and 134", {T9_SCAN: {"archived": {"fits_job1_43_134": {"qubits": m}}}}, docs)
    a = docs[T9_SCAN]["archived"]["fits_job1_43_134"]["qubits"]
    rows = _rows(lambda: [(f"qubit {q}, verdict", a[q]["verdict"], m[q]["verdict"]) for q in ("43", "134")])
    return rows, leaves


def t8_t9_spans():
    """Tests 8 and 9's execution spans: each job's durations, runs of positions and gaps, derived from the provider's
    starts, stops and positions (t7_spans, A26's derivation)."""
    m = reuse.kingston_spans(reuse_doc(T8_T9_SPANS))
    docs = {T8_T9_SPANS: reuse_doc(T8_T9_SPANS)}
    leaves = compare("Tests 8 and 9, the execution spans", {T8_T9_SPANS: m}, docs)
    a = docs[T8_T9_SPANS]["jobs"]
    rows = _rows(
        lambda: [
            (f"test {x['test'][1:]} job {x['job']}, spans", x["n_spans"], y["n_spans"]) for x, y in zip(a, m["jobs"])
        ]
    )
    return rows, leaves


T11_DAY3 = "ibm_fez/t11-day3-monitor.json"
T15_READ = "ibm_fez/t15-error-model-read.json"
T16_READ = "ibm_fez/t16-day3-per-shot-read.json"
T17_RUN = "ibm_fez/t17-long-monitor.json"


@cache
def t11_day3_recomputed() -> tuple[dict, dict]:
    doc = reuse_doc(T11_DAY3)
    return reuse.t11_job1(doc), reuse.t11_monitor(doc)


@cache
def t16_recomputed() -> dict:
    return reuse.t16_day3_read(reuse_doc(T16_READ), reuse_doc(T15_READ), reuse_doc(T11_DAY3))


@cache
def t17_recomputed() -> dict:
    return reuse.t17_read(reuse_doc(T17_RUN))


def t11_day3():
    """Test 11 on a third day: job 1's fits, held-out errors, bootstrap, verdict, readings and weight per span by the
    functions day 2 used, with day 2's seeds; jobs 2 and 3's phase and weight per repeat, switches, weight per span,
    boundary table and verdicts by manacitra.wait.monitor_phase and monitor_weight; the pooled verdicts and the gap
    between the jobs (Amendment A28)."""
    j1, mon = t11_day3_recomputed()
    docs = {T11_DAY3: reuse_doc(T11_DAY3)}
    mine = {"jobs": {"1": j1, **mon["jobs"]}, "pooled": mon["pooled"], "gap_between_jobs_2_and_3": mon["gap"]}
    leaves = compare("Test 11 on a third day", {T11_DAY3: {"archived": {"analysis": mine}}}, docs)
    a = docs[T11_DAY3]["archived"]["analysis"]
    rows = _rows(
        lambda: [
            ("verdict", a["jobs"]["1"]["verdict"], j1["verdict"]),
            (
                "job 1, delta (MHz)",
                a["jobs"]["1"]["analysis"]["fits"]["P"]["params"]["delta_MHz"],
                j1["analysis"]["fits"]["P"]["params"]["delta_MHz"],
            ),
            (
                "job 1, b",
                a["jobs"]["1"]["analysis"]["fits"]["P"]["params"]["b"],
                j1["analysis"]["fits"]["P"]["params"]["b"],
            ),
            *((f"job {j}, phase", a["jobs"][j]["phase_verdict"], mon["jobs"][j]["phase_verdict"]) for j in ("2", "3")),
            *(
                (f"job {j}, weight", a["jobs"][j]["weight_verdict"], mon["jobs"][j]["weight_verdict"])
                for j in ("2", "3")
            ),
        ]
    )
    return rows, leaves


def _mirror_jobs(jobs: dict) -> dict:
    return {k: {"qubits": {"143": {"waits": {"monitor": {"spans": j["spans"]}}}}} for k, j in jobs.items()}


def t16():
    """Test 16, the per-shot read of day 3: every monitor span's ratio, duty, lag, correlation time and sd, the four
    boundaries with their sensitivities, the jobs and the day means, recomputed through manacitra.wait's
    two_state_reading, time_average_sd and boundary_ratio from the sweep means the read published (Amendment A28)."""
    m = t16_recomputed()
    docs = {T16_READ: reuse_doc(T16_READ)}
    mine = {
        "jobs": _mirror_jobs(m["jobs"]),
        **{
            k: m[k]
            for k in ("boundaries", "between_jobs", "beside_day_means", "beside_middle_minus_ends", "job1_borrowed")
        },
    }
    leaves = compare("Test 16, the per-shot read of day 3", {T16_READ: {"archived": {"analysis": mine}}}, docs)
    a = docs[T16_READ]["archived"]["analysis"]
    rows = _rows(
        lambda: [
            *(
                (f"boundary {i}", b["word"], x["word"])
                for i, (b, x) in enumerate(zip(a["boundaries"], m["boundaries"]))
            ),
            ("between jobs 2 and 3", a["between_jobs"]["rows"][0]["word"], m["between_jobs"]["rows"][0]["word"]),
        ]
    )
    return rows, leaves


def t17():
    """Test 17, the per-shot read and the middle test: every monitor span of jobs A1, A2 and B1, the nine boundaries,
    the jobs, and the middle test's contrasts, Z and word, recomputed through manacitra.wait from the sweep means the
    read published and the provider's span times (Amendment A28)."""
    m = t17_recomputed()
    docs = {T17_RUN: reuse_doc(T17_RUN)}
    mine = {
        "jobs": _mirror_jobs(m["jobs"]),
        **{k: m[k] for k in ("boundaries", "between_jobs", "between_jobs_job_rows", "middle_test")},
    }
    leaves = compare(
        "Test 17, the per-shot read and the middle test", {T17_RUN: {"archived": {"per_shot_read": mine}}}, docs
    )
    a = docs[T17_RUN]["archived"]["per_shot_read"]
    rows = _rows(
        lambda: [
            ("verdict", a["middle_test"]["pooled"]["word"], m["middle_test"]["pooled"]["word"]),
            *(
                (f"boundary {i}", b["word"], x["word"])
                for i, (b, x) in enumerate(zip(a["boundaries"], m["boundaries"]))
            ),
        ]
    )
    return rows, leaves


# --------------------------------------------------------------------------- tests 18 to 21 (A29, findings 31 to 33)
T18_RUN = "ibm_fez/t18-two-monitors.json"
T19_DATE1 = "ibm_fez/t19-readout-date1.json"
T20_RUN = "ibm_fez/t20-fifth-date.json"
T21_RUN = "ibm_kingston/t21-two-qubits.json"
T20_WORDS = ("CONFIRMED ON THE FIFTH DATE", "NOT CONFIRMED ON THE FIFTH DATE")
T22_RUN = "ibm_fez/t22-sixth-date.json"
T23_RUN = "ibm_fez/t23-asymmetry-and-hadamard.json"
T24_RUN = "ibm_fez/t24-seventh-date.json"
T22_SPAN_READINGS = "ibm_fez/t22-span-readings.json"
T24_SPAN_READINGS = "ibm_fez/t24-span-readings.json"


@cache
def t18_recomputed() -> dict:
    return reuse.monitor_per_shot_read(reuse_doc(T18_RUN)["archived"]["per_shot_read"], ("job1", "job2"))


@cache
def t19_recomputed() -> dict:
    return reuse.t19_classes(reuse_doc(T19_DATE1))


@cache
def t20_recomputed() -> tuple[dict, dict]:
    doc = reuse_doc(T20_RUN)
    j1 = reuse.t11_job1(doc, doc["archived"]["analysis"]["jobs"]["1"]["seeds"], T20_WORDS)
    return j1, reuse.monitor_per_shot_read(doc["archived"]["per_shot_read"], ("job2", "job3"), middle=False)


@cache
def t22_recomputed() -> dict:
    doc = reuse_doc(T22_RUN)
    return reuse.t22_scan(doc, doc["archived"]["analysis"]["jobs"]["2"]["seeds"])


@cache
def t24_recomputed() -> dict:
    """Test 24's scan by test 22's analysis, unchanged, with test 24's seeds (A32)."""
    doc = reuse_doc(T24_RUN)
    return reuse.t22_scan(doc, doc["archived"]["analysis"]["jobs"]["2"]["seeds"])


@cache
def a32_spans_recomputed() -> dict:
    return {
        T22_SPAN_READINGS: reuse.a32_span_readings(reuse_doc(T22_RUN)),
        T24_SPAN_READINGS: reuse.a32_span_readings(reuse_doc(T24_RUN)),
    }


def analyse_t23_module():
    """Test 23's analysis as published beside its record, byte for byte with the digest issue 86 carries (A31). It is
    imported with no bytecode written: a __pycache__ under data/ would be one more file than data/SHA256SUMS lists."""
    import importlib.util
    import sys

    path = ar.data_dir() / "ibm_fez" / "analyse_t23.py"
    spec = importlib.util.spec_from_file_location("analyse_t23", path)
    mod = importlib.util.module_from_spec(spec)
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = old
    return mod


@cache
def t23_recomputed() -> dict:
    """Each job's card from its counts file as the record holds it, by analyse_t23.analyse, the versions aside."""
    mod = analyse_t23_module()
    doc = reuse_doc(T23_RUN)
    return {j: mod.analyse(doc["counts_files"][j]["content"]) for j in ("A", "B")}


@cache
def t21_recomputed() -> dict:
    return reuse.t21_job1(reuse_doc(T21_RUN))


def _per_shot_mirror(m: dict) -> dict:
    return {"jobs": _mirror_jobs(m["jobs"]), **{k: v for k, v in m.items() if k != "jobs"}}


def t18():
    """Test 18, the per-shot read and the middle test: every monitor span of its two jobs, the four boundaries, the
    jobs and the row between them, and the middle test's contrasts, Z and word, recomputed through manacitra.wait from
    the sweep means the read published and the provider's span times, as test 17's (Amendment A29)."""
    m = t18_recomputed()
    docs = {T18_RUN: reuse_doc(T18_RUN)}
    leaves = compare(
        "Test 18, the per-shot read and the middle test",
        {T18_RUN: {"archived": {"per_shot_read": _per_shot_mirror(m)}}},
        docs,
    )
    a = docs[T18_RUN]["archived"]["per_shot_read"]
    rows = _rows(
        lambda: [
            ("verdict", a["middle_test"]["pooled"]["word"], m["middle_test"]["pooled"]["word"]),
            *(
                (f"boundary {i}", b["word"], x["word"])
                for i, (b, x) in enumerate(zip(a["boundaries"], m["boundaries"]))
            ),
            ("between the jobs", a["between_jobs"][0]["word"], m["between_jobs"][0]["word"]),
        ]
    )
    return rows, leaves


def t19_date1():
    """Test 19, date 1 of the readout series: every qubit's P(1|0), P(0|1), measured readout error, its se, the
    published error at the stamp in force at submission, their difference and class, the counts of the classes and the
    date's word, from the survey's counts and the published table saved before the job (Amendment A29)."""
    m = t19_recomputed()
    docs = {T19_DATE1: reuse_doc(T19_DATE1)}
    leaves = compare("Test 19, date 1 of the readout series", {T19_DATE1: {"archived": {"classes": m}}}, docs)
    a = docs[T19_DATE1]["archived"]["classes"]
    rows = _rows(
        lambda: [
            ("verdict", a["word"], m["word"]),
            *((c, a["counts"][c], m["counts"][c]) for c in a["counts"]),
        ]
    )
    return rows, leaves


def t20():
    """Test 20, qubit 143 on a fifth date: job 1's fits, held-out errors, bootstrap, verdict, readings and weight per
    span by the functions test 11 used, with test 11's seeds and test 20's own bootstrap seed; and the per-shot read
    of jobs 2 and 3, every span, boundary and the row between the jobs, as test 17's (Amendment A29)."""
    j1, ps = t20_recomputed()
    docs = {T20_RUN: reuse_doc(T20_RUN)}
    mine = {"analysis": {"jobs": {"1": j1}}, "per_shot_read": _per_shot_mirror(ps)}
    leaves = compare("Test 20, qubit 143 on a fifth date", {T20_RUN: {"archived": mine}}, docs)
    a = docs[T20_RUN]["archived"]
    P = a["analysis"]["jobs"]["1"]["analysis"]["fits"]["P"]["params"]
    rows = _rows(
        lambda: [
            ("verdict", a["analysis"]["jobs"]["1"]["verdict"], j1["verdict"]),
            ("job 1, delta (MHz)", P["delta_MHz"], j1["analysis"]["fits"]["P"]["params"]["delta_MHz"]),
            ("job 1, b", P["b"], j1["analysis"]["fits"]["P"]["params"]["b"]),
            *(
                (f"boundary {i}", b["word"], x["word"])
                for i, (b, x) in enumerate(zip(a["per_shot_read"]["boundaries"], ps["boundaries"]))
            ),
        ]
    )
    return rows, leaves


def t21():
    """Test 21, job 1 on ibm_kingston's qubits 11 and 95: test 9's rule on each qubit's bit by
    manacitra.wait.ramsey_xy_fit with the run's seeds, the usable rule from the job's own readout circuits, each
    qubit's verdict and word, and the count (Amendment A29)."""
    m = t21_recomputed()
    docs = {T21_RUN: reuse_doc(T21_RUN)}
    leaves = compare("Test 21, job 1 on qubits 11 and 95", {T21_RUN: {"archived": {"job1": m}}}, docs)
    a = docs[T21_RUN]["archived"]["job1"]["qubits"]
    rows = _rows(
        lambda: [
            ("verdict", a["95"]["t21"]["word"], m["qubits"]["95"]["t21"]["word"]),
            ("qubit 11, usable", a["11"]["usable"], m["qubits"]["11"]["usable"]),
            ("qubit 11, table reading", a["11"]["table_reading"], m["qubits"]["11"]["table_reading"]),
        ]
    )
    return rows, leaves


def t22():
    """Test 22, qubit 143's scan on its sixth date (finding 34): job 2's fits, held-out errors, bootstrap, verdict and
    readings by the functions test 20's job 1 was read with, with the run's seeds (S 7302, P 7303, bootstrap 22304, T
    7305, periodogram 7306), its split and weight, the spans the provider recorded and its readout, from the counts
    (Amendment A30). The bets' card is checked in tests/test_sandhi.py."""
    m = t22_recomputed()
    docs = {T22_RUN: reuse_doc(T22_RUN)}
    leaves = compare(
        "Test 22, qubit 143's scan on its sixth date", {T22_RUN: {"archived": {"analysis": {"jobs": {"2": m}}}}}, docs
    )
    a = docs[T22_RUN]["archived"]["analysis"]["jobs"]["2"]
    P = a["analysis"]["fits"]["P"]["params"]
    rows = _rows(
        lambda: [
            ("verdict", a["package_verdict"], m["package_verdict"]),
            ("job 2, delta (MHz)", P["delta_MHz"], m["analysis"]["fits"]["P"]["params"]["delta_MHz"]),
            ("job 2, b", P["b"], m["analysis"]["fits"]["P"]["params"]["b"]),
        ]
    )
    return rows, leaves


def t24():
    """Test 24, qubit 143's scan on its seventh date (finding 36): job 2's fits, held-out errors, bootstrap, verdict and
    readings by test 22's analysis, unchanged, with the run's seeds (S 7302, P 7303, bootstrap 24304, T 7305,
    periodogram 7306), its split and weight, the spans the provider recorded and its readout, from the counts
    (Amendment A32). The bets' card is checked in tests/test_sandhi.py."""
    m = t24_recomputed()
    docs = {T24_RUN: reuse_doc(T24_RUN)}
    leaves = compare(
        "Test 24, qubit 143's scan on its seventh date", {T24_RUN: {"archived": {"analysis": {"jobs": {"2": m}}}}}, docs
    )
    a = docs[T24_RUN]["archived"]["analysis"]["jobs"]["2"]
    P = a["analysis"]["fits"]["P"]["params"]
    rows = _rows(
        lambda: [
            ("verdict", a["package_verdict"], m["package_verdict"]),
            ("job 2, delta (MHz)", P["delta_MHz"], m["analysis"]["fits"]["P"]["params"]["delta_MHz"]),
            ("job 2, b", P["b"], m["analysis"]["fits"]["P"]["params"]["b"]),
        ]
    )
    return rows, leaves


def a32_spans():
    """The scans of tests 22 and 24 read by execution span, with Amendment A26's reading unchanged, and what stands
    beside it by ruling R1: the note, each span's runs of positions and the listed positions' spans (Amendment A32;
    readings after the data, under no rule)."""
    m = a32_spans_recomputed()
    docs = {f: reuse_doc(f) for f in m}
    leaves = compare("Tests 22 and 24, the scans by execution span", m, docs)
    rows = _rows(
        lambda: [
            *(
                (f"{f[8:11]}, weight, span {x['span']}", x["weighted_mean"], y["weighted_mean"])
                for f in m
                for x, y in zip(docs[f]["weight_per_span"], m[f]["weight_per_span"])
            ),
            *(
                (
                    f"{f[8:11]}, sum of z², {k}",
                    docs[f]["copies_by_span"][k]["sum_z2"],
                    m[f]["copies_by_span"][k]["sum_z2"],
                )
                for f in m
                for k in ("same_span", "cross_span")
            ),
        ]
    )
    return rows, leaves


def t23():
    """Test 23, the measured readout asymmetry against the bias after a Hadamard (finding 35): every field of each
    job's card, the versions aside, from the job's counts file by the published analyse_t23.py (Amendment A31)."""
    m = t23_recomputed()
    docs = {T23_RUN: reuse_doc(T23_RUN)}
    leaves = compare("Test 23, the asymmetry and the Hadamard", {T23_RUN: {"archived": {"cards": m}}}, docs)
    a = docs[T23_RUN]["archived"]["cards"]
    rows = _rows(
        lambda: [
            ("verdict", a["A"]["measured"]["all"]["word"], m["A"]["measured"]["all"]["word"]),
            *(
                (f"job {j}, {k}", a[j][k]["all"]["word"], m[j][k]["all"]["word"])
                for j in ("A", "B")
                for k in ("measured", "published")
            ),
        ]
    )
    return rows, leaves


def p11_from(counts, n_pairs):
    from manacitra.keptshare import p11_from_bitstrings

    return p11_from_bitstrings(counts, n_pairs).tolist()


CASES = {
    "Kickoff 31, ibm_fez": lambda: k31("ibm_fez"),
    "Kickoff 31, ibm_kingston": lambda: k31("ibm_kingston"),
    "Kickoff 29 settling run and Kickoff 31 step 0, ibm_fez": lambda: k31_baseline("ibm_fez"),
    "Kickoff 29 settling run and Kickoff 31 step 0, ibm_kingston": lambda: k31_baseline("ibm_kingston"),
    "Kickoff 32, ibm_fez": lambda: k32("ibm_fez")[:2],
    "Kickoff 32, ibm_kingston": lambda: k32("ibm_kingston")[:2],
    "Kickoff 33, ibm_fez": lambda: k33("ibm_fez")[:2],
    "Kickoff 33, ibm_kingston": lambda: k33("ibm_kingston")[:2],
    "Kickoff 36, arm 1": lambda: k36(1),
    "Kickoff 36, arm 2": lambda: k36(2),
    "Kickoff 36, arm 3": lambda: k36(3),
    "Kickoff 36, persistence, static days": lambda: k36_persistence("static")[:2],
    "Kickoff 36, persistence, scrambled days": lambda: k36_persistence("scrambled")[:2],
    "Kickoff 34b, Rigetti Cepheus-1-108Q": lambda: k34b()[:2],
    "Kickoff 34b, after the fact: 20 pairs": k34b_after_the_fact,
    "Kickoff 37, Rigetti Cepheus-1-108Q": lambda: k37()[:2],
    "Kickoff 37, after the fact": k37_after_the_fact,
    "Kickoff 35, ibm_fez": lambda: k35()[:2],
    "Kickoff 38, Rigetti Cepheus-1-108Q": lambda: k38()[:2],
    "Kickoff 40, stage 1, placement": k40_placement,
    "Kickoff 40, stage 2, the map": k40_map,
    "Kickoff 40, after the fact": k40_after_the_fact,
    "Kickoff 40, stage 3, the payoff": k40_payoff,
    "Kickoff 40, figures and ideal values": k40_inputs,
    "Kickoff 41, Part A, the map a day later": k41_map,
    "Kickoff 41, Part B, the payoff with the day-old scores": k41_payoff,
    "Kickoff 41, figures and programs": k41_inputs,
    "Kickoff 42, Day 1": k42_day1,
    "Kickoff 42, Day 2": k42_day2,
    "Kickoff 42, after the fact": k42_after_the_fact,
    "Kickoff 42, ideal values, figures and programs": k42_inputs,
    "Kickoff 43, Job 1, the map": k43_map,
    "Kickoff 43, Job 2, the run": k43_run,
    "Kickoff 44, the reuse-cost probe": k44,
    "Kickoff 45, the collapse taken apart": k45,
    "Kickoff 46, the middle line": k46,
    "Kickoff 47, the wait": k47,
    "Kickoff 48, the wait test on hardware": k48,
    "Kickoff 49, the wait test on a second day": k49,
    "Kickoff 50, the neighbour test": k50,
    "Kickoff 51, a known offset": k51,
    "Kickoff 52, the phase sweep": k52,
    "Kickoff 53, the revised check on new chains": k53,
    "Kickoff 54, the revised check on a second day": k54,
    "Kickoff 55, the revised check on ibm_kingston": k55,
    "Kickoff 56, the phase sweep on ibm_kingston": k56,
    "Kickoff 57, the check at the peak phase": k57,
    "Kickoff 58, the placement comparison": k58,
    "Kickoff 59, the check at the peak phase on a second day": k59,
    "Kickoff 61, the readout check on ibm_fez": k61,
    "Kickoff 62, the check at the peak phase on ibm_fez": k62,
    "Test 7, two frequencies on qubit 143": t7,
    "Test 7, the execution spans": t7_spans,
    "Tests 8 and 9, the execution spans": t8_t9_spans,
    "Test 9, job 1 on 43 and 134": t9_job1,
    "Test 10, the phase monitor": t10,
    "Test 11, day 2 and the monitor": t11,
    "Test 11 on a third day": t11_day3,
    "Test 16, the per-shot read of day 3": t16,
    "Test 17, the per-shot read and the middle test": t17,
    "Test 18, the per-shot read and the middle test": t18,
    "Test 19, date 1 of the readout series": t19_date1,
    "Test 20, qubit 143 on a fifth date": t20,
    "Test 21, job 1 on qubits 11 and 95": t21,
    "Test 22, qubit 143's scan on its sixth date": t22,
    "Test 23, the asymmetry and the Hadamard": t23,
    "Test 24, qubit 143's scan on its seventh date": t24,
    "Tests 22 and 24, the scans by execution span": a32_spans,
}

#: The acceptance bar as the kickoff states it (the other cases are reproduced too)
REQUIRED = {
    "Kickoff 31, ibm_fez": "DIAGNOSTIC",
    "Kickoff 31, ibm_kingston": "DIAGNOSTIC",
    "Kickoff 33, ibm_fez": "USEFUL",
    "Kickoff 33, ibm_kingston": "NOT SETTLED",
    "Kickoff 36, arm 1": "NOISE",
    "Kickoff 36, arm 2": "DIAGNOSTIC",
    "Kickoff 34b, Rigetti Cepheus-1-108Q": "MAP PRESENT",
    "Kickoff 37, Rigetti Cepheus-1-108Q": "PLACEMENT",
    "Kickoff 35, ibm_fez": "HOLDS",
    "Kickoff 38, Rigetti Cepheus-1-108Q": "ACTIVITY",
    "Kickoff 40, stage 1, placement": "PINNED",
    "Kickoff 40, stage 2, the map": "DIAGNOSTIC",
    "Kickoff 40, stage 3, the payoff": "NOT SETTLED",
    "Kickoff 41, Part A, the map a day later": "HOLDS",
    "Kickoff 41, Part B, the payoff with the day-old scores": "USEFUL",
    "Kickoff 42, Day 1": "SPREAD",
    "Kickoff 42, Day 2": "HOLDS",
    "Kickoff 43, Job 1, the map": "NOT SETTLED",
    "Kickoff 43, Job 2, the run": "USEFUL FOR REUSE",
    "Kickoff 44, the reuse-cost probe": "NOT SUPPORTED",
    "Kickoff 45, the collapse taken apart": "REPEATS",
    "Kickoff 46, the middle line": "NOT SUPPORTED",
    "Kickoff 47, the wait": "SUPPORTED",
    "Kickoff 48, the wait test on hardware": "AGREE",
    "Kickoff 49, the wait test on a second day": "DISAGREE",
    "Kickoff 50, the neighbour test": "NOT SUPPORTED",
    "Kickoff 51, a known offset": "SUPPORTED",
    "Kickoff 52, the phase sweep": "DIFFERENT on 143, DIFFERENT on 144",
    "Kickoff 53, the revised check on new chains": "AGREE",
    "Kickoff 54, the revised check on a second day": "AGREE",
    "Kickoff 55, the revised check on ibm_kingston": "DISAGREE",
    "Kickoff 56, the phase sweep on ibm_kingston": "LARGE on 7, NOT SETTLED on 43, SMALL on 18",
    "Kickoff 57, the check at the peak phase": "AGREE",
    "Kickoff 58, the placement comparison": "PEAK SMALLER on 7, PEAK SMALLER on 43, NOT SEPARATED on 18",
    "Kickoff 59, the check at the peak phase on a second day": "AGREE",
    "Kickoff 61, the readout check on ibm_fez": "PUBLISHED NOT READABLE",
    "Kickoff 62, the check at the peak phase on ibm_fez": "AGREE",
    "Test 7, two frequencies on qubit 143": "TWO FIXED FREQUENCIES",
    "Test 11 on a third day": "CONFIRMED ON DAY 2",
    "Test 17, the per-shot read and the middle test": "NOT SEEN",
    "Test 18, the per-shot read and the middle test": "NOT SEEN",
    "Test 19, date 1 of the readout series": "MIXED",
    "Test 20, qubit 143 on a fifth date": "CONFIRMED ON THE FIFTH DATE",
    "Test 21, job 1 on qubits 11 and 95": "NOT CONFIRMED ON A LATER DATE",
    "Test 22, qubit 143's scan on its sixth date": "TWO FIXED FREQUENCIES",
    "Test 23, the asymmetry and the Hadamard": "NOT SEPARATED FROM A CONSTANT",
    "Test 24, qubit 143's scan on its seventh date": "TWO FIXED FREQUENCIES",
}
