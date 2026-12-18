"""Sandhi version 5, bet 3.1: the simulation behind the count that counts against.

Mantri, 17 December 2026. Written after the second reader's report, to replace a
simulation of November whose script was not kept. Second version: it also counts how
many failing draws have the date's offset inside the tolerance. To be hashed with the bets.

Usage:  python3 sandhi-v5-bets-direction-simulation.py path/to/check1.json [out.json]

What it does. From the desk check's output it takes, for each of the three dates,
the twelve signed differences (monitor's direction less the scan's, in degrees, two
states in each of six spans). It forms the three date means and the spread within a
date about its mean. It then draws a new date: one common offset for the date, plus
a residual for each comparison, and counts the comparisons beyond the tolerance.

What it does not do. Three dates fix the spread between dates poorly, and no one
definition of that spread is right. The script reports three, each as found and
each doubled. It reports the residuals as twelve independent draws and as six
(the two states of a span sharing one residual). None of these is a calibration.

What it assumes. A date's offset is one normal draw centred on zero, common to all twelve
comparisons. The residuals are normal and independent of it. All twelve comparisons are read.
Three dates do not establish any of this.
"""
import json, math, sys
import numpy as np

TOL = 8.0          # degrees
N = 1_000_000      # draws per case
SEED = 20261217

def pol(x, y, c):
    return math.degrees(math.atan2(y - c, x - c))

def dang(a, b):
    return (a - b + 180.0) % 360.0 - 180.0

def main(path, out=None):
    R = json.load(open(path))
    dates = ['17 Oct', '19 Oct', '17 Nov']
    res = {}
    for d in dates:
        p = R['scans'][d]['pos']; c = p['c']
        sH = pol(p['XH'], p['YH'], c); sL = pol(p['XL'], p['YL'], c)
        res[d] = np.array([(dang(pol(s['a']['XH'], s['a']['YH'], c), sH),
                            dang(pol(s['a']['XL'], s['a']['YL'], c), sL)) for s in R['monitors'][d]])
    means = np.array([res[d].mean() for d in dates])
    resid = np.concatenate([(res[d] - res[d].mean()).ravel() for d in dates])
    within = math.sqrt(float((resid ** 2).sum()) / (resid.size - len(dates)))
    pairs = np.concatenate([res[d] - res[d].mean() for d in dates])
    scales = {
        'sample standard deviation of the three date means': float(means.std(ddof=1)),
        'root mean square of the three date means about zero': float(math.sqrt((means ** 2).mean())),
        'standard deviation dividing by three': float(means.std(ddof=0)),
    }
    record = dict(
        date_means_deg=dict(zip(dates, map(float, means))),
        within_date_sd_deg=within,
        largest_abs_deg=float(max(np.abs(res[d]).max() for d in dates)),
        mean_abs_deg=float(np.mean([np.abs(res[d]).mean() for d in dates])),
        high_low_residual_correlation=float(np.corrcoef(pairs[:, 0], pairs[:, 1])[0, 1]),
    )
    rng = np.random.default_rng(SEED)
    cases = []
    for name, s in scales.items():
        for mult in (1, 2):
            for groups in (12, 6):
                off = rng.normal(0.0, s * mult, N)
                x = off[:, None] + rng.normal(0.0, within, (N, groups))
                misses = (np.abs(x) > TOL).sum(1) * (12 // groups)
                fail = misses >= 3
                cases.append(dict(between_date_spread=name, spread_deg=s * mult, doubled=(mult == 2),
                                  independent_residuals=groups,
                                  p_3_or_more=float(fail.mean()),
                                  share_of_failures_with_offset_inside_tolerance=(float((fail & (np.abs(off) <= TOL)).sum() / fail.sum()) if fail.sum() else None),
                                  p_4_or_more=float((misses >= 4).mean()),
                                  p_all_12=float((misses == 12).mean())))
    result = dict(tolerance_deg=TOL, draws=N, seed=SEED, numpy=np.__version__, record=record, cases=cases)
    if out:
        json.dump(result, open(out, 'w'), indent=1)
    print(json.dumps(record, indent=1))
    for c in cases:
        print(f"{c['between_date_spread']:55s} {c['spread_deg']:.3f} deg  residuals {c['independent_residuals']:2d}  "
              f"P(3 or more) {100*c['p_3_or_more']:.3f}%  P(4 or more) {100*c['p_4_or_more']:.3f}%  P(all 12) {100*c['p_all_12']:.3f}%  "
              f"failures with the offset inside 8 deg: {100*(c['share_of_failures_with_offset_inside_tolerance'] or 0):.0f}%")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
