# Test 22: the runner's report before the go

17 December 2026 (UTC). Nothing has been submitted. No file with SEALED in its name was read. Every time is UTC.

## 1. The hash checks (`hash-check-t22.md`)

- `t22-rule.md`: the runner's SHA-256, the digest in public issue 85 (posted by the author at 20:04:29Z) and `t22-rule.sha256` agree: `9613dab6…4d49`. Checked at 20:06:58Z.
- Section 2's six files all match the rule's table. The four version 5 files also match issue 84 and `sandhi-v5-SHA256SUMS`. Version 4.1's `FORECAST-SHA256SUMS` and `wait.py` at v0.11.0 are fixed by the release, not by issue 84, and match the rule. Tag v0.11.0 resolves to `938cb4a5…`, as the rule names.
- Version 4.1's scorer and predictions, copied from test 20's copy into `tests/t22-fez-143-d5/sandhi-v41-scorer/`: 11 of 11 files match `FORECAST-SHA256SUMS`, and both predictions files match their posted digests.

## 2. The rehearsal of section 12 (`rehearsal/`)

| item | what | result |
|---|---|---|
| 1 | `score_sandhi_v5.py --worked-cases --grid` | **met**: exit code 0; all worked cases agree; 0 disagreements in 1,030,301, in 124,806 and in 1,144 spans |
| 2 | test 20's job 1 refitted with v0.11.0, seeds 7302, 7303, 7305, 7306, bootstrap 20304 | **met**: TWO FIXED FREQUENCIES; the largest relative difference of the seven P values from `fits-t20-job1.json` is 3.6e-9 (τ′), against 1e-5 |
| 3 | version 5's scorer on that fits file, test 20's jobs 2 and 3 as M1 and M2, no M0, the rule's stamps file | **met, with one reading to confirm** (question 2): the words HOLDS, HOLDS, HOLDS, NO M0 IN THIS RUN; 12 comparisons, none outside 8°, largest 5.883°; 6 spans, none outside; w 0.514759, G 0.122593; whole repeats 49, 49, 48, 49, 50, 49; duties 0.370, 0.397, 0.350, 0.451, 0.401, 0.384; sweeps on the threshold 3, 0, 2, 1, 1, 0. The mean duty and d are 0.3921666… in the card, which is 0.392167 at the six places the rule writes |
| 4 | the format checks of section 6 on those files | **not met as written** (question 1): checks 1 to 7 pass on every file; check 8 passes on the counts files and the fits file and fails on the two `shots-…-meta.json` files and the stamps file, which in test 20's form carry no backend or qubit field; the arrays files cannot name anything |
| 5 | the stamps writer on `stamps-t20.csv` | done: `stamps-t22-rehearsal-from-t20.json`, in the form of section 5, window 00:31:26Z to 00:40:52Z, no changes, longest gap between reads 123 s |
| 6 | version 4.1's scorer files against `FORECAST-SHA256SUMS` | **met**: 11 of 11 |

By section 12, an item not met means no go until the author rules.

## 3. The circuits as built, nothing submitted

Built against ibm_fez at 20:16:30Z (`check-t22-prego.json`, private record), and offline on FakeFez (`dryrun-t22.json`).

- **Jobs 1, 3 and 4 (M0, M1, M2):** 300 positions of 1,000 shots: P10, P01, 148 repeats of X then Y, P10, P01, not interleaved. The three jobs' circuits and positions are identical. On FakeFez their circuit digests equal test 20's job 2.
- **Job 2 (S):** 130 circuits as 260 positions of 1,500 shots in the order of seed 22301, each circuit twice, copies sharing one label but for the copy. On FakeFez its circuit digests equal test 20's job 1.
- **The structural checks** pass on all four jobs: every instruction on 143; X is H, the wait, H, measure; Y is X with one rz(−90°) before the last H; the delay and the scheduled wait equal the requested wait; noiseless P(1) is 0, 0.5, 0 and 1 for X, Y, P10 and P01; the positions in the rule's order; the backend's limits (300 experiments, 100,000 shots) are met; dynamical decoupling, gate twirling and measurement twirling off; the tag is `t22`.
- **The clock check** passes: every monitor circuit's scheduled wait is 1,400 steps of 4 ns, labelled 5.6000000000000005 µs, within one millionth of a microsecond of 5.6.
- **The instance** lists ibm_fez, and ibm_fez is operational. Test 20 fetched per shot results of these same sizes through the same saved instance; whether this run's results come back the same way is known only after each fetch.

