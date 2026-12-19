# Test 23: the runner's report before the go

17 December 2026, written at 22:10Z. Every time is UTC. Nothing has been submitted.

## 1. The hash checks

All four match. The record is `hash-check-t23.md`.

- `t23-rule.md` against the digest posted in issue 86: match (21:57:54Z).
- `analyse_t23.py`, `t23-rehearsal-input.json`, `t23-rehearsal-expected.json` against section 2 of the rule: match (21:58:01Z). The script's digest is also posted in issue 86, and matches.

Read in full before the rehearsal: `t23-rule.md`; `analyse_t23.py`; test 19's rule, its survey script `hw_t19.py` and its counting in `analyse_t19.py`, and its five rulings; test 22's rule, section 4, and its eight rulings. No file with SEALED in its name was opened. Mantri's desk check was not used as a source.

## 2. The rehearsal of section 11

| item | met | what was done |
|---|---|---|
| 1. the script on the made-up job gives the expected card | yes | 1,306 words, whole numbers and other numbers compared; 0 differences beyond one part in a thousand million; versions aside (expected card: Python 3.13.18; this run: Python 3.14.8; numpy 2.5.3 both). Output: `rehearsal/OUT-rehearsal-t23.json`. |
| 2. the counts writer on a result of this design from a simulator or a fake backend, accepted by the analysis | yes, subject to question 11 | (a) FakeFez, all 156 qubits, the twelve positions at job A's shots: outcomes drawn from FakeFez's own readout table and the noiseless P(1), put into qiskit's own result classes, saved, reloaded and written. (b) qiskit's StatevectorSampler on the logical S0, S1 and SH over 12 qubits, the same positions. The analysis accepted both files, with no INPUT REFUSED. Files: `rehearsal/counts-*.json`, `rehearsal/card-*.json`. |
| 3. the circuits built against ibm_fez, the structural checks, nothing submitted | yes | see section 3 below. |
| 4. the walk, window, cycle, allowance decision and pending jobs | reported | see sections 4 to 6 below. |

## 3. The circuits as built, and the structural checks

Built at 22:01:23Z against ibm_fez, stamp in force 21:45:58Z. Built as test 19's survey was: Kickoff 62's `hw_62.made`, at optimization level 0, the qubits read as the initial layout, seed 47, then scheduled. The circuit for SH is one Hadamard on every qubit read, then the same measures.

- 156 qubits operational, all read. None listed as not operational.
- S0: 156 measures, no gate. S1: one X on each of 156 qubits, then the measures. SH: on each of 156 qubits, rz(π/2), sx, rz(π/2), which is exactly the backend's own translation of one Hadamard on that qubit, and nothing else.
- Every qubit read is measured once, circuit qubit i into clbit i, and the layout puts circuit qubit i on physical qubit i. No instruction touches a qubit that is not read, and none touches two qubits.
- The noiseless P(1) on every qubit: 0 in S0, 1 in S1, one half in SH.
- Twelve positions, (S0, S1, SH) four times. S0 50,000 shots, S1 50,000, SH 280,000, 380,000 in all. Within the backend's limits of 100,000 shots a position and 300 positions.
- Sampler: dynamical decoupling, gate twirling and measurement twirling off; no readout error mitigation; tag `t23` only.

All checks pass. Record: `rehearsal/check-t23-prego.json`.

## 4. The 48 hours of stamps, the window and the cycle

The walk ran from 21:59:27Z to 22:08:38Z over the 48 hours from 15 December 21:59Z. It made 549 calls and found 66 distinct stamps.

- **T1 stamps** (T1 changed on more than half the qubits): 16 December 10:46:04Z and 17 December 09:19:07Z, 22.55 hours apart.
- **CZ stamps** (CZ errors changed on more than half the edges): 16 December 12:56:07Z and 17 December 10:57:06Z, 22.02 hours apart.
- **The computed window:** 18 December 07:22:10Z to 09:28:05Z. Both intervals are inside 20 to 30 hours, so the window applies. Twenty minutes before it opens is 07:02:10Z on 18 December.
- **The cycle:** today's cycle is complete. Submissions have been allowed since 11:27:06Z today.

Today, from now to 23:59, nothing in the window or the cycle holds job A. The walk is made again at the go, and it took about nine minutes. A go has to come by about 23:40 for job A to go in today.

Record: `rehearsal/window-t23-prego.json`.

