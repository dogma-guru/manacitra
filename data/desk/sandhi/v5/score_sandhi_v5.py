"""Sandhi version 5: the scorer for the new readings (bets 3.1 to 3.3, section 4, section 6).

Mantri, 17 December 2026. Third version, after the second reader's third pass. DRAFT, to be
hashed with the bets. It scores nothing until then.

It reads one run of design D5 (M0, S, M1, M2) from its hand-back files and nothing else:
  a stamps file: the stretch of calibration history that was read, and every change in it;
  the scan's counts file (for its span times) and fits file (the two-line P fit, the package's word);
  for each monitor, its counts file (labels, counts, execution spans) and its per-shot arrays.
Version 4.1's carried outcomes are scored by version 4.1's own scorer, not here.

Usage
  python3 score_sandhi_v5.py --src REPO/src --stamps STAMPS.json --out CARD.json \
      --scan COUNTS FITS --scan-job KEY --m1 COUNTS NPZ --m2 COUNTS NPZ [--m0 COUNTS NPZ]
  python3 score_sandhi_v5.py --worked-cases       (the rules alone, no data)
  python3 score_sandhi_v5.py --grid               (the rules against exact arithmetic)

--src is the src/ folder of the public package at v0.11.0 (it needs numpy and scipy). From it the
scorer takes the sharing ratio, the correlation lag and the error of a duty as a time average.
It does NOT take the package's threshold or its split of sweeps: see below.

THE DESIGN IS ENFORCED. A monitor job must be test 20's monitor: 300 circuits of 1,000 shots, a
readout pair, 148 repeats of X then Y at 5.6 us, a readout pair. Files that are not that, or that
disagree with each other, are INPUT REFUSED and nothing is scored.

HIGH OR LOW, IN WHOLE NUMBERS. A sweep's Y total is a count of ones over the span's rows. The
threshold is the midpoint of the 10th and 90th percentiles of those totals, by linear
interpolation, as the package defines it. Both are computed here as exact fractions. A sweep is
high if its total is above the threshold, and a sweep exactly on it is low.

A VALUE ON A BOUND. Every other quantity is computed in double precision. The double's shortest
decimal spelling that reads back to the same double is then rounded to ten decimal places, half to
even, and only then compared with its bound. The bounds are exact decimals.

TIMES are read to the microsecond; finer digits are dropped. A time with no zone is read as UTC.

EVERY RUN OF THE SCORER ENDS IN A CARD: words for the bets, or INPUT REFUSED with a reason, or
SCORER ERROR if the scorer itself fails. It names no cause for anything it reads.
"""
import argparse
import datetime as dt
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_EVEN
from fractions import Fraction

# ---------------------------------------------------------------- the numbers the draft fixes
D = Decimal
VERSION = "DRAFT scorer, third version, not hashed"
T_MONITOR_US = 5.6                    # the monitor's wait
WAIT_TOLERANCE_US = 1e-6              # how close a label's scheduled wait must be to it
N_CIRCUITS, N_SHOTS, N_REPEATS = 300, 1000, 148   # test 20's monitor
TOL_DEG = D("8")                      # bet 3.1: a comparison beyond this is a miss
SPAN_DUTY = (D("0.18"), D("0.52"))    # bet 3.2, each span, both ends inside
MEAN_DUTY = (D("0.25"), D("0.46"))    # bet 3.2, the mean, both ends inside
GAP_FLOOR = D("0.05")                 # bet 3.3: a gap below this counts against
M0_NEAR = D("0.06")                   # section 4: within this is near
SEPARATION_MIN = D("0.55")            # a span's two states in Y; the scan's two lines in Y
LENGTH_MIN = D("0.05")                # a state shorter than this gives no direction
MAX_GAP_S = D("600")                  # scan to monitor span; M0 to scan
MIN_SPANS = 4                         # fewer spans, the bet is not read
MIN_M0_SPANS = 2
MIN_REPEATS = 10                      # fewer whole repeats, the span is not read
SCAN_WORD = "TWO FIXED FREQUENCIES"   # the package's word for a scan the bets can use
QUBIT, BACKEND = 143, "ibm_fez"
REF_17_NOV = dict(high=75.72303350543878, low=-102.895378193424)   # the scan's directions on 17 November 2026
FIT_KEYS = ("c", "A", "tau_prime_us", "Delta0_MHz", "phi0_rad", "delta_MHz", "b")


class InputRefused(Exception):
    """The hand-back's files are not the designed run, or do not agree with each other."""


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def q(x):
    """The convention for a value on a bound."""
    x = float(x)
    if not math.isfinite(x):
        raise InputRefused("a quantity to be compared is not a finite number")
    if abs(x) >= 1e12:                      # far from every bound; ten places are beyond a double's digits there
        return D(repr(x))
    return D(repr(x)).quantize(D("1e-10"), rounding=ROUND_HALF_EVEN)


# ---------------------------------------------------------------- the rules, with no files
def threshold_of(totals):
    """The midpoint of the 10th and 90th percentiles of the sweeps' Y totals, linear interpolation
    between order statistics at rank p (n - 1) / 100, as an exact fraction, in units of counts."""
    t = sorted(int(v) for v in totals)
    n = len(t)

    def pct(p):
        h = Fraction(p * (n - 1), 100)
        i = h.numerator // h.denominator
        return Fraction(t[i]) + (Fraction(t[i + 1]) - t[i]) * (h - i) if i + 1 < n else Fraction(t[i])
    return (pct(10) + pct(90)) / 2