## 4. The 48 hours of stamps, the window and the cycle (section 4)

The walk ran 20:16:29Z to 20:25:42Z over 2026-12-15T20:16:26Z to 2026-12-17T20:16:29Z: 549 calls, finished (`window-t22.json`, `history-t22/`).

- **66 distinct stamps**, 65 inside the 48 hours. The gaps between them run from 1.8 to 134.2 minutes, median 42.0. Since 11:27Z today there have been 15. 52 of the 65 change none of T1, T2, readout error, frequency, single qubit gate errors or CZ errors.
- **T1 stamps** (T1 changed on more than half the qubits): 2026-12-16T10:46:04Z and 2026-12-17T09:19:07Z, 22.55 hours apart.
- **CZ stamps** (CZ errors changed on more than half the edges): 2026-12-16T12:56:07Z and 2026-12-17T10:57:06Z, 22.02 hours apart.
- **The computed window applies** (both intervals inside 20 to 30 hours): 2026-12-18T07:22:10Z to 09:28:05Z. With section 4's 20 minutes before it, job 1 is held from 2026-12-18T07:02:10Z. Nothing holds today.
- **The day's cycle** is complete: its CZ stamp at 10:57:06Z, so submissions were free from 11:27:06Z.
- **The stamp in force** at the build was 2026-12-17T19:54:07Z.

## 5. The allowance (section 4)

The allowance read before the go covers all four estimates (the scan from test 20's job 1, each monitor from test 20's job 2, each with the half again margin, in seconds). The figures are in the private record only (`allowance-t22-prego.json`). The decision is read again before each job.

## 6. The queue

ibm_fez reported 19 pending jobs at 20:16:30Z.

## 7. Where the rule cannot be applied as written, and choices outside section 10

1. **Check 8 on the meta and stamps files** (rehearsal item 4 not met). See question 1.
2. **The mean duty and d at six places** (rehearsal item 3). See question 2.
3. **The code that builds the circuits.** Section 3 says the monitor is test 20's job 2 exactly and the scan test 7's as test 20's job 1. I build both with test 20's own install of v0.7.0, which gives the same circuits, and use v0.11.0 for the fit and as the scorer's `--src`. The rule names v0.11.0 for the fit and the scorer and says nothing of the build.
4. **The scan's analysis.** Section 2 takes test 20's analysis less its word for the date and its per span weights. I also leave out test 20's R0 and its note on the antiphase wait, which served only test 20's monitor words.
5. **When the 48 hours are walked.** Test 20 walked at the go. I would walk again at the go, which took about nine minutes today, and hold job 1 until it finishes.
6. **A later job when ibm_fez is not operational.** Test 20's code stops and submits nothing. I would record such a job as not submitted, and section 4's table then applies.
7. **The allowance unit.** The service reports seconds and resource units. I compare in seconds, as tests 20 and 21 did.
8. **PACKAGE.** I use a `git archive` of tag v0.11.0, not a working checkout. Its `wait.py` digest matches section 2.
9. **The pace of job 1.** The stamp changed about every 42 minutes today. The rule holds no later job for a stamp, and section 6 of the bets file says what is read if one changes inside the run. I would submit job 1 as soon as the go's checks pass and not time it against the stamps, unless the author rules otherwise.

The count of rulings this rule needs after its hash is given in the final report.
