# Test 23: on ibm_fez, a qubit's measured readout asymmetry against its bias after a Hadamard, taken in one job (rule, fixed before any job is built)

Drafted by Mantri on 17 December 2026 (UTC). This file becomes the rule when the author posts its SHA-256 in a public issue. That post is the author's approval. Before it, this file is a draft and no go can name it. After it, no word of it changes, and it is published unchanged with the run.

Every date and time in this rule, in the go and in the record is UTC.

## 1. The question, and what this test is not

A qubit read with no gate should read 0, and after an X should read 1. Call the two error rates e01 = P(1|0) and e10 = P(0|1). For a qubit put through one Hadamard and read with no twirling, a formula with no free number says its share of ones is one half plus the bias (e01 − e10) / 2. Call (e01 − e10) / 2 the asymmetry.

A preprint (Billah, Masud and Sarker, arXiv:2612.06168v1) tested that formula on ibm_fez on 25 October 2026 with the asymmetry taken from the provider's calibration snapshot, and found it predicted a qubit's bias worse than one constant for every qubit. This repository's finding 27 measured readout on ibm_fez on 15 October and set it beside the published table, with no Hadamard.

**The question here:** when the asymmetry is measured in the same job as the Hadamard, does it predict the bias better than a constant? And does the published table, on this date?

**What it is not.**

- Not a replication of that preprint. The date, the qubits, the shot counts and the way the published table is read all differ.
- Not a test of any model of this repository's desk. Nothing here scores Sandhi.
- It names no cause for a bias, an asymmetry, a difference or an agreement.

## 2. The files this rule rests on

| file | SHA-256 |
|---|---|
| `analyse_t23.py`, the analysis | `4e18c4dae77986895dd9735e887a71df17965bbeb35c94239e4837a54e3f6be9` |
| `t23-rehearsal-input.json`, a made-up job | `250209aad57e12c9065cef63a400dfd73064fe7ac29854349f4861105a42cf63` |
| `t23-rehearsal-expected.json`, the card the analysis gives on it | `b11e848cae5b661df3c2f355eae350a9240ab56ff0153bb003066f8dc85af496` |

Before anything else the runner computes each digest and compares. If one differs, nothing is built and the author is told.

**Where the analysis is defined.** Section 6 states it in words. `analyse_t23.py` computes it. Where the two differ on arithmetic, the script holds, and the difference is reported as a fault of this rule.

**What is borrowed.** From test 19's rule: the two survey circuits, which qubits are read, and saving the published table before the job. From test 22's rule: the go, the checks before the first job, and what follows a job that does not run, restated here in sections 4 and 5. Where this rule and either of those differ, this rule holds.

## 3. The jobs

**Three circuits,** each on every qubit read at once, qubit i measured into classical bit i:

- **S0:** no gate, then measure.
- **S1:** one X, then measure.
- **SH:** one Hadamard, then measure.

**The qubits read** are those the backend reports as operational when job A is built. A qubit that is not operational is listed and not read. Job B reads the same qubits. If one of them is not operational when job B is built, job B is not submitted.

**Settings for both jobs:** dynamical decoupling, gate twirling and measurement twirling off; no readout error mitigation; the layout pinned, so that circuit qubit i is physical qubit i.

**Job A, twelve positions in this order, not interleaved:** four repeats of S0 at 12,500 shots, S1 at 12,500 shots, SH at 70,000 shots. That is 50,000 shots of S0, 50,000 of S1 and 280,000 of SH.

**Job B, the same twelve positions,** with SH at n shots a position. It is a second job of the same design, read on its own and set beside job A.

- With U the usage the provider records for job A, in seconds, and R the allowance read before job B, in seconds: **n is the largest multiple of 1,000, at most 100,000, for which (100,000 + 4n) × (U / 380,000) × 1.05 is at or below R.**
- If that n is below 10,000, job B is not submitted *(a choice)*.
- The margin of one part in twenty is a choice: job A is the same design on the same day.

**The order and the pace.** Job A first. Job B is built and submitted as soon as job A's result is fetched and saved and n is fixed. Nothing is analysed between the jobs.

**Each job is submitted once.** A failed, cancelled or refused job is recorded and is not resubmitted.

**The structural checks,** on the circuits as built and on the backend's snapshot: on every qubit read, S0 carries no gate, S1 exactly one X, and SH the backend's own gates for one Hadamard and nothing else; every qubit read is measured into its own bit; no instruction touches a qubit that is not read; the noiseless P(1) is 0, 1 and one half; the positions and their shots are this rule's.

## 4. Before job A, and when a job is not submitted

**The go.** Nothing is submitted until the author's go names the date, the number of the public issue that carries this rule's digest, and the instance by its saved name, and says that Mantri's predictions are sealed.

**The estimate for job A:** 380,000 shots at the rate of test 22's monitor jobs, 82 s for 300,000 shots, with the half-again margin. Usage, estimates and the allowance are compared in seconds. The figures stay in the private record.