## 5. The allowance decision for job A

Read at 21:59:24Z. The estimate with its margin is covered: **SUBMIT**, if a go arrives. The figures are in the private record only.

## 6. The backend's count of pending jobs

ibm_fez is operational ("active"), with 7 pending jobs at 22:08:54Z.

## 7. Questions

Each place where the rule can't be applied as written, and each choice outside section 9:

1. **The order of the twelve positions.** Section 3 says "four repeats of S0 at 12,500 shots, S1 at 12,500 shots, SH at 70,000 shots", "in this order, not interleaved". I read that as (S0, S1, SH) four times, which is how the rehearsal input is laid out. The other reading is four S0, then four S1, then four SH. Which is it?
2. **U for job B's formula.** I would take U from the job's own recorded usage, the `qpu_charge_time_seconds` field, as test 22 recorded it. Is that right?
3. **R for job B's formula.** I would take R as the remaining seconds from the instance's usage read. If that read does not yet include job A's usage when it is made, n comes out larger than the formula means. Should I wait until the instance's consumed seconds have gone up by U before reading R, and how long should I wait before treating it as not updated?
4. **Saving a new stamp's table.** Section 5 asks for the table of any new stamp returned before the job's result is fetched, but sets no cadence. Should I read the stamp every five minutes while a job runs, and once at the fetch, as test 22's ruling 6 did?
5. **The walk at the go and the last stamp.** Should test 22's ruling 5 apply: if the read just before job A shows a stamp the walk did not see, check it against the cycle clause, and hold job A if T1 changed at it on more than half the qubits?
6. **When ibm_fez is not operational.** Section 4 says the runner waits but sets no cadence. Should I read every five minutes, as in test 22's ruling 6?
7. **The raw result's form.** I would save each raw result as fetched, as the provider's own JSON encoding of the result object, and record its SHA-256 before counting. Is that acceptable?
8. **The Hadamard check.** I read "the backend's own gates for one Hadamard" as the sequence the backend's translation gives for one Hadamard on that qubit at optimization level 0: rz(π/2), sx, rz(π/2). Is that the intended check?
9. **Section 5's published table in the counts file.** The script's form holds only `prob_meas1_prep0` and `prob_meas0_prep1`. I would save the full table (with `readout_error` and the stamp) as its own file, and put only the two values in the counts file. Is that right?
10. **Job B's qubits.** If a qubit that was not operational at job A is operational at job B, job B still reads only job A's qubits. I take that as the rule's meaning. Please confirm.
11. **Rehearsal item 2.** The fake backend can't simulate 156 qubits without a simulator package that isn't installed here. So item 2 used (a) outcomes drawn from FakeFez's readout table at full width, in qiskit's own result classes, and (b) qiskit's StatevectorSampler at 12 qubits. Does that meet item 2, or should I install qiskit-aer and run FakeFez itself?

No rulings have been received yet for this rule. The count of rulings after the hash is given in the final report.

## 8. Section 8 item 6, the runner's choice under section 9

Over the qubits read in both jobs, in rising order: the rank correlation (`analyse_t23.spearman`, imported unchanged) of job A's b with job B's b, and of job A's residual b − a with job B's, both taken from the two cards' per-qubit rows.

## 9. The runner's proposed answers, sent in the thread at 2026-12-17T22:12Z

1. (S0, S1, SH) four times, as the rehearsal input is laid out.
2. U is `qpu_charge_time_seconds` from job A's metrics, as test 22 recorded it.
3. R is read after job A's fetch, once the instance's consumed seconds have risen by at least U; read every 30 seconds for up to 10 minutes; failing that, the remaining seconds read before job A less U, and that is recorded.
4. The stamp is read every five minutes while a job runs, and once at the fetch.
5. Test 22's ruling 5 applies at the go.
6. Every five minutes, with the author told at once.
7. The raw result is saved as fetched, in the provider's JSON encoding, its SHA-256 recorded before counting.
8. The backend's translation of one Hadamard at optimization level 0, rz(π/2), sx, rz(π/2), and nothing else.
9. The full table and its stamp in its own file; the two values in the counts file.
10. Job B reads exactly job A's qubits; if one is not operational at job B's build, job B is not submitted.
11. Item 2 is met as run; the other way is to install qiskit-aer and run FakeFez itself.

None of these is a ruling until the author gives it.