def split_sweeps(totals):
    """Which sweeps are high: those whose total is above the threshold. Exact; a tie is low."""
    th = threshold_of(totals)
    return [int(v) * th.denominator > th.numerator for v in totals], th


def angle_deg(x, y, c):
    return math.degrees(math.atan2(y - c, x - c))


def arc_deg(a, b):
    """a less b, the shorter way round, signed, in degrees."""
    return (a - b + 180.0) % 360.0 - 180.0


def scan_lines(params, t=T_MONITOR_US):
    """The two fitted lines in the X and Y plane at wait t, in the package's convention:
    P = c + A exp(-t/tau) cos(2 pi f t + phi0 + ph), ph = 0 for X and -pi/2 for Y; the line at
    Delta0 + delta has weight b and the line at Delta0 - delta has weight 1 - b."""
    c, A, tau, D0, p0, dl, b = (float(params[k]) for k in FIT_KEYS)
    env = A * math.exp(-t / tau)
    lines = []
    for name, f, w in (("Delta0 + delta", D0 + dl, b), ("Delta0 - delta", D0 - dl, 1 - b)):
        X = c + env * math.cos(2 * math.pi * f * t + p0)
        Y = c + env * math.cos(2 * math.pi * f * t + p0 - math.pi / 2)
        lines.append(dict(line=name, f_MHz=f, weight=w, X=X, Y=Y, angle=angle_deg(X, Y, c), length=math.hypot(X - c, Y - c)))
    return dict(c=c, lines=lines, y_apart=abs(lines[0]["Y"] - lines[1]["Y"]))


def separated(y_high, y_low):
    return q(y_high - y_low) >= SEPARATION_MIN