**The allowance.** It is read and recorded, with the time, before each job, in the private record. If it does not cover job A's estimate with its margin, nothing is submitted and the go lapses.

**The stamps, before job A only,** as test 22's rule states them:

- the runner walks ibm_fez's published calibration stamps for the previous 48 hours, at the go, and job A waits for the walk;
- job A is not submitted inside the computed window, nor in the 20 minutes before it opens;
- job A is not submitted while the day's cycle is in progress: from a stamp at which T1 changed on more than half the qubits until 30 minutes after the next stamp at which CZ errors changed on more than half the edges;
- if the 48 hours hold no such T1 stamp, no cycle is in progress. If they show no day-to-day pattern, the computed window does not apply.

Job B is not held for a stamp or a window.

**If ibm_fez is not operational** when a job is due, no submission is made. The runner tells the author and waits. The job is submitted once, when ibm_fez is operational, after a fresh allowance read, and for job A after the checks above are made again. The lateness is recorded.

**The date.** The go names the date. Job A is submitted on that date or not at all under that go. Once job A is submitted, job B follows under the same go whatever the clock says. No hold carries a go past 23:59 of its date. A later go names its own date, the same issue number, the instance, and that Mantri's predictions are sealed.

**When a job gives no result.**

| what happened | what follows |
|---|---|
| job A fails, is cancelled, is refused, or its result cannot be fetched | Job B is not submitted. The test has no word. |
| job B is not submitted, fails, is cancelled, is refused, or its result cannot be fetched | Job A is read alone. Job B has no word, and the report says why. |
| the runner's machine or session stops between the jobs | Job B goes in when it can, under the same go. The lateness is recorded. |

## 5. What is saved

- **The published table** of every qubit read, `prob_meas1_prep0` and `prob_meas0_prep1`, at the stamp in force, saved before each job is submitted, with the stamp. If a new stamp is returned before the job's result is fetched, that table is saved too. The word is computed against the table saved before submission. The other is reported beside.
- **The stamp** at build, at submission and after the fetch of each job.
- **The raw result** of each job, as fetched, saved first and not changed. Its SHA-256 is recorded before any counting. It is not published.
- **`counts-t23-jobA.json` and `counts-t23-jobB.json`,** each written once from the raw result, in the form `analyse_t23.py`'s opening comment states: the backend, the job id, the qubits read, the twelve positions in the order run with their circuit, repeat, shots and each qubit's count of ones, and the published table saved before submission.

## 6. The analysis, per job

`python3 analyse_t23.py counts-t23-jobA.json card-t23-jobA.json`, and the same for job B. Run once for each job, unchanged. The Python and numpy versions are recorded.

For each qubit read, over all the job's positions:

- **e01:** the ones in the S0 shots over the S0 shots. **e10:** the zeros in the S1 shots over the S1 shots.
- **The measured asymmetry:** a = (e01 − e10) / 2.
- **The bias:** b = the ones in the SH shots over the SH shots, less one half.
- **The published asymmetry:** half of `prob_meas1_prep0` less `prob_meas0_prep1`. A qubit with either value missing is left out of the published reading only, and named.

**The reading of a prediction** p of b, over a set of qubits:

- c is the median of b over the set, computed once;
- D is the mean of |b − p| less the mean of |b − c|;
- the set is resampled 10,000 times with replacement, from `numpy.random.default_rng(23301)`, D is recomputed on each resample with c kept, and the interval runs from the 2.5th to the 97.5th percentile of those;
- the interval's ends are compared with 0 as computed, with no rounding.

**Each reading is made twice:** on every qubit of its set, and with the qubit of largest |b| left out, the lowest numbered if two are equal.

A set of fewer than ten qubits is NOT READ *(a choice)*.

## 7. The words, per job

For the measured asymmetry, and separately for the published asymmetry:

| word | condition |
|---|---|
| **BETTER THAN A CONSTANT** | the interval's upper end is below 0 |
| **WORSE THAN A CONSTANT** | the interval's lower end is above 0 |
| **NOT SEPARATED FROM A CONSTANT** | otherwise |
| **NOT READ** | the set has fewer than ten qubits |

- **The word is the one on every qubit of the set.** The word with one qubit left out is reported beside it.
- **ONE QUBIT DECIDES** is added to a word when leaving that qubit out changes it.
- **INPUT REFUSED** from the script is a fault of the counts file and no reading. The runner stops and tells the author. The file may be written again from the raw result only under a dated ruling. No job is resubmitted for it.
- Job A's words are the test's. Job B's are reported beside them and are not pooled with them.

## 8. Reported beside the words, not used in them

From each job's card, as the script writes them:

1. the rank correlation of each prediction with b, and the least-squares slope of b on it, on every qubit and with the one left out;
2. the medians of |b|, |a| and the published |asymmetry|;
3. the number of qubits whose residual b − a is beyond both 0.005 and three of its standard errors from the shots (0.005 is a choice, near the preprint's median bias of 0.0058);
4. the largest change of any qubit's b between the four repeats;
5. qubit 72's row and qubit 143's row, where they are read;
6. between the two jobs: the rank correlation of b in job A with b in job B, and of the residuals. This one the runner computes, and says how.

Set beside, with their sources: the preprint's 0.286 for qubit 72 on 25 October, and the 0.188 that this repository's survey of 15 October gives by the formula.

## 9. The choices the runner makes, and no others

1. The names of its scripts and the layout of its report.
2. The Python environment and the install that builds the circuits, with every version recorded.
3. Whether the circuits are rebuilt at submission. If they are, the structural checks are repeated.
4. How item 6 of section 8 is computed.

Anything else is fixed by this rule. If a choice arises that is not listed: before job A is submitted the runner stops and asks; after it, job B goes on as section 3 says and the runner stops before any counting and asks.

## 10. What the words mean, fixed now

- **BETTER THAN A CONSTANT** says that on this job the prediction's mean absolute error over the qubits was below a constant's, with an interval over qubits clear of zero. It does not say the formula is right, or that readout is the only thing in the bias.
- **WORSE THAN A CONSTANT** does not say the prediction carries no information. In the desk check a prediction right in sign and order and wrong in size by a factor of two reads this way. The slope and the rank correlation are beside for that reason.
- **The unit is the qubit.** Shots are not treated as repeats of the experiment.
- **All the qubits are driven and read at once.** In S0 and S1 a qubit's neighbours are all in one state, and in SH they are not. The formula is tested as it would be used on a whole register, and this rule does not separate that difference.
- **e10 is measured after an X and b after a Hadamard.** Gate error and the error of the starting state are inside them and are not separated.
- Nothing in the run's report is adopted by its writing, and the rule is not changed after the data, whatever they show.

## 11. The rehearsal, before the go

No hardware.

1. `python3 analyse_t23.py t23-rehearsal-input.json OUT.json` must give `t23-rehearsal-expected.json`: every word and whole number the same, every other number within one part in a thousand million, the versions aside.
2. The runner's writer of the counts file is run on a result of this design from a simulator or a fake backend, and the analysis must accept its file.
3. The circuits are built against ibm_fez and the structural checks made, with nothing submitted.
4. The 48 hours' walk, the window and the cycle, the allowance decision and the count of pending jobs are reported.

If item 1, 2 or 3 is not met, there is no go, and the author rules.

**Mantri's desk check before the hash** (`desk-check-t23-mantri.py`, 100 made-up jobs a case, job A's shots, the asymmetries of the 15 October survey as the truth):

| case | BETTER | WORSE | NOT SEPARATED | one qubit decides |
|---|---|---|---|---|
| 1. the formula holds | 100 | 0 | 0 | 0 |
| 2. the bias is the asymmetries dealt to other qubits | 0 | 97 | 3 | 2 |
| 3. no bias at all | 0 | 100 | 0 | 0 |
| 4. the formula plus an independent part, sd 0.006 | 100 | 0 | 0 | 0 |
| 5. the formula plus an independent part, sd 0.02 | 97 | 0 | 3 | 25 |
| 6. half the formula | 0 | 100 | 0 | 0 |
| 7. the formula holds, predicted by 15 October's published table | 0 | 100 | 0 | 0 |

Cases 1 and 2 were the required ones: BETTER on at least 95 where the formula holds, and on no more than 5 where the asymmetries are dealt to other qubits. Both are met. The rest are recorded as limits. Case 6 is the limit section 10 states. Case 5 shows the flag at work.

## 12. The reporting

The hand-back: `report-t23.md`, with the stamps, the estimate and the decisions without allowance figures, n as fixed for job B, the words, the items of section 8 and the count of rulings this rule needed after its hash; the two counts files and the two cards; the published tables as saved; the hash check; the rehearsal's outputs; the scripts as run, with `analyse_t23.py` unchanged; `SHA256SUMS`. The raw results are named by their SHA-256 and not published.

Job names and tags carry the test number only. The instance is named by its saved name only, and only in the private record. No allowance figure appears in a public file.

## 13. Who made what

- **Drafted** by Mantri, the desk, with the analysis script and the desk check. **Approved** by the author, by posting this file's digest. **Run** by the hardware runner. **Recounted** by Mantri from the counts files, with the script run again on copies.
- **Mantri's expectations are sealed** before the go. The runner reads no file with SEALED in its name.
- **No second reader has read this rule or the script.**
- **What the desk read before drafting:** test 19's rule, sections 1 to 9; test 22's rule and its eight rulings; the preprint in full; the survey of 15 October in this repository. **What it did not read:** the runner's scripts for test 19's survey, and how the provider's result is turned into counts for each qubit.
- **Job B's size follows from the allowance by section 3's formula.** The question needs job A alone. The second job is a repeat of the same design, and its size is set by what the allowance holds.
- **The count of this rule's faults** will be every numbered ruling it needs after its hash. Tests 19 to 22 needed five, four, four and eight.
