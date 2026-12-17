# Test 22: qubit 143 on ibm_fez, a monitor, the scan and two monitors (design D5), scored against Sandhi version 5's posted bets (rule, fixed before any job is built)

Drafted by Mantri on 17 December 2026 (UTC). This file becomes the rule when the author posts its SHA-256 in a public issue. That post is the author's approval. Before it, this file is a draft and no go can name it. After it, no word of it changes, and it is published unchanged with the run.

Every date and time in this rule, in the go and in the record is UTC.

## 1. What this test is, and what it is not

Sandhi is the desk model beside the record of qubit 143 on ibm_fez. Its version 5 makes three bets about one run of design D5. The bets, the script that scores them and a simulation were fixed by their SHA-256 digests in public issue 84 on 17 December 2026, before this rule was written and before any job of this test exists.

This test makes that run and scores it. It is the first run scored against version 5.

1. **The three bets of version 5** (direction, duty, the gap), read by version 5's own scorer.
2. **Where the first monitor's duty sits** (section 4 of the bets file), which is a description and not a bet.
3. **The outcomes version 5 carries from version 4.1,** read by version 4.1's own scorer.
4. **The scan again.** This is a sixth date for the qubit, after 16, 17, 19 and 21 October and 17 November 2026, and a fifth for the scan, which did not run on 21 October.

**What it is not.**

- It does not test whether the bets' bounds were well chosen. The bets file states its own limits, and this rule adds none and removes none.
- It gives no single verdict on version 5. Each bet and each carried outcome is reported on its own.
- It computes no word of tests 11, 12 or 15 of its own. What version 4.1's scorer prints of test 15's readings is reported as it prints it.
- It names no cause for any sharing, switching, difference, direction, gap or shape.

## 2. The files this rule rests on

| file | SHA-256 | fixed in |
|---|---|---|
| `sandhi-v5-bets.md` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | issue 84 |
| `score_sandhi_v5.py` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | issue 84 |
| `sandhi-v5-bets-direction-simulation.py` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | issue 84 |
| `sandhi-v5-bets-direction-simulation.json` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | issue 84 |
| version 4.1's `FORECAST-SHA256SUMS` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | the public repository at v0.11.0, `data/desk/sandhi/v4.1/` |
| the package's `src/manacitra/wait.py` at v0.11.0 (commit `938cb4a548b64eedadfd49f1f371b3cc7741ed5e`) | `6f68d97a4b8b68399c5e26f710e5444044ae3c909a8aca319ec445a8a28f5e6c` | release v0.11.0 |

Before anything else the runner computes each digest and compares. If one differs, nothing is built and the author is told.

**Rules this one borrows from, and what it takes.**

- **Test 7's rule** (`t7-rule.md`): the scan's circuits, its fits and its verdict table, as test 20's job 1 ran and analysed them. Its window clause is taken for job 1 only and is restated in section 4. Where the two differ, this rule holds.
- **Test 12's rule:** the structural checks on circuits as built, as test 20 applied them.
- **Test 20's rule and hand-back:** the monitor job (its job 2), the form of every hand-back file, and the scan's analysis (its section 3, job 1) less its word for the date and its per-span weights. Nothing else of its sections 3 to 6 is taken.
- **The bets file:** every reading of version 5. Where this rule and the bets file differ on a reading, the bets file holds. This rule adds the clauses the bets file leaves to it: the run, the stamps file, the hand-back's form and its checks.

## 3. The jobs

**Settings for every job:**

- dynamical decoupling, gate twirling and measurement twirling off;
- no readout error mitigation;
- qubit 143 alone, every other qubit idle in |0⟩ with no instruction on it.

**On the Open Plan instance, named in the go by its saved name, in the private record only.**

| job | name in the bets file | what it is |
|---|---|---|
| 1 | M0 | the monitor: test 20's job 2 exactly |
| 2 | S | the scan: test 7's, as test 20's job 1 |
| 3 | M1 | the monitor, rebuilt |
| 4 | M2 | the monitor, rebuilt |