def direction_bet(diffs):
    """diffs: the signed differences, in degrees, that were read."""
    n = len(diffs)
    misses = sum(1 for d in diffs if q(abs(d)) > TOL_DEG)
    cutoff = -(-n // 4) if n else None            # one quarter, rounded up: 3 of 12
    return dict(comparisons=n, misses=misses, cutoff=cutoff, counts_against=bool(n and misses >= cutoff),
                largest_abs=max((abs(d) for d in diffs), default=None),
                mean_signed=(sum(diffs) / n if n else None))


def duty_bet(duties):
    n = len(duties)
    out = sum(1 for b in duties if not (SPAN_DUTY[0] <= q(b) <= SPAN_DUTY[1]))
    mean = sum(duties) / n
    cutoff = max(2, -(-n // 3))                   # one third, rounded up, never fewer than two: 2 of 6
    mean_out = not (MEAN_DUTY[0] <= q(mean) <= MEAN_DUTY[1])
    return dict(spans=n, spans_outside=out, cutoff=cutoff, mean=mean, mean_outside=mean_out,
                counts_against=bool(mean_out or out >= cutoff))


def gap_bet(w, d):
    g = w - d
    return dict(w=w, d=d, gap=g, counts_against=bool(q(g) < GAP_FLOOR))


def m0_reading(Z, d, w):
    """Section 4: where M0's mean duty sits. One margin, four words, every case exactly one."""
    near_d = q(abs(Z - d)) <= M0_NEAR
    near_w = q(abs(Z - w)) <= M0_NEAR
    if near_d and near_w:
        return "NEAR BOTH"
    if near_d:
        return "NEAR THE MONITORS"
    if near_w:
        return "NEAR THE SCAN"
    return "NEAR NEITHER"


# ---------------------------------------------------------------- reading the files
def T(s, what="a time"):
    """A time as UTC, to the microsecond. A time with no zone is read as UTC."""
    try:
        t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return t.replace(tzinfo=dt.timezone.utc) if t.tzinfo is None else t.astimezone(dt.timezone.utc)
    except (ValueError, OverflowError, TypeError):
        raise InputRefused(f"{what} cannot be read as a time")


def seconds(a, b):
    return (a - b).total_seconds()


def load_json(path, what):
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        raise InputRefused(f"{what} cannot be read as JSON")


def identity(obj, what):
    if not isinstance(obj, dict):
        raise InputRefused(f"{what} is not a JSON object")
    if obj.get("backend") != BACKEND or obj.get("qubit") != QUBIT:
        raise InputRefused(f"{what} does not name {BACKEND} and qubit {QUBIT}")
    if not isinstance(obj.get("job_id"), str) or not obj["job_id"]:
        raise InputRefused(f"{what} carries no job id")
    return obj["job_id"]


def load_spans(counts, what):
    try:
        spans = counts["execution_metadata"]["execution_spans"]
    except (KeyError, TypeError):
        spans = None
    if not isinstance(spans, list) or not spans or not all(isinstance(s, dict) for s in spans):
        raise InputRefused(f"{what} lists no execution spans")
    out = []
    for s in spans:
        if "span" not in s or "start_utc" not in s or "stop_utc" not in s:
            raise InputRefused(f"{what}: a span lacks its number, its start or its stop")
        a, b = T(s["start_utc"], f"{what}: a span's start"), T(s["stop_utc"], f"{what}: a span's stop")
        if b < a:
            raise InputRefused(f"{what}: a span stops before it starts")
        out.append(dict(s, _start=a, _stop=b))
    if len({str(s["span"]) for s in out}) != len(out):
        raise InputRefused(f"{what}: two spans carry one number")
    return sorted(out, key=lambda s: s["_start"])


def read_monitor(name, counts_path, npz_path, W, np):
    """One monitor job. Checks that it is the designed job and that its files agree, then reads each
    execution span: whole repeats, each sweep high or low on its Y total, every sweep counted."""
    c = load_json(counts_path, f"{name}'s counts file")
    job_id = identity(c, f"{name}'s counts file")
    labels, counts = c.get("labels"), c.get("counts")
    if not isinstance(labels, list) or not isinstance(counts, list) or len(labels) != N_CIRCUITS or len(counts) != N_CIRCUITS:
        raise InputRefused(f"{name}: not {N_CIRCUITS} labels and {N_CIRCUITS} counts")
    for i, lab in enumerate(labels):                 # the layout: labels in order of position
        if not isinstance(lab, dict) or lab.get("position") != i:
            raise InputRefused(f"{name}: the labels are not in order of position, 0 to {N_CIRCUITS - 1}")
        if "qubit" in lab and lab["qubit"] != QUBIT:
            raise InputRefused(f"{name}: a label names another qubit")
        inside = 2 <= i < 2 + 2 * N_REPEATS
        if inside:
            want = ("monitor", "X" if i % 2 == 0 else "Y", (i - 2) // 2 + 1)
            got = (lab.get("block"), lab.get("quadrature"), lab.get("repeat"))
            wait = lab.get("scheduled_wait_us")
            if got != want or not number(wait) or abs(wait - T_MONITOR_US) > WAIT_TOLERANCE_US:
                raise InputRefused(f"{name}: circuit {i} is not repeat {want[2]}'s {want[1]} at 5.6 us")
        elif lab.get("block") == "monitor":
            raise InputRefused(f"{name}: circuit {i} should be a readout circuit")
        k = counts[i]
        if (not isinstance(k, dict) or set(k) - {"0", "1"} or not all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in k.values())
                or sum(k.values()) != N_SHOTS):
            raise InputRefused(f"{name}: circuit {i}'s counts are not {N_SHOTS} shots of 0 and 1")
    try:
        z = np.load(npz_path)
        files = set(z.files)
    except Exception:
        raise InputRefused(f"{name}'s arrays cannot be read")
    if files != {f"p{i:03d}" for i in range(N_CIRCUITS)}:
        raise InputRefused(f"{name}: the arrays are not exactly p000 to p{N_CIRCUITS - 1:03d}")
    bits = {}
    for i in range(N_CIRCUITS):
        a = np.asarray(z[f"p{i:03d}"])
        if a.ndim != 1 or a.shape[0] != N_SHOTS or not np.isin(a, (0, 1)).all():
            raise InputRefused(f"{name}: the array p{i:03d} is not {N_SHOTS} bits")
        if int(a.sum()) != counts[i].get("1", 0):
            raise InputRefused(f"{name}: the array p{i:03d} does not sum to its count")
        bits[i] = a.astype(np.int64)
    spans = load_spans(c, name)
    shots_in, home = {i: 0 for i in range(N_CIRCUITS)}, {}
    for s in spans:
        pos, spp = s.get("positions"), s.get("shots_per_position")
        if not isinstance(pos, list) or not isinstance(spp, dict) or not number(s.get("duration_s")) or s["duration_s"] <= 0:
            raise InputRefused(f"{name}: a span lacks its positions, its shots or its duration")
        if len(set(map(str, pos))) != len(pos) or set(map(str, pos)) != set(spp):
            raise InputRefused(f"{name}: a span's positions and its shots do not match")
        for p in pos:
            n = spp[str(p)]
            if not isinstance(p, int) or isinstance(p, bool) or p not in shots_in or not isinstance(n, int) or isinstance(n, bool) or n <= 0:
                raise InputRefused(f"{name}: a span names a position or a number of shots that cannot be")
            shots_in[p] += n
            home.setdefault(p, []).append(s["span"])
    if any(v != N_SHOTS for v in shots_in.values()):
        raise InputRefused(f"{name}: a circuit's shots across the spans are not {N_SHOTS}")
    out = []
    for s in spans:
        # a whole repeat: both of its circuits ran all their shots in this span and no other
        whole = [r for r in range(N_REPEATS) if home[2 + 2 * r] == [s["span"]] and home[3 + 2 * r] == [s["span"]]]
        rec = dict(job=name, span=s["span"], rows=len(whole), start_utc=s["_start"].isoformat(), stop_utc=s["_stop"].isoformat(),
                   _start=s["_start"], _stop=s["_stop"], read=False, duty=None, why_not_read=None)
        if len(whole) >= 2:
            MX = np.stack([bits[2 + 2 * r] for r in whole])
            MY = np.stack([bits[3 + 2 * r] for r in whole])
            rows = len(whole)
            tx, ty = [int(v) for v in MX.sum(0)], [int(v) for v in MY.sum(0)]
            high, th = split_sweeps(ty)
            n_hi = sum(high); n_lo = N_SHOTS - n_hi
            duty = n_hi / N_SHOTS
            duration = float(s["duration_s"]); sweep_s = duration / N_SHOTS
            share = W.sharing_ratio(MY.astype(float))
            pk = W.two_state_reading(MY.astype(float).mean(0), sweep_s, v_ind=share["v_ind"])   # for the lag only
            ratio = share["ratio"]
            rec.update(duty=duty, n_high=n_hi, n_low=n_lo, threshold=float(th) / rows, sweeps_on_the_threshold=sum(1 for v in ty if v == th),
                       package_duty_beside=float(pk["duty"]), sharing_ratio=float(ratio) if math.isfinite(ratio) else None,
                       lag=int(pk["lag"]), lag_found=bool(pk["lag_found"]))
            if n_hi and n_lo:
                rec.update(XH=sum(v for v, h in zip(tx, high) if h) / (rows * n_hi), YH=sum(v for v, h in zip(ty, high) if h) / (rows * n_hi),
                           XL=sum(v for v, h in zip(tx, high) if not h) / (rows * n_lo), YL=sum(v for v, h in zip(ty, high) if not h) / (rows * n_lo))
                rec["separation"] = rec["YH"] - rec["YL"]
                sd = W.time_average_sd(duty, rec["lag"], sweep_s, duration)
                rec.update(duty_sd=float(sd["sd"]), lag_measured=bool(rec["lag_found"] and not sd["at_ceiling"]))
        if len(whole) < MIN_REPEATS:
            rec["why_not_read"] = f"{len(whole)} whole repeats; ten are needed"
        elif not (rec["n_high"] and rec["n_low"]):
            rec["why_not_read"] = "a state has no sweeps"
        elif not separated(rec["YH"], rec["YL"]):
            rec["why_not_read"] = "its two states are less than 0.55 apart in Y"
        else:
            rec["read"] = True
        out.append(rec)
    return job_id, out


def place(span, lines):
    """A read span's two states against the scan's lines."""
    c = lines["c"]
    out = {}
    for st, line in (("H", lines["high"]), ("L", lines["low"])):
        x, y = span["X" + st], span["Y" + st]
        length = math.hypot(x - c, y - c)
        ok = q(length) >= LENGTH_MIN
        out[st] = dict(length=length, length_share=length / line["length"], direction_read=ok,
                       diff_deg=arc_deg(angle_deg(x, y, c), line["angle"]) if ok else None)
    return out


def read_scan(scan_counts, scan_fits, scan_job, W):
    """The scan's times from its counts file, and its lines from its fits file. A fits file that
    cannot be used leaves the scan not usable; it does not stop the duty bet."""
    sc = load_json(scan_counts, "the scan's counts file")
    job_id = identity(sc, "the scan's counts file")
    spans = load_spans(sc, "the scan")
    info = dict(job_id=job_id, _start=min(s["_start"] for s in spans), _stop=max(s["_stop"] for s in spans), usable=False, lines=None,
                package_word=None, high_line=None, w=None)
    info.update(start_utc=info["_start"].isoformat(), stop_utc=info["_stop"].isoformat())
    try:
        with open(scan_fits) as fh:
            fits = json.load(fh)
        job = fits["jobs"][str(scan_job)]
        if not isinstance(job, dict):
            raise TypeError
        fit_id, word = job.get("job_id"), job.get("package_verdict")
        P = job["analysis"]["fits"]["P"]
        params = {k: P["params"][k] for k in FIT_KEYS}
        deciding = job["analysis"].get("deciding") if isinstance(job["analysis"].get("deciding"), dict) else {}
        chi, b_ci = P.get("chi2_per_dof"), deciding.get("b_ci90")
    except Exception:
        info["why_not_usable"] = f"the fits file has no usable two-line fit under job {scan_job}"
        return info
    if fit_id != job_id:
        raise InputRefused("the scan's fit carries no job id" if fit_id is None else "the scan's fits file and counts file do not name one job")
    info["package_word"] = word if isinstance(word, str) else None
    try:
        lo, hi = W.RAMSEY_XY_S_BOUNDS            # the bounds the package's own fit keeps to: c, A, tau', Delta, phi0
        ok = (all(number(v) for v in params.values()) and lo[0] <= params["c"] <= hi[0] and 0 < params["A"] <= hi[1]
              and lo[2] <= params["tau_prime_us"] <= hi[2] and lo[3] <= params["Delta0_MHz"] <= hi[3] and lo[4] <= params["phi0_rad"] <= hi[4]
              and 0 <= params["delta_MHz"] <= hi[3] and 0 <= params["b"] <= 1)
        L = scan_lines(params) if ok else None
        ok = ok and all(number(v) for ln in L["lines"] for v in (ln["X"], ln["Y"], ln["angle"], ln["length"])) and L["lines"][0]["length"] > 0
    except Exception:
        ok = False
    if not ok:
        info["why_not_usable"] = "the two-line fit's values are not numbers inside the bounds the package's fit keeps to"
        return info
    info.update(y_apart=L["y_apart"], chi2_per_dof=float(chi) if number(chi) else None,
                lines_at_5p6_us=[dict(line=ln["line"], weight=ln["weight"], X=ln["X"], Y=ln["Y"], angle=ln["angle"]) for ln in L["lines"]])
    if info["package_word"] != SCAN_WORD:
        info["why_not_usable"] = "the package's word for the scan is not " + SCAN_WORD
        return info
    if q(L["y_apart"]) < SEPARATION_MIN:
        info["why_not_usable"] = "the scan's two lines are less than 0.55 apart in Y at 5.6 us; no high line is named"
        return info
    a, b = L["lines"]
    hi, lo = (a, b) if a["Y"] > b["Y"] else (b, a)
    w_ci = None
    if isinstance(b_ci, list) and len(b_ci) == 2 and all(number(v) and 0 <= v <= 1 for v in b_ci):
        w_ci = sorted([1 - b_ci[0], 1 - b_ci[1]]) if hi["line"] == "Delta0 - delta" else sorted(b_ci)
    info.update(usable=True, why_not_usable=None, lines=dict(c=L["c"], high=hi, low=lo), high_line=hi["line"], w=hi["weight"],
                w_ci90_given_the_point_fits_high_line=w_ci, high_angle=hi["angle"], low_angle=lo["angle"],
                high_less_17_nov=arc_deg(hi["angle"], REF_17_NOV["high"]), low_less_17_nov=arc_deg(lo["angle"], REF_17_NOV["low"]))
    return info


def read_stamps(path):
    """The stamps file, or a reason it cannot be used. An unusable stamps file leaves the scan-side
    readings not read; it does not stop the duty bet."""
    try:
        with open(path) as fh:
            s = json.load(fh)
        src, ch = s["source"], s["changes_utc"]
        if not isinstance(src, str) or not src.strip() or not isinstance(ch, list) or not all(isinstance(t, str) and t for t in ch):
            raise ValueError
        out = dict(usable=True, source=src, start=T(s["window_start_utc"]), end=T(s["window_end_utc"]), changes=sorted(T(t) for t in ch))
        if out["end"] < out["start"]:
            raise ValueError
        return out
    except Exception:
        return dict(usable=False, source=None, changes=[])


def score(scan_counts, scan_fits, scan_job, m1, m2, m0, stamps_path, W, np):
    card = dict(status=VERSION, rules=dict(
        TOL_DEG=str(TOL_DEG), SPAN_DUTY=[str(v) for v in SPAN_DUTY], MEAN_DUTY=[str(v) for v in MEAN_DUTY], GAP_FLOOR=str(GAP_FLOOR),
        M0_NEAR=str(M0_NEAR), SEPARATION_MIN=str(SEPARATION_MIN), LENGTH_MIN=str(LENGTH_MIN), MAX_GAP_S=str(MAX_GAP_S),
        MIN_SPANS=MIN_SPANS, MIN_M0_SPANS=MIN_M0_SPANS, MIN_REPEATS=MIN_REPEATS, compared_after_rounding_to="1e-10",
        high_or_low="exact, on whole counts; a sweep on the threshold is low"))
    stamps = read_stamps(stamps_path)
    scan = read_scan(scan_counts, scan_fits, scan_job, W)
    id1, s1 = read_monitor("M1", *m1, W, np)
    id2, s2 = read_monitor("M2", *m2, W, np)
    id0, m0s = read_monitor("M0", *m0, W, np) if m0 else (None, [])
    ids = [i for i in (scan["job_id"], id1, id2, id0) if i is not None]
    if len(set(ids)) != len(ids):
        raise InputRefused("two of the jobs carry one job id")
    spans = s1 + s2
    first = min([scan["_start"]] + [s["_start"] for s in spans + m0s])
    last = max([scan["_stop"]] + [s["_stop"] for s in spans + m0s])
    if not scan["usable"]:
        scan_why = scan["why_not_usable"]
    elif not stamps["usable"]:
        scan_why = "the stamps file cannot be used"
    elif not (stamps["start"] <= first and stamps["end"] >= last):
        scan_why = "the stamps file does not cover the run"
    elif any(scan["_start"] <= t <= scan["_stop"] for t in stamps["changes"]):
        scan_why = "the calibration stamp changed during the scan"
    else:
        scan_why = None
    scan_side = scan_why is None
    card["stamps"] = dict(usable=stamps["usable"], source=stamps["source"], changes_utc=[t.isoformat() for t in stamps["changes"]],
                          window_start_utc=stamps["start"].isoformat() if stamps["usable"] else None,
                          window_end_utc=stamps["end"].isoformat() if stamps["usable"] else None)
    lines = scan["lines"]
    after = [t for t in stamps["changes"] if t > scan["_stop"]]
    for s in spans:
        gap = seconds(s["_start"], scan["_stop"])
        s["after_the_scan_s"] = gap
        why = s["why_not_read"]
        if why is None and q(gap) < 0:
            why = "it began before the scan ended"
        if why is None and q(gap) > MAX_GAP_S:
            why = "it began more than 600 s after the scan ended"
        if why is None and after and s["_stop"] >= after[0]:
            why = "the calibration stamp changed before this span ended"
        s["time_and_stamp_allow_it"] = bool(s["read"] and why is None)
        s["set_against_the_scan"] = bool(scan_side and s["time_and_stamp_allow_it"])
        s["why_not_set_against_the_scan"] = why if why else (None if scan_side else scan_why)
    for s in spans + m0s:
        if s["read"] and scan_side:
            s["placed"] = place(s, lines)
    with_scan = [s for s in spans if s["set_against_the_scan"]]
    read = [s for s in spans if s["read"]]

    def mean_and_error(ss):
        n = len(ss)
        return (sum(s["duty"] for s in ss) / n, math.sqrt(sum(s["duty_sd"] ** 2 for s in ss)) / n, all(s["lag_measured"] for s in ss))

    def not_read(why):
        return dict(word="NOT READ", why=why)

    few = f"{len(with_scan)} spans can be set against the scan; four are needed"
    # 3.1
    if not scan_side:
        card["bet_3_1_direction"] = not_read(scan_why)
    elif len(with_scan) < MIN_SPANS:
        card["bet_3_1_direction"] = not_read(few)
    else:
        diffs = [s["placed"][st]["diff_deg"] for s in with_scan for st in ("H", "L") if s["placed"][st]["direction_read"]]
        r = direction_bet(diffs)
        card["bet_3_1_direction"] = dict(r, word="COUNTS AGAINST" if r["counts_against"] else "HOLDS") if diffs else not_read("no direction could be read")
    # 3.2
    if len(read) < MIN_SPANS:
        card["bet_3_2_duty"] = not_read(f"{len(read)} spans were read; four are needed")
    else:
        r = duty_bet([s["duty"] for s in read])
        _, sd, measured = mean_and_error(read)
        card["bet_3_2_duty"] = dict(r, mean_sd_assuming_independent_spans=sd, every_lag_was_measured=measured,
                                    word="COUNTS AGAINST" if r["counts_against"] else "HOLDS")
    # 3.3
    d = None
    if not scan_side:
        card["bet_3_3_gap"] = not_read(scan_why)
    elif len(with_scan) < MIN_SPANS:
        card["bet_3_3_gap"] = not_read(few)
    else:
        d, d_sd, measured = mean_and_error(with_scan)
        r = gap_bet(scan["w"], d)
        card["bet_3_3_gap"] = dict(r, d_sd_assuming_independent_spans=d_sd, every_lag_was_measured=measured,
                                   w_ci90_given_the_point_fits_high_line=scan["w_ci90_given_the_point_fits_high_line"],
                                   word="COUNTS AGAINST" if r["counts_against"] else "HOLDS")
    # section 4
    if not m0:
        card["section_4_M0"] = dict(word="NO M0 IN THIS RUN")
    else:
        m0_read = [s for s in m0s if s["read"]]
        m0_start, m0_stop = min(s["_start"] for s in m0s), max(s["_stop"] for s in m0s)
        before = seconds(scan["_start"], m0_stop)
        beside = {}
        if m0_read:
            Z, Z_sd, measured = mean_and_error(m0_read)
            beside = dict(Z=Z, Z_sd_assuming_independent_spans=Z_sd, every_lag_was_measured=measured, m0_spans_read=len(m0_read))
        why = None
        if card["bet_3_3_gap"]["word"] == "NOT READ":
            why = "bet 3.3 was not read: " + card["bet_3_3_gap"]["why"]
        elif len(m0_read) < MIN_M0_SPANS:
            why = f"{len(m0_read)} of M0's spans were read; two are needed"
        elif q(before) <= 0:
            why = "M0 did not end before the scan began"
        elif q(before) > MAX_GAP_S:
            why = "M0 ended more than 600 s before the scan began"
        elif any(m0_start <= t < scan["_start"] for t in stamps["changes"]):
            why = "the calibration stamp changed between M0's start and the scan's start"
        if why:
            card["section_4_M0"] = dict(not_read(why), **beside)
        else:
            w = scan["w"]
            card["section_4_M0"] = dict(word=m0_reading(Z, d, w), d=d, w=w, Z_less_d=Z - d, w_less_Z=w - Z, **beside)
    for s in spans + m0s:
        s.pop("_start"); s.pop("_stop")
    for k in ("_start", "_stop"):
        scan.pop(k)
    scan["used_for_scan_side_readings"] = scan_side
    scan["why_not_used"] = scan_why
    card["scan"] = scan
    card["monitor_spans"] = spans
    card["m0_spans"] = m0s
    return card


# ---------------------------------------------------------------- the rules against exact arithmetic
def grid():
    F = Fraction
    bad = n = 0
    H = [F(i, 100) for i in range(101)]
    fl = [i / 100 for i in range(101)]
    for i, Z in enumerate(H):                       # section 4, every triple of hundredths
        for j, d in enumerate(H):
            near_d = abs(Z - d) <= F(6, 100)
            for k, w in enumerate(H):
                near_w = abs(Z - w) <= F(6, 100)
                want = "NEAR BOTH" if near_d and near_w else "NEAR THE MONITORS" if near_d else "NEAR THE SCAN" if near_w else "NEAR NEITHER"
                n += 1
                bad += m0_reading(fl[i], fl[j], fl[k]) != want
    m0 = (n, bad)
    bad = n = 0
    T_ = [F(i, 1000) for i in range(1001)]
    ft = [i / 1000 for i in range(1001)]
    for i in range(0, 1001, 5):                     # the gap, the gate and the duty bounds
        for j in range(0, 1001, 5):
            n += 3
            bad += gap_bet(ft[i], ft[j])["counts_against"] != (T_[i] - T_[j] < F(5, 100))
            bad += gap_bet(1 - ft[i], ft[j])["counts_against"] != (1 - T_[i] - T_[j] < F(5, 100))
            bad += separated(ft[i], ft[j]) != (T_[i] - T_[j] >= F(55, 100))
    for i in range(1001):
        n += 2
        bad += (duty_bet([ft[i]] * 6)["spans_outside"] == 0) != (F(18, 100) <= T_[i] <= F(52, 100))
        bad += duty_bet([ft[i]] * 6)["mean_outside"] != (not (F(25, 100) <= T_[i] <= F(46, 100)))
    for k in range(0, 1601):                        # the direction's bound, on hundredths of a degree
        n += 1
        bad += (direction_bet([k / 100])["misses"] == 1) != (F(k, 100) > 8)
    print(f"section 4 on every triple of hundredths: {m0[1]} disagreements in {m0[0]}")
    print(f"the gap, the gate, the duty bounds and the direction bound: {bad} disagreements in {n}")
    # high or low: the exact split against a slow, separate reckoning, on plateaus that put sweeps on the threshold
    bad2 = n2 = ties = 0
    for rows in (10, 24, 48, 49, 50, 99, 148):
        for lo in range(0, rows // 2, max(1, rows // 12)):
            for hi in range(rows // 2 + 1, rows + 1, max(1, rows // 12)):
                for n_mid, n_hi in ((1, 520), (3, 180), (0, 400), (7, 499)):
                    tot = [lo] * (1000 - n_hi - n_mid) + [(lo + hi) // 2] * n_mid + [hi] * n_hi
                    s = sorted(tot)
                    p10 = F(s[99]) + F(9, 10) * (s[100] - s[99]); p90 = F(s[899]) + F(1, 10) * (s[900] - s[899])
                    th = (p10 + p90) / 2
                    got, th2 = split_sweeps(tot)
                    n2 += 1
                    ties += sum(1 for v in tot if v == th)
                    bad2 += (th2 != th) or (got != [F(v) > th for v in tot])
    print(f"high or low on {n2} made-up spans with {ties} sweeps exactly on a threshold: {bad2} disagreements")
    return m0[1] == 0 and bad == 0 and bad2 == 0


# ---------------------------------------------------------------- worked cases
def worked_cases():
    ok = True

    def show(label, got, want):
        nonlocal ok
        good = got == want
        ok = ok and good
        print(f"  {'ok ' if good else 'BAD'} {label}: {got}" + ("" if good else f"   (expected {want})"))

    print("High or low (Y totals of the sweeps, 50 rows):")
    h, th = split_sweeps([3] * 479 + [23] + [43] * 520)
    show("479 sweeps at 3, one at 23, 520 at 43: the threshold", str(th), "23")
    show("  the sweep at 23 is low, and the duty is", sum(h) / 1000, 0.52)
    h, th = split_sweeps([3] * 820 + [23] + [43] * 179)
    show("820 at 3, one at 23, 179 at 43: the duty is", sum(h) / 1000, 0.179)
    h, th = split_sweeps([3] * 479 + [24] + [43] * 520)
    show("the same with the middle sweep at 24: the duty is", sum(h) / 1000, 0.521)
    print("Section 4, M0 (Z, d, w):")
    show("0.360, 0.350, 0.520", m0_reading(0.360, 0.350, 0.520), "NEAR THE MONITORS")
    show("0.500, 0.350, 0.520", m0_reading(0.500, 0.350, 0.520), "NEAR THE SCAN")
    show("0.430, 0.350, 0.520", m0_reading(0.430, 0.350, 0.520), "NEAR NEITHER")
    show("0.405, 0.350, 0.460  within 0.06 of each", m0_reading(0.405, 0.350, 0.460), "NEAR BOTH")
    show("0.410, 0.350, 0.520  exactly 0.06 from d", m0_reading(0.410, 0.350, 0.520), "NEAR THE MONITORS")
    show("0.460, 0.350, 0.520  exactly 0.06 from w", m0_reading(0.460, 0.350, 0.520), "NEAR THE SCAN")
    show("0.400, 0.400, 0.500", m0_reading(0.400, 0.400, 0.500), "NEAR THE MONITORS")
    show("0.350, 0.300, 0.410  exactly 0.06 from w", m0_reading(0.350, 0.300, 0.410), "NEAR BOTH")
    show("0.360, 0.300, 0.410  exactly 0.06 from d", m0_reading(0.360, 0.300, 0.410), "NEAR BOTH")
    show("0.300, 0.350, 0.240  the scan below the monitors", m0_reading(0.300, 0.350, 0.240), "NEAR BOTH")
    show("0.900, 0.350, 0.520", m0_reading(0.900, 0.350, 0.520), "NEAR NEITHER")
    print("The gate (Y of the high sweeps, Y of the low sweeps):")
    show("21000/30000 and 3000/20000  exactly 0.55 apart", separated(21000 / 30000, 3000 / 20000), True)
    show("0.70 and 0.151", separated(0.70, 0.151), False)
    print("Bet 3.1, direction (signed differences in degrees):")
    show("12 comparisons, 2 beyond 8", direction_bet([1] * 10 + [9, -9])["counts_against"], False)
    show("12 comparisons, 3 beyond 8", direction_bet([1] * 9 + [9, -9, 10])["counts_against"], True)
    show("12 comparisons, one at exactly 8", direction_bet([1] * 11 + [8.0])["misses"], 0)
    show("8 comparisons (four spans), 2 beyond 8", direction_bet([1] * 6 + [9, 9])["counts_against"], True)
    show("11 comparisons (one direction not read), 2 beyond 8", direction_bet([1] * 9 + [9, 9])["counts_against"], False)
    show("a difference of 359 less 1 degrees reads as -2", round(arc_deg(359.0, 1.0), 9), -2.0)
    print("Bet 3.2, duty:")
    show("six spans, one outside, mean inside", duty_bet([0.30, 0.31, 0.32, 0.33, 0.34, 0.55])["counts_against"], False)
    show("six spans, two outside", duty_bet([0.17, 0.31, 0.32, 0.33, 0.34, 0.53])["counts_against"], True)
    show("four at 0.35 and two at 0.60", duty_bet([0.35] * 4 + [0.60] * 2)["counts_against"], True)
    show("two at 0.520 with four inside", duty_bet([0.341, 0.520, 0.305, 0.376, 0.520, 0.384])["counts_against"], False)
    show("two at 0.521 with the same four", duty_bet([0.341, 0.521, 0.305, 0.376, 0.521, 0.384])["counts_against"], True)
    show("six spans inside, mean 0.47", duty_bet([0.47] * 6)["counts_against"], True)
    show("a span at exactly 0.52 is inside", duty_bet([0.52, 0.3, 0.3, 0.3, 0.3, 0.3])["spans_outside"], 0)
    show("a mean at exactly 0.46 is inside", duty_bet([0.46] * 6)["mean_outside"], False)
    show("seven spans, two outside (cutoff three)", duty_bet([0.17, 0.53, 0.3, 0.3, 0.3, 0.3, 0.3])["counts_against"], False)
    print("Bet 3.3, the gap:")
    show("w 0.515, d 0.392", gap_bet(0.515, 0.392)["counts_against"], False)
    show("w 1 - 0.55, d 0.40  exactly 0.05", gap_bet(1 - 0.55, 0.40)["counts_against"], False)
    show("w 0.440, d 0.392  (0.048)", gap_bet(0.440, 0.392)["counts_against"], True)
    show("w 0.350, d 0.392  (a reversal)", gap_bet(0.350, 0.392)["counts_against"], True)
    print("all worked cases agree" if ok else "A WORKED CASE DISAGREES")
    return ok


# ---------------------------------------------------------------- the printed summary
def f(x, spec=".3f"):
    return "none" if x is None else format(x, spec)


def summary(card):
    s = card["scan"]
    print(f"scan: the package's word is {s.get('package_word')}; " + ("used for the scan-side readings" if s["used_for_scan_side_readings"] else f"NOT used for the scan-side readings ({s['why_not_used']})"))
    if s.get("lines_at_5p6_us"):
        a, b = s["lines_at_5p6_us"]
        print(f"  lines at 5.6 us: {a['line']} at {f(a['angle'], '+.1f')} deg, weight {f(a['weight'], '.4f')}; {b['line']} at {f(b['angle'], '+.1f')} deg, weight {f(b['weight'], '.4f')}; "
              f"{f(s['y_apart'])} apart in Y; chi2 per dof {f(s.get('chi2_per_dof'), '.2f')}")
    if s["usable"]:
        ci = s["w_ci90_given_the_point_fits_high_line"]
        print(f"  high line {s['high_line']}, w {f(s['w'], '.4f')}" + (f" (90% {f(ci[0])} to {f(ci[1])}, given that line)" if ci else " (no usable interval in the fits file)")
              + f"; directions less 17 November's: {f(s['high_less_17_nov'], '+.1f')} and {f(s['low_less_17_nov'], '+.1f')} deg")
    for sp in card["monitor_spans"] + card["m0_spans"]:
        head = f"  {sp['job']} span {sp['span']} ({sp['rows']} repeats)"
        beside = f"duty {f(sp.get('duty'))}"
        if sp.get("duty_sd") is not None:
            beside += f" +- {f(sp['duty_sd'])}" + ("" if sp.get("lag_measured") else " [lag not measured: this error is a placeholder]")
        if sp.get("sweeps_on_the_threshold"):
            beside += f"; {sp['sweeps_on_the_threshold']} sweeps on the threshold, read low (the package's duty: {f(sp.get('package_duty_beside'))})"
        beside += f"; sharing ratio {f(sp.get('sharing_ratio'), '.1f')}"
        if not sp["read"]:
            print(f"{head}: NOT READ ({sp['why_not_read']}); beside: {beside}")
            continue
        line = f"{head}: {beside}"
        p = sp.get("placed")
        if p:
            line += (f"; direction H {f(p['H']['diff_deg'], '+.2f')} L {f(p['L']['diff_deg'], '+.2f')} deg"
                     f"; length H {f(p['H']['length_share'], '.2f')} L {f(p['L']['length_share'], '.2f')}")
        if "after_the_scan_s" in sp:
            line += f"; {f(sp['after_the_scan_s'], '.0f')} s after the scan"
            if not sp["set_against_the_scan"]:
                line += f"; NOT SET AGAINST THE SCAN ({sp['why_not_set_against_the_scan']})"
        print(line)
    for k in ("bet_3_1_direction", "bet_3_2_duty", "bet_3_3_gap", "section_4_M0"):
        v = {a: (float(f"{b:.6g}") if isinstance(b, float) else b) for a, b in card[k].items()}
        print(f"{k}: {v.pop('word')}  {v}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--worked-cases", action="store_true"); ap.add_argument("--grid", action="store_true")
    ap.add_argument("--src"); ap.add_argument("--stamps"); ap.add_argument("--out")
    ap.add_argument("--scan", nargs=2); ap.add_argument("--scan-job")
    ap.add_argument("--m0", nargs=2); ap.add_argument("--m1", nargs=2); ap.add_argument("--m2", nargs=2)
    a = ap.parse_args(argv)
    if a.worked_cases or a.grid:
        return 0 if (worked_cases() if a.worked_cases else True) and (grid() if a.grid else True) else 1
    if not (a.src and a.stamps and a.out and a.scan and a.scan_job and a.m1 and a.m2):
        ap.error("a run needs --src, --stamps, --out, --scan, --scan-job, --m1 and --m2")
    code, versions = 0, dict(python=sys.version.split()[0])
    try:
        import numpy
        sys.path.insert(0, a.src)
        from manacitra import wait as Wmod
        versions["numpy"] = numpy.__version__
        card = score(a.scan[0], a.scan[1], a.scan_job, a.m1, a.m2, a.m0, a.stamps, Wmod, numpy)
        json.dumps(card, allow_nan=False)
    except InputRefused as e:
        card, code = dict(status=VERSION, word="INPUT REFUSED", why=str(e)), 2
    except Exception as e:                     # a fault of the scorer, never a reading of the run
        card, code = dict(status=VERSION, word="SCORER ERROR", why=f"{type(e).__name__}: {e}"), 3
    card["versions"] = versions
    with open(a.out, "w") as fh:
        json.dump(card, fh, indent=1, allow_nan=False)
    if code:
        print(f"{card['word']}: {card['why']}. Nothing is scored.")
    else:
        try:
            summary(card)
        except Exception as e:
            print(f"The summary could not be printed ({type(e).__name__}). The card is written and holds every word.")
    return code


if __name__ == "__main__":
    sys.exit(main())
