# Test 24: the runner's report before the go

*Note added 1 January 2027, after the run: the two questions this report asks were ruled on at 03:15:05Z (`rulings-t24.md`). The text below is as it stood before the go.*

1 January 2027 (UTC). Nothing has been submitted. No file with SEALED in its name was read, nor the desk's and Mantri's reads, reviews and scorecard notes of tests 22 and 24. Every time is UTC unless marked Eastern.

## 1. The hash checks (`hash-check-t24.md`)

Every digest matches, checked at 02:56:48Z: `t24-rule.md` against issue 92 (`3f18888e...31a8`), the eleven files of section 2 against the rule's table, version 5's four files against issue 84, and version 4.1's scorer files and predictions.

## 2. The rehearsal of section 13 (`rehearsal/`, compared in `rehearsal/rehearsal-comparison.txt`)

| item | result |
|---|---|
| 1, the scorer's worked cases and grid | **met**: exit code 0, no disagreement in 1,030,301, in 124,806 and in 1,144 spans |
| 2, test 22's scan fitted again | **met**: TWO FIXED FREQUENCIES; each of the seven P values equal to test 22's, largest relative difference 0 |
| 3, version 5's scorer on test 22's files | **met**: HOLDS, HOLDS, HOLDS, NEAR THE MONITORS; no field differs at six places, `versions` left out |
| 4, the format checks on test 22's files | **met**: 38 rows pass, none fails |
| 5, the stamps writer on test 22's reads and its run's walk | **met**: the window times and `changes_utc` of `stamps-t22.json` |
| 6, the made-up turned run (SYNTHETIC) | **met**: exit code 0; all four NOT READ; lines 0.323 apart in Y; no span read |
| 7, version 4.1's scorer files | **met**: 11 of 11; not run |

## 3. The circuits as built, nothing submitted

Built against ibm_fez at 03:00:11Z.

- **Jobs 1, 3 and 4:** 300 positions of 1,000 shots, the same circuits in the same positions in all three, and the same as test 22's by digest.
- **Job 2:** 130 circuits in 260 positions of 1,500 shots, in the order of seed 24301. The circuits are test 22's by digest; the order is new, as the rule asks.
- **The structural checks** pass on all four jobs. Dynamical decoupling and both twirlings are off. The tag is `t24`.
- **The clock check** passes: all 296 monitor circuits of each monitor job are scheduled at 1,400 steps of 4 ns, labelled 5.6000000000000005 µs.

The scripts are test 22's with the changes listed in `changes-t24.md`.

## 4. The 48 hours of stamps, the window, the cycle, and the hours for job 1

The walk ran 02:57:09Z to 03:10:44Z and finished: 811 calls, 136 distinct stamps inside the 48 hours, a median of 15 minutes apart (test 22 had 65). 115 of them change none of T1, T2, readout error, frequency, one qubit gate errors or CZ errors.

| | 30 December | 31 December | apart |
|---|---|---|---|
| T1 changed on more than half the qubits | 07:35:14Z | 03:26:43Z | 19.86 h |
| CZ errors changed on more than half the edges | 08:28:49Z | 04:18:03Z | 19.82 h |

- **The computed window does not apply.** Both intervals lie outside 20 to 30 hours, and section 4 says it then does not. It is recorded.
- **The day's cycle** is complete since 31 December, 04:48:03Z. At 03:10:54Z the newest stamp, 02:54:06Z, had started no new one.
- **A new cycle can start at any time today.** It holds job 1 from its T1 stamp until 30 minutes after the CZ stamp that follows. The last two cycles would have held it for about 84 and 81 minutes, and the two before test 22 for about 160 and 128.
- **Job 1 may go in at any time from now until 23:59:59Z (6:59:59 pm Eastern) on 1 January, except during such a hold.**
- **The walk at the go** takes about 14 minutes at today's rate of stamps. A go by 23:15Z (6:15 pm Eastern) leaves room for it. A later one may lapse.

## 5. The allowance

Read at 03:00:21Z. It covers all four estimates with their margins. The figures are in the private record only. It is read again before each job.

## 6. ibm_fez

Operational, with 1 pending job, at 03:10:54Z.

## 7. Questions

1. **How long to try before a result "cannot be fetched" (section 4's table).** The rule gives no limit. Proposed: once a minute for 30 minutes, then the job is treated as failed.
2. **If the service refuses job 1 at submission.** The table's heading covers a refused job, and its first row says "job 1 (M0), once submitted". Proposed: a refused job 1 counts under that row. Jobs 2 to 4 go in, and version 5's scorer is run with no M0.