- **The monitor:** 300 circuits. The two readout circuits, then 148 repeats of X then Y at a wait of 5.6 µs, then the two readout circuits. 1,000 shots each, submitted in that order, not interleaved. The wait is fixed and is not changed by anything the run returns.
- **The scan:** 64 waits, 0 to 63 µs, X and Y at each, and the two readout circuits: 130 circuits. Each is run as 2 copies of 1,500 shots, interleaving seed 22301.
- **The order and the pace.** Job 1 first. Each later job is submitted as soon as the result of the job before it is fetched and saved. Nothing is analysed between jobs.
- **Each job is submitted once.** A failed, cancelled or refused job is recorded and is not resubmitted.

**The clock.** Each monitor circuit's scheduled wait, as built, must lie within one millionth of a microsecond of 5.6 µs. On test 20's clock that was 1,400 steps of 4 ns, labelled 5.6000000000000005. If the circuits as built do not meet this, nothing is submitted and the author is told. The scorer refuses a job that does not meet it.

**The structural checks,** on the circuits as built and on the backend's snapshot, as test 20 applied test 12's: every instruction on 143; the gate sequence and the scheduled wait; the noiseless P(1) as each circuit's form requires; the positions in this rule's order.

## 4. Before job 1, and when a job is not submitted

**The go.** Nothing is submitted until the author's go names the date, the number of the public issue that carries this rule's digest, and the instance by its saved name, and says that Mantri's predictions are sealed.

**The estimates.** The scan: the usage the provider recorded for test 20's job 1. Each monitor: the usage it recorded for test 20's job 2. Each with the half-again margin that tests 20 and 21 used, in the unit the service reports. The figures stay in the private record.

**The allowance.** It is read and recorded, with the time, before each job, in the private record.

- **Before job 1:** if it covers all four estimates with their margins, the run starts. If it does not, nothing is submitted. The go lapses, and the run waits for a later go.
- **Before each later job:** the job is submitted only if its own estimate with the margin is within the allowance just read. If it is not, nothing more is submitted.

**The stamps, before job 1 only.** Test 7's window clause, as test 20 applied it:

- the runner walks ibm_fez's published calibration stamps for the previous 48 hours;
- job 1 is not submitted inside the computed window, nor in the 20 minutes before that window opens *(a choice: test 20's three jobs ran inside six minutes from first span to last, and this run has a fourth)*;
- job 1 is not submitted while the day's cycle is in progress: from a stamp at which T1 changed on more than half the qubits until 30 minutes after the next stamp at which CZ errors changed on more than half the edges;
- if the 48 hours hold no stamp at which T1 changed on more than half the qubits, no cycle is in progress and nothing holds job 1. If they show no day-to-day pattern, the computed window does not apply, as test 7's rule says.

**After job 1 is submitted, no later job is held for a stamp or a window.** This replaces test 7's clause for jobs 2 to 4. The four jobs are one design. A stamp that changes inside the run is recorded in the stamps file, and the bets file's section 6 says what is then read.

**The queue.** The runner reports the backend's count of pending jobs to the author before the go. This rule sets no limit on it. A long queue can carry a monitor span past the bets file's 600 s, and the bets file says what is then read.

**The date.** The go names the date. Job 1 is submitted on that date or not at all under that go. Once job 1 is submitted, jobs 2 to 4 follow under the same go whatever the clock says. A go lapses if job 1 has not been submitted by 23:59 of its date. No hold carries a go past midnight. A later go names its own date, the same issue number, the instance by its saved name, and that Mantri's predictions are sealed.

**When a job fails, is cancelled, is refused, or is not submitted for the allowance.**

| the job | what follows |
|---|---|
| job 1 (M0) | The run goes on. Version 5's scorer is run with no M0, and its word for section 4 is NO M0 IN THIS RUN. |
| job 2, 3 or 4 | Nothing more is submitted. Neither scorer is run. Every bet, section 4 and every carried outcome is NOT READ for this run, and the report says which job and how it ended. |
| a job that ran, whose result cannot be fetched; or a monitor job whose per-shot outcomes cannot be fetched in full | It is treated as failed: by the first row if it is job 1, by the second if it is job 2, 3 or 4. |

**If the runner's own machine or session stops between jobs,** the jobs go on when it can, under the same go, and the lateness is recorded. The bets file's time limits read what follows.

A run in which nothing is read leaves version 5 unscored. Whether there is another run is for the author, under a new rule.

## 5. The stamps file

The bets file requires one and leaves its making to this rule.

**A read** is one reading of ibm_fez's published calibration stamp, the last update time of the backend's properties as the service returns it, with the time the read was made. Reads are made as test 20's `stamps-t20.csv` records them, and at least:

1. once in the two minutes before job 1 is submitted *(a choice)*. **This is the first read;**
2. at each job's submission and after each job's result is fetched;
3. every five minutes while any job is queued or running, as test 7's rule reads the stamp;
4. once more, ten minutes or more after job 4's result is fetched *(a choice)*. **This is the last read.** If a job from 2 to 4 was not submitted, it is ten minutes or more after the last result fetched.

**The walk.** After the last read, the published history is walked across the stretch from the first read to the last, by the method of the 48 hours' walk.

**`stamps-t22.json` holds:**

- `source`: one sentence naming the service, the field read and the two methods;
- `window_start_utc`: the time of the first read;
- `window_end_utc`: the time of the last read;
- `changes_utc`: one entry for each distinct stamp, found by a read or by the walk, that differs from the stamp of the first read. Each entry is that stamp's own time, converted to UTC, to the second, written as an ISO time ending in Z. If there is none, the list is empty;
- `reads`: every read, with its time, its kind and the stamp it returned;
- `walk`: the walk's start, end, number of calls, and whether it finished.

**What shows the stretch is complete:** the list of reads, the longest gap between two of them, and the walk. If the walk fails or does not finish, `source` says so and the file stands on the reads alone.

**If a read could not be made.** The file is written with the reads there are. If the first read or the last read is missing, its window time is left out and `source` says so. The scorer then finds the stamps file unusable, and the bets file says what is read.

**What it cannot show.** A stamp the service publishes after the last read, with an own time inside the run, is not seen. A change's time is the stamp's own label and not the time the hardware changed. Both are limits of this test.

## 6. The hand-back's form, and its checks

Version 5's scorer trusts a well-formed hand-back. This section is what makes the hand-back well formed.

**The raw results are saved first,** as fetched, and are not changed afterwards. Every hand-back file is written from them, once, by code.

**The files, each in the form of the file of test 20's hand-back named beside it:**

| file | form of | what the scorers read in it |
|---|---|---|
| `counts-t22-job1.json`, `-job3`, `-job4` | `counts-t20-job2.json` | `backend`, `qubit`, `job_id`; `labels` in order of position, each with `position`, `block`, `quadrature`, `repeat`, `scheduled_wait_us`; `counts`; `execution_metadata.execution_spans`, each with `span`, `start_utc`, `stop_utc`, `duration_s`, `positions`, `shots_per_position` |
| `counts-t22-job2.json` | `counts-t20-job1.json` | `backend`, `qubit`, `job_id`; the execution spans' times |
| `shots-t22-job1.npz`, `-job3`, `-job4` | `shots-t20-job2.npz` | one array per position, `p000` to `p299`, each the 1,000 outcomes of that circuit, 0 or 1, in the order returned |
| `shots-t22-job1-meta.json`, `-job3`, `-job4` | `shots-t20-job2-meta.json` | as version 4.1's scorer reads them |
| `fits-t22-job2.json` | `fits-t20-job1.json` | under `jobs`, key `2`: `job_id`, `package_verdict`, `analysis.fits.P.params` (c, A, tau_prime_us, Delta0_MHz, phi0_rad, delta_MHz, b), `analysis.deciding.b_ci90` |
| `stamps-t22.json` | section 5 | `source`, `window_start_utc`, `window_end_utc`, `changes_utc` |

The scan's per-shot arrays are fetched and hashed with the others. Nothing reads them.

**The scan's fit** is made by the package's `ramsey_xy_fit` at v0.11.0, from job 2's counts, through the code that analysed test 20's job 1. Start seeds as test 20 used them (7302, 7303, 7305, 7306); the bootstrap of 2,000 draws with seed 22304. Its values are written to the fits file as returned. Between v0.8.0, which made test 20's fit, and v0.11.0, `wait.py` has lines added and none changed or removed, so `ramsey_xy_fit` is the same code. Readings that test 20's fits file carries beyond those the table names are not required. If the code writes them, nothing here reads them.

**The format checks.** After the per-shot arrays are fetched and their SHA-256 digests are recorded in a hashes-before-analysis file, and before any reading of the data, the runner checks and records in `format-check-t22.md`:

1. every JSON file of the table parses with a parser that refuses a key given twice in one object;
2. every arrays file holds exactly the names `p000` to `p299`, none twice;
3. in every counts file the spans' numbers are the whole numbers 0, 1, 2 and on, written as whole numbers, each used once;
4. every span's `duration_s` agrees with its stop less its start to within one microsecond *(a choice)*;
5. every monitor label's `scheduled_wait_us` is within one millionth of a microsecond of 5.6;
6. the seven fit values are finite numbers, and Δ0 and δ are within the 0.125 MHz that the two-line fit keeps them to;
7. the fits file's `job_id` under key `2` is job 2's, and the four jobs' ids are four different ids;
8. each file names ibm_fez and qubit 143.

**If a check fails,** no scorer is run. The fault is in the writing of a file, not in the run. The runner stops and tells the author which check and which file. The file may be written again from the saved raw results only under a dated ruling that names the fault. No job is resubmitted for it.

## 7. Version 5's scorer

Run once, unchanged, after the format checks pass and the stamps file is written:

```
python3 score_sandhi_v5.py --src PACKAGE/src --stamps stamps-t22.json --out sandhi-v5-card-t22.json \
  --scan counts-t22-job2.json fits-t22-job2.json --scan-job 2 \
  --m1 counts-t22-job3.json shots-t22-job3.npz \
  --m2 counts-t22-job4.json shots-t22-job4.npz \
  --m0 counts-t22-job1.json shots-t22-job1.npz
```

- `PACKAGE` is a checkout of the public repository at v0.11.0, with `wait.py`'s digest as in section 2.
- The output file does not exist before the run, and its folder can be written.
- If job 1 did not return a result, the last line is left out.
- The Python, numpy and scipy versions are recorded.

**What the scorer returns, and what each is.**

| it returns | exit code | what it is |
|---|---|---|
| a card with a word for each bet and for section 4 | 0 | The reading of the run. The words are those of the bets file: HOLDS, COUNTS AGAINST, NOT READ; and for section 4 NEAR THE MONITORS, NEAR THE SCAN, NEAR BOTH, NEAR NEITHER, NOT READ, NO M0 IN THIS RUN. |
| INPUT REFUSED | 2 | A fault of the hand-back. No reading. Treated as a failed format check. |
| SCORER ERROR | 3 | A fault of the scorer. No reading. Reported as it is. The scorer is not edited. |
| anything else, or no card | | No reading. Reported as it is. |

The card is the record of version 5's readings. The report copies its numbers from the card and computes none of them a second way. The scorer calls itself a draft that is not hashed. The bets file says why that label was left. Its digest identifies it.

The runner runs it once. A second run by the runner happens only under a dated ruling. The desk's recount is the desk's own run on copies of the same files. Its card is set beside the runner's, and where they differ the recount says so and neither card is changed.

## 8. Version 4.1's scorer, for the carried outcomes

Run once, unchanged, on jobs 3 and 4 as D1's two monitor jobs, with keys `job3` and `job4`, by the command test 20 used less its shuffled job and that job's fits. Test 18 ran it so, with no shuffled job.

- **Before it runs:** every file in its folder is checked against `FORECAST-SHA256SUMS`, and the predictions files against their posted digests (`5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f` for the `.md` and `a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54` for the `.json`).
- **The supplied inputs:** C1, the actual design; C2, the actual sweep time. The scorer takes both from the jobs.
- **If its compiled library does not load,** it is rebuilt from its hashed source, with the compiler, the command and the new digest recorded. Any other failure is reported, not repaired.
- The scorecard is written as `scorecard-v41-t22.json` and labelled **VERSION 4.1'S SCORER, FOR VERSION 5'S CARRIED OUTCOMES.**

**What version 5 reads in that scorecard, fixed now.** Version 4.1's posted predictions say: "Any 143 monitor span reading INDEPENDENT or UNDECIDED counts against sharing. More than one monitor span with a dwell probability below 0.01 counts against the dwell description. A CHANGE boundary counts against its prediction where that indexed boundary had CHANGE probability below five percent." The family cutoffs are the scorer's own, calibrated through the actual design. The table names the scorecard's fields that carry these, as they stand in test 20's scorecard.

| carried outcome (bets file, section 1) | where in the scorecard | counts against version 5 when |
|---|---|---|
| the correlation family | the `families` entry named `correlation` | its `counts_against` is true |
| every monitor span SHARED | `sharing_spans_counting_against` | the list is not empty |
| the dwell description | `more_than_one_monitor_dwell_failure` | it is true |
| a CHANGE boundary | the rows of `boundary_CHANGE_against_low_probability` in the scenario named `actual` | any row's `counts_against` is true |
| the difference of the two jobs' mean duties | the `families` entry named `job_mean_duty_difference` | never: it is reported against its interval, with no cutoff |
| the counts of the boundary words, any likelihood rejection, the preference for the returned order | as the scorecard gives them | never: reported |

- **The words.** Each of the first four rows gets COUNTS AGAINST, DOES NOT COUNT AGAINST or NOT READ. The last two rows get REPORTED.
- **Otherwise,** where a row's condition is not met, its word is DOES NOT COUNT AGAINST.
- **NOT READ is settled first.** A carried outcome is NOT READ if its place in the scorecard is missing, if its status there is not `scored` where it carries one, or, for the dwell description, if `monitor_dwell_tests_complete` is not true. For the CHANGE boundary, a row whose status is not `scored` is left out, and the outcome is NOT READ only if no row is scored.
- **The scorecard's `duty` and `emissions` families are not version 5's.** They are reported under the label "version 4.1's words, not version 5's". Version 5's words for duty and direction are section 7's.
- The scorecard is set beside test 18's and test 20's and is not pooled with them.

## 9. The scan

Test 7's analysis and verdict table on job 2, as test 20's job 1 was analysed. The verdict is the package's word. δ, b and their intervals are set beside those of the four earlier scans (16, 17 and 19 October, 17 November), as test 20's fits file sets them. Differences are reported and not reconciled. This test adds no word of its own to the scan.

## 10. The choices the runner makes, and no others

1. The polling interval inside the limits of section 5.
2. Whether the per-shot arrays are fetched with each result or after job 4, provided no job waits on a fetch it does not need.
3. Whether a job's circuits are rebuilt at submission. If they are, the structural checks and the clock check are repeated on the rebuild.
4. The names of its scripts, and the layout of its report.
5. The Python environment, with every version recorded.

**Anything not on this list is fixed by this rule.** If a choice arises that is not listed:

- before job 1 is submitted, the runner stops and asks;
- after job 1 is submitted, the jobs go on as section 3 says, and the runner stops before any reading of the data and asks.

## 11. What the words mean, fixed now

- **HOLDS** means the run did not count against that bet by its rule. It does not show the bet is right, and the bets file says the rule's risk is not calibrated.
- **COUNTS AGAINST** counts against version 5 for this run. The report does not explain it away, by the weeks between or by anything else, and names no cause.
- **NOT READ** counts neither for nor against. The report gives the reason the scorer gives.
- **The section 4 words** describe closeness and nothing more.
- **A carried outcome's words** mean what version 4.1's posted predictions say counts against that outcome, read from its scorer's own fields by section 8's table, and nothing more. DOES NOT COUNT AGAINST does not show the outcome right.
- **INPUT REFUSED and SCORER ERROR** are not readings of the run.
- Nothing in the run's report is adopted by its writing. The bets, the scorer and this rule are not changed after the data, whatever they show.
- Nothing here says whether version 5 will be scored a second time. If it is, that test's rule says how the two scorecards stand beside each other.

## 12. The rehearsal, before the go

It uses no hardware. It runs on test 20's hand-back, which is among the dates the bets were drawn from. So it checks the code and the files' form and scores nothing.

1. `python3 score_sandhi_v5.py --worked-cases --grid` ends with exit code 0.
2. **The fit.** Test 20's job 1 is fitted again from `counts-t20-job1.json` with the package at v0.11.0, test 20's seeds (7302, 7303, 7305, 7306; bootstrap 20304), through the code that will fit job 2, and written in the form section 6 requires, under key `1`. Required: the package's word is TWO FIXED FREQUENCIES, and each of the seven P values agrees with `fits-t20-job1.json` to one part in 100,000 *(a choice)*.
3. **Version 5's scorer** on that fits file, with `--scan-job 1`, test 20's job 1 counts as the scan, its jobs 2 and 3 as M1 and M2, no M0, and this stamps file:

   ```
   {"source": "made for the rehearsal: test 20's three jobs each recorded one stamp at submission and after fetch, and they are equal", "window_start_utc": "2026-11-17T00:21:38.844175", "window_end_utc": "2026-11-17T00:47:16.743063", "changes_utc": []}
   ```

   Required, as the desk's run of 17 December gave them:

   | reading | required |
   |---|---|
   | direction | 12 comparisons, none outside 8°, the largest 5.883°, HOLDS |
   | duty | 6 spans read, none outside, mean 0.392167, HOLDS |
   | the gap | w 0.514759, d 0.392167, G 0.122593, HOLDS |
   | section 4 | NO M0 IN THIS RUN |
   | whole repeats, by span | 49, 49, 48, 49, 50, 49 |
   | duty, by span | 0.370, 0.397, 0.350, 0.451, 0.401, 0.384 |
   | sweeps on the threshold, by span | 3, 0, 2, 1, 1, 0 |

   The words, the counts and the duties must match exactly. The largest direction, w and G must match to 0.001 *(a choice)*.
4. **The format checks** of section 6 are run on those same files of test 20, with key `1` and job 1's id in the place of key `2` and job 2's. All that apply must pass.
5. **The stamps writer** is run on test 20's `stamps-t20.csv`, and its output is shown in the report before the go. Nothing is required of it but the form of section 5.
6. **Version 4.1's scorer:** its files are checked against `FORECAST-SHA256SUMS`. It is not run in the rehearsal.

If any required item is not met, there is no go. The runner reports what differed and the author rules.

## 13. The reporting

The hand-back:

- `report-t22.md`: the stamps, estimates and decisions without allowance figures; the scan's fits and verdict; the spans; the card's words and numbers; the carried outcomes as section 8 reads them; the rulings this rule needed after its hash, counted;
- `sandhi-v5-card-t22.json` and `scorecard-v41-t22.json`;
- the files of section 6, with `format-check-t22.md`;
- the per-shot arrays and their hashes-before-analysis file (not published);
- `hash-check-t22.md`, with section 2's comparisons and the rule's own;
- the rehearsal's outputs;
- the bets file, the scorer and the simulation, unchanged, for publication with this record as issue 84 says;
- the scripts as run;
- `SHA256SUMS`.

Job names and tags carry the test number only. The instance is named by its saved name only, and only in the private record. No allowance figure appears in a public file.

## 14. Who made what

- **Drafted** by Mantri, the desk. **Approved** by the author, by posting this file's digest. **Run** by the hardware runner in the author's environment. **Recounted** by Mantri from the hand-back, with the scorer run again on the same files.
- **Mantri's expectations are sealed** in the desk's project before the go. The runner reads no file with SEALED in its name.
- **No second reader has read this rule.** The bets and the scorer were read four times by one. This rule's own checks are the checklist the desk keeps for rules, answered beside this file, and the rehearsal of section 12.
- **What the desk read before drafting:** the scorer's code; test 20's counts, fits and stamps files, for the fields named in section 6; test 18's and test 20's scorecards, for the fields named in section 8; the line of version 4.1's predictions quoted there; the window clause of test 7's rule; the seeds in test 20's analysis script; the difference in `wait.py` between v0.8.0 and v0.11.0. **What it did not read:** test 12's rule, the rest of test 7's rule, and the runner's scripts beyond those seeds. Where this rule says "as test 20 applied it", it rests on test 20's run having applied it, which the desk recounted then.
- **The desk's count of this rule's faults** will be the rulings it needs after its hash. Tests 19, 20 and 21 needed five, four and four.
