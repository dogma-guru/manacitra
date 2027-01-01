# Test 24: qubit 143 on ibm_fez, design D5, SECOND RUN, scored against Sandhi version 5's posted bets (rule, fixed before any job is built)

Drafted by the desk on 1 January 2027 (UTC). This file becomes the rule when the author posts its SHA-256 in a public issue. That post is the author's approval. Before it, this file is a draft and no go can name it. After it, no word of it changes, and it is published unchanged with the run.

Every date and time in this rule, in the go and in the record is UTC.

## 1. What this test is, and what it is not

Sandhi is the desk model beside the record of qubit 143 on ibm_fez. Its version 5 makes three bets about one run of design D5. They were fixed in public issue 84 on 17 December 2026 and were scored once, on test 22, the same day. None counted against it.

This test makes the same run again and scores it by the same bets, unchanged. It is the SECOND RUN of design D5 and version 5's second scoring. Test 22's rule left open whether there would be one, and said that if there was, its rule would say how the two scorecards stand beside each other.

**NOT READ is a live outcome of this run.** Version 5 reads its states in Y alone. On test 22 the scan's two lines were 0.704 apart in Y, down from 0.896 in November, and one span of six fell below the gate of 0.55, at 0.508. In the desk's made-up runs a further turn of about 6° the same way left about three spans passing the gate, too few to read any bet in 19 of 20. NOT READ counts neither for nor against version 5. Y stays the quadrature whatever the data show. Section 8 says what follows.

**What it reads.**

1. **The three bets of version 5** (direction, duty, the gap), read by version 5's own scorer.
2. **Where the first monitor's duty sits** (section 4 of the bets file), which is a description and not a bet.
3. **The outcomes version 5 carries from version 4.1,** read by version 4.1's own scorer.
4. **The scan again.** A seventh date for the qubit and a sixth for the scan.

**What it is not.**

- It is not a version 6. No bet, bound, gate, count or quadrature is changed. The bets were drawn from three dates before test 22 and have not been refitted to test 22.
- It does not test whether the bets' bounds were well chosen.
- It gives no single verdict on version 5, and no word for the two runs together. Section 10 says how the two scorecards stand beside each other.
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
| test 22's `t22-rule.md` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | issue 85 |
| test 22's card, `sandhi-v5-card-t22.json` | `67c58ade421d446234ef477784c6b6a5785ab0cfd6f1cfdeafce52ec733a6d95` | test 22's hand-back |
| test 22's scorecard, `scorecard-v41-t22.json` as delivered | `4f4f2059d2d4d556f7f4b687f304bb2d2a3c5065c7cebd230c8ed83aa05c0c19` | test 22's hand-back |
| the desk's made-up runs, `t24_turned_runs.py` | `fc12cbad82b5475748985015519ae7859418149f282bd4e238751c7e618f1fa7` | this rule |
| their table, `t24-turned-table.json` | `c26769217ab3a9ff7e7f12ba057ae5861545036f196cf8d8e49089ddd3a9e08c` | this rule |

Before anything else the runner computes each digest and compares. If one differs, nothing is built and the author is told.

**What is borrowed.**

- **Test 22's run** is the model for every step: its circuits, its checks, its stamp reads, its fits and its file forms, as its hand-back shows them. Its rule needed eight rulings after its hash. Those that apply are written into this rule's own text. Where this rule and test 22's rule or rulings differ, this rule holds.
- **Test 7's rule,** for the scan's circuits, fits and verdict table, and for the window clause restated in section 4.
- **The bets file,** for every reading of version 5. Where this rule and the bets file differ on a reading, the bets file holds.

## 3. The jobs

**Settings for every job:** dynamical decoupling, gate twirling and measurement twirling off; no readout error mitigation; qubit 143 alone, every other qubit idle in |0⟩ with no instruction on it. Every job goes to the Open Plan instance named in the go by its saved name, in the private record only.

| job | name in the bets file | what it is |
|---|---|---|
| 1 | M0 | the monitor: test 22's job 1 exactly |
| 2 | S | the scan: test 22's job 2, with the interleaving seed below |
| 3 | M1 | the monitor, rebuilt |
| 4 | M2 | the monitor, rebuilt |

- **The monitor:** 300 circuits. The two readout circuits, then 148 repeats of X then Y at a wait of 5.6 µs, then the two readout circuits. 1,000 shots each, submitted in that order, not interleaved. The wait is fixed and is not changed by anything the run returns.
- **The scan:** 64 waits, 0 to 63 µs, X and Y at each, and the two readout circuits: 130 circuits. Each is run as 2 copies of 1,500 shots, interleaving seed 24301.
- **The build.** The circuits are built with the package at v0.7.0 (commit `b782d00238b7df40e1fbfd4da674968cf653c8d7`), as tests 20 and 22 built them. The package at v0.11.0 is used for the scan's fit and as the scorer's `--src`. A `git archive` of tag v0.11.0 may serve as PACKAGE; it holds `src/` and whatever the fit's code imports. Both commits are recorded.
- **The order and the pace.** Job 1 first. Each later job is submitted as soon as the result of the job before it is fetched and saved. Nothing is analysed between jobs.
- **Each job is submitted once.** A failed, cancelled or refused job is recorded and is not resubmitted.

**The clock.** Each monitor circuit's scheduled wait, as built, must lie within one millionth of a microsecond of 5.6 µs. If it does not, nothing is submitted and the author is told.

**The structural checks,** on the circuits as built and again on any rebuild at submission, as test 22 made them: every instruction on 143; the gate sequence and the scheduled wait; the noiseless P(1) as each circuit's form requires; the positions in this rule's order.

## 4. Before job 1, and when a job is not submitted

**The go.** Nothing is submitted until the author's go does all four of these: names the UTC date; names the number of the public issue that carries this rule's digest; names the instance by its saved name; and says that Mantri's predictions are sealed. A go missing one is refused, with the missing item named.

**The date.** Job 1 is submitted on the go's UTC date or not at all under that go. A go lapses at 23:59:59 of its date if job 1 has not been submitted. No hold carries a go past midnight. Once job 1 is submitted, jobs 2 to 4 follow under the same go whatever the clock says. A later go names all four items again.

**The estimates.** Each job's estimate is the usage the provider recorded for the same job of test 22, with a half-again margin. The figures stay in the private record.

**The allowance** is read and recorded, with the time, before each job, in the private record. Everything is compared in seconds.

- **Before job 1:** if the remaining seconds cover all four estimates with their margins, the run starts. If not, nothing is submitted and the go lapses.
- **Before each later job:** the job is submitted only if its estimate with the margin is within the remaining seconds. The service's figure can lag behind a job just finished. So the remaining seconds are the smaller of two numbers: the live figure, and the figure read before job 1 less the recorded usage of this run's finished jobs. If a finished job's recorded usage cannot be read yet, its estimate with the margin stands in for it. If the job's estimate is not within that, nothing more is submitted.

**The stamps, before job 1 only.**

- At the go, the runner walks ibm_fez's published calibration stamps for the previous 48 hours. Job 1 waits for the walk.
- **The window.** Find the stamps at which T1 changed on more than half the qubits, and those at which CZ errors changed on more than half the edges. Each expected stamp is the last one plus the mean of the day-to-day intervals seen. The window runs from 30 minutes before the next expected T1 stamp to 30 minutes after the next expected CZ stamp. Job 1 is not submitted inside it, nor in the 20 minutes before it opens. If the 48 hours show no such pattern, or an interval lies outside 20 to 30 hours, the computed window does not apply, and that is recorded.
- **The day's cycle.** In every case job 1 is not submitted from a stamp at which T1 changed on more than half the qubits until 30 minutes after the next stamp at which CZ errors changed on more than half the edges. If the 48 hours hold no such T1 stamp, no cycle is in progress.
- **A stamp the walk did not see.** If the first read of section 5 returns one, it is checked against the cycle clause before job 1 is submitted. If that check runs past the two minutes of section 5, a new read is made, and that read is the first read.
- **Nothing else holds job 1.** It goes in as soon as these checks pass.

**After job 1 is submitted, no later job is held for a stamp or a window.** A stamp that changes inside the run is recorded in the stamps file, and the bets file's section 6 says what is then read.

**When ibm_fez is not operational.** Job 1 is not submitted while it is not, and the go's date clause stands. A later job waits: the author is told at once, the status and the stamp are read every five minutes, and the job is submitted once, as soon as ibm_fez is operational, after the allowance is read again. The lateness and its reason are recorded. The wait ends otherwise only by the author's dated ruling to stop, and the job is then treated as not submitted.

**The queue.** The runner reports the backend's count of pending jobs before the go. This rule sets no limit on it. A long queue can carry a monitor span past the bets file's 600 s, and the bets file says what is then read.

**When a job fails, is cancelled, is refused, or is not submitted.**

| the job | what follows |
|---|---|
| job 1 (M0), once submitted | The run goes on. Version 5's scorer is run with no M0, and its word for section 4 is NO M0 IN THIS RUN. |
| job 2, 3 or 4 | Nothing more is submitted. Neither scorer is run. Every bet, section 4 and every carried outcome is NOT READ for this run, and the report says which job and how it ended. |
| a job that ran, whose result cannot be fetched; or a monitor job whose per-shot outcomes cannot be fetched in full | It is treated as failed: by the first row if it is job 1, by the second if it is job 2, 3 or 4. |

**If the runner's own machine or session stops between jobs,** the jobs go on when it can, under the same go, and the lateness is recorded.

A run in which nothing is read is still this test's run. It is not repeated under this rule.

## 5. The stamps file

**A read** is one reading of ibm_fez's published calibration stamp, the last update time of the backend's properties as the service returns it, with the time the read was made. Reads are made as test 22's `stamps-t22.csv` records them, and at least:

1. once after the walk at the go and in the two minutes before job 1 is submitted. **This is the first read;**
2. at each job's submission and after each job's result is fetched;
3. every five minutes while any job is queued or running;
4. once more, ten minutes or more after the last job's result is fetched. **This is the last read.**

**The walk of the run.** After the last read, the published history is walked across the stretch from the first read to the last.

**`stamps-t24.json`** has the form of `stamps-t22.json`: `source`, one sentence naming the service, ibm_fez, the field read and the two methods; `window_start_utc` and `window_end_utc`, the times of the first and last reads; `changes_utc`, one entry for every distinct stamp found by a read or by the walk that differs from the first read's stamp, whatever it changed, each that stamp's own time in UTC to the second; `reads`; and `walk`. If there is no change the list is empty.

- **Beside each change in `changes_utc`,** whether its own time lies inside the stretch or before it, the report gives the time of the read that first returned it and which published values changed at it. For a stamp found by the walk and returned by no read, the report says so in place of that time. That is a fact beside and changes no word.
- **If the walk fails or does not finish,** `source` says so and the file stands on the reads alone.
- **If the first or the last read is missing,** its window time is left out and `source` says so. The scorer then finds the stamps file unusable, and the bets file says what is read.
- **What it cannot show.** A change's time is the stamp's own label and not the time the hardware changed. On tests 22 and 23 a stamp first returned during the run carried a time before the run's first read. The scorer reads a change by its own time, so a stamp first returned after the scan that carries a time before the scan cuts no span. That is the bets file's reading, and this rule does not change it. A stamp published after the last read is not seen.

## 6. The hand-back's files, and the format checks

**The raw results are saved first,** as fetched, and are not changed afterwards. Every hand-back file is written from them, once, by code.

| file | form of |
|---|---|
| `counts-t24-job1.json` to `-job4` | `counts-t22-job1.json` to `-job4` |
| `shots-t24-job1.npz` to `-job4`, with `shots-t24-job1-meta.json` to `-job4-meta` | the same of test 22 |
| `fits-t24-job2.json` | `fits-t22-job2.json`, under `jobs`, key `2` |
| `stamps-t24.json`, with `stamps-t24.csv` | `stamps-t22.json`, `stamps-t22.csv` |

The scan's per-shot arrays are fetched and hashed with the others. Nothing reads them.

**The scan's fit** is made by the package's `ramsey_xy_fit` at v0.11.0 from job 2's counts, through the code that analysed test 22's job 2. Start seeds 7302, 7303, 7305 and 7306; the bootstrap of 2,000 draws with seed 24304. As on test 22, the word for the date, the per-span weights, R0 and the note on the antiphase wait are left out.

**The order.** The per-shot arrays are fetched and their digests are recorded in a hashes-before-analysis file. Then the stamps file is written and the scan's fit is made, because the checks read both. Then the format checks. No other reading of the data is made before the checks pass.

**The format checks,** recorded in `format-check-t24.md`:

1. every JSON file of the table parses with a parser that refuses a key given twice in one object;
2. every monitor arrays file holds exactly the names `p000` to `p299`, none twice;
3. in every counts file the spans' numbers are the whole numbers 0, 1, 2 and on, written as whole numbers, each used once;
4. every span's `duration_s` agrees with its stop less its start to within one microsecond;
5. every monitor label's `scheduled_wait_us` is within one millionth of a microsecond of 5.6;
6. the seven fit values are finite numbers, and Δ0 and δ are within the 0.125 MHz that the two-line fit keeps them to;
7. the fits file's `job_id` under key `2` is job 2's, and the jobs' ids are all different;
8. the counts files and the fits file name ibm_fez and qubit 143; each monitor's meta file carries its counts file's `job_id`; each monitor's arrays file is tied to its meta file by name, and both by the hashes file; the stamps file's `source` names ibm_fez.

If job 1 gave no result, its files are left out of the checks.

**If a check fails,** no scorer is run. The runner stops and tells the author which check and which file. The file may be written again from the saved raw results only under a dated ruling that names the fault. No job is resubmitted for it.

## 7. Version 5's scorer

Run once, unchanged, after the format checks pass:

```
python3 score_sandhi_v5.py --src PACKAGE/src --stamps stamps-t24.json --out sandhi-v5-card-t24.json \
  --scan counts-t24-job2.json fits-t24-job2.json --scan-job 2 \
  --m1 counts-t24-job3.json shots-t24-job3.npz \
  --m2 counts-t24-job4.json shots-t24-job4.npz \
  --m0 counts-t24-job1.json shots-t24-job1.npz
```

The output file does not exist before the run. The report and the record label the card **SECOND RUN**. The label is written beside the card and not into it: the card is kept as the scorer wrote it. If job 1 gave no result, the last line is left out. The Python, numpy and scipy versions are recorded.

| it returns | exit code | what it is |
|---|---|---|
| a card with a word for each bet and for section 4 | 0 | The reading of the run, in the bets file's words. |
| INPUT REFUSED | 2 | A fault of the hand-back. No reading. Treated as a failed format check. |
| SCORER ERROR | 3 | A fault of the scorer. No reading. Reported as it is. The scorer is not edited. |
| anything else, or no card | | No reading. Reported as it is. |

The card is the record of version 5's readings. The report copies its numbers from the card and computes none of them a second way. A second run by the runner happens only under a dated ruling. The desk's recount is the desk's own run on copies of the same files; where the two cards differ the recount says so, and neither is changed.

## 8. If Y cannot be read

Version 5 reads high and low in Y and nowhere else. If the two lines lie too close together in Y at 5.6 µs, its bets cannot be read. **This is the run's main risk, and it is not small.** This rule changes nothing to avoid it. It says what follows.

**What the record shows.** The scan's two lines at 5.6 µs, from each date's own two-line fit:

| scan | direction of the line at Δ0 minus δ | apart in Y | 0.55 or more |
|---|---|---|---|
| 16 October | -175.7° | 0.077 | no |
| 17 October | 60.9° | 0.831 | yes |
| 19 October | 66.5° | 0.879 | yes |
| 17 November | 75.7° | 0.896 | yes |
| 17 December | 47.8° | 0.704 | yes |

On one of five dates Y could not have been read. On the other four the line at Δ0 minus δ was the high line. Five dates give no odds for a sixth.

**How much room is left.** The desk turned test 22's own states by a fixed angle, made up twenty runs at each angle, and gave them to version 5's scorer (`t24_turned_runs.py`, `t24-turned-table.json`). Lengths, weights and duties were held at test 22's. Everything in them is synthetic, and they say nothing of how likely a turn is.

| turn from 17 December | what the scorer returned |
|---|---|
| up by 100° to 160° | every bet NOT READ |
| up by 90° | about five spans read, every bet read |
| up by 10° to 80° | all six spans read, every bet read |
| none | five spans read, every bet read; the duty bet COUNTS AGAINST in 1 of 20 |
| down by 2° or 4° | four spans read, the fewest that will do, every bet read |
| down by 6° | every bet NOT READ in 19 of 20 |
| down by 8° to 80° | every bet NOT READ |
| down by 100°, or 180° | the lines have changed places in Y: direction HOLDS; duty and the gap COUNT AGAINST |

A turn like the last one, down by 28° again, leaves the lines 0.32 apart, and nothing is read. The room ends on both sides: a turn up by 100° leaves nothing to read either.

With no turn, one of the twenty made-up runs counted against the duty bet, though its duties were test 22's own. The made-up runs switch state with a correlation time of eight sweeps, and that number is made up too.

**What the scorer does, by the bets file, and what this rule adds.**

1. **The scan's lines are less than 0.55 apart in Y.** Direction, the gap and section 4 are NOT READ. The duty bet is read if four spans of M1 and M2 pass their own gate, and is otherwise NOT READ.
2. **The lines are 0.55 or more apart, but fewer than four spans pass the gate.** All three bets and section 4 are NOT READ.
3. **Fewer than six pass, but four or more.** The duty bet is read on those that pass. Direction and the gap are read on those of them that are set against the scan, and need four of those, by the bets file's section 6. The report lists each span that was not read, with its duty and its separation.
4. **The lines have changed places in Y,** so that the line at Δ0 plus δ is the high one. The bets define the high state by Y, so "duty in the high state" is then the share of the other state. The bets are read as written, and a word of COUNTS AGAINST stands. The report says beside it which fitted line was the high line on this date and on the four earlier dates. That changes no word and excuses none.

**In every one of these cases:**

- NOT READ counts neither for nor against version 5. It is not a success, and the report does not present it as one.
- The run is not repeated under this rule, no bet is read in X or at another wait, and no threshold is moved.
- The report gives the scan's separation in Y and each span's, whatever the words.
- The scan's own verdict (section 9) and version 4.1's carried outcomes (below) do not depend on version 5's gate, and are reported.
- Whether the quadrature is changed afterwards is the author's decision. It would be a version 6, with its own bets hashed before its own run. This run's data would be material it is built from and could not score it.

## 9. Version 4.1's scorer for the carried outcomes, and the scan

**Version 4.1's scorer** is run once, unchanged, on jobs 3 and 4 as D1's two monitor jobs, with keys `job3` and `job4`, by the command test 22 used. No shuffled job is supplied.

- **Before it runs:** every file in its folder is checked against `FORECAST-SHA256SUMS`, and the predictions against their posted digests (`5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f` for the `.md` and `a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54` for the `.json`).
- **If its compiled library does not load,** it is rebuilt from its hashed source, with the compiler, the command and the new digest recorded. Any other failure is reported, not repaired.
- **Its quadrature.** It chooses X or Y for itself from each job's phase. So it can read a job that version 5 cannot. The report gives the quadrature it used, from each job's `series`, `quadrature_of_record`. On test 22 it was Y in every span.
- The scorecard is written as `scorecard-v41-t24.json` and labelled **VERSION 4.1'S SCORER, FOR VERSION 5'S CARRIED OUTCOMES, SECOND RUN.**

| carried outcome | where in the scorecard | counts against version 5 when |
|---|---|---|
| the correlation family | the `families` entry named `correlation` | its `counts_against` is true |
| every monitor span SHARED | `sharing_spans_counting_against` | the list is not empty |
| the dwell description | `more_than_one_monitor_dwell_failure` | it is true |
| a CHANGE boundary | the rows of `boundary_CHANGE_against_low_probability` in the scenario named `actual` | any row's `counts_against` is true |
| the difference of the two jobs' mean duties | the `families` entry named `job_mean_duty_difference` | never: reported against its interval |
| the counts of the boundary words, any likelihood rejection, the preference for the returned order | as the scorecard gives them | never: reported |

- **The words.** Each of the first four rows gets COUNTS AGAINST, DOES NOT COUNT AGAINST or NOT READ. The last two get REPORTED.
- **NOT READ is settled first:** the outcome's place in the scorecard is missing; or its status there is not `scored` where it carries one; or, for the dwell description, `monitor_dwell_tests_complete` is not true. For the CHANGE boundary, a row whose status is not `scored` is left out, and the outcome is NOT READ only if no row is scored. Otherwise, where the condition is not met, the word is DOES NOT COUNT AGAINST.
- **The scorecard's `duty` and `emissions` families are not version 5's.** They are reported under the label "version 4.1's words, not version 5's".

**The scan.** Test 7's analysis and verdict table on job 2, as test 22's job 2 was analysed. The verdict is the package's word. δ, b and their intervals are set beside those of the five earlier scans. Differences are reported and not reconciled. This test adds no word of its own to the scan.

## 10. The two scorecards, side by side

The report carries one table with a column for test 22 and a column for this run, headed SECOND RUN. Test 22's column is copied from its card and scorecard as section 2 fixes them.

| reading | test 22, 17 December 2026 |
|---|---|
| direction | HOLDS: 10 comparisons, 0 outside, largest 3.870°, mean signed -1.643° |
| duty | HOLDS: 5 spans read, 0 outside, mean 0.3284 |
| the gap | HOLDS: w 0.5375, d 0.3284, G 0.2091 |
| section 4 | NEAR THE MONITORS: Z 0.343 |
| the scan's lines apart in Y; spans of M1 and M2 read | 0.704; 5 of 6 |
| the four carried outcomes with a word | DOES NOT COUNT AGAINST, all four |

- **They are not pooled.** No mean, count, interval or odds is computed across the two runs. No comparison, span or duty of one is added to the other's.
- **No word is given for the pair.** The report may say what each run returned. It does not say that version 5 has passed, been confirmed or failed.
- **Neither changes the other.** A bet that counts against version 5 here does so whatever test 22 returned, and test 22's card stands as published.
- **Agreement is not calibration.** Two runs put no risk on bounds that were chosen on the dates they were drawn from.
- A difference between the columns is reported and not reconciled.

## 11. The choices the runner makes, and no others

1. The polling interval inside the limits of section 5.
2. Whether the per-shot arrays are fetched with each result or after job 4, provided no job waits on a fetch it does not need.
3. Whether a job's circuits are rebuilt at submission. If they are, the structural checks and the clock check are repeated.
4. The names of its scripts, and the layout of its report.
5. The Python environment, with every version recorded.

**Anything not on this list is fixed by this rule.** If a choice arises that is not listed: before job 1 is submitted, the runner stops and asks; after it, the jobs go on as section 3 says, and the runner stops before any reading of the data and asks.

## 12. What the words mean, fixed now

- **HOLDS** means the run did not count against that bet by its rule. It does not show the bet is right.
- **COUNTS AGAINST** counts against version 5 for this run. The report does not explain it away and names no cause.
- **NOT READ** counts neither for nor against. The report gives the scorer's reason.
- **The section 4 words** describe closeness and nothing more.
- **DOES NOT COUNT AGAINST** does not show a carried outcome right.
- **INPUT REFUSED and SCORER ERROR** are not readings of the run.
- Nothing in the report is adopted by its writing. The bets, the scorers and this rule are not changed after the data, whatever they show.

## 13. The rehearsal, before the go

It uses no hardware. It checks the code and the files' form and scores nothing.

1. `python3 score_sandhi_v5.py --worked-cases --grid` ends with exit code 0.
2. **The fit.** Test 22's job 2 is fitted again from `counts-t22-job2.json` and `stamps-t22.csv`, with bootstrap seed 22304, through the code that will fit this run's job 2. Required: TWO FIXED FREQUENCIES, and each of the seven P values within one part in 100,000 of `fits-t22-job2.json`.
3. **Version 5's scorer on test 22's hand-back,** by section 7's command with test 22's files. Required: HOLDS, HOLDS, HOLDS and NEAR THE MONITORS, and every other field equal to `sandhi-v5-card-t22.json` when numbers are rounded to six decimal places, the versions aside.
4. **The format checks** on test 22's files. All must pass.
5. **The stamps writer** on `stamps-t22.csv` and the run's walk of test 22, if its record is at hand. Required: the window times and `changes_utc` of `stamps-t22.json`. If the walk's record is not at hand, the reads alone.
6. **The made-up turned run.** `python3 -B t24_turned_runs.py make --t22 T22_HANDBACK --v5 V5_FOLDER --turn -28 --seed 24328 --out NEW_FOLDER`, then version 5's scorer on the folder it writes. Required: exit code 0; direction, duty, the gap and section 4 all NOT READ; the scan's lines 0.323 apart in Y; no span read. This shows that a run with Y unreadable ends in a card and not in an error.
7. **Version 4.1's scorer:** its files are checked against `FORECAST-SHA256SUMS`. It is not run.

If any item is not met, there is no go. The runner reports what differed and the author rules.

## 14. The reporting

The hand-back:

- `report-t24.md`: the stamps, estimates and decisions without allowance figures; the scan's fits and verdict; the spans; the card's words and numbers; section 8's separations and high line; the carried outcomes; section 10's table; the rulings this rule needed after its hash, every numbered one counted;
- `sandhi-v5-card-t24.json` and `scorecard-v41-t24.json`;
- the files of section 6, with `format-check-t24.md`;
- the per-shot arrays and their hashes-before-analysis file (not published);
- `hash-check-t24.md`, with section 2's comparisons and the rule's own;
- the rehearsal's outputs, those of item 6 labelled SYNTHETIC;
- the scripts as run;
- `SHA256SUMS`.

Job names and tags carry the test number only. The instance's saved name and every allowance figure stay in the private record.

**Publication.** The rule and the run's record are published whatever the result, NOT READ included.

## 15. Who made what

- **Drafted** by the desk. **Approved** by the author, by posting this file's digest. **Run** by a hardware runner that is not the desk's session. **Recounted** by the desk from the hand-back.
- **Mantri's expectations are sealed** in a separate project before the go. Neither the desk nor the runner reads a file with SEALED in its name.
- **Mantri read the draft once,** on 1 January 2027, against the rule checklist, and put its six fixes into this text at the author's instruction, with two more that the desk found on reading them. Mantri drafted test 22's rule and the bets, so its independence is limited. **No outside reader has read this rule.** The bets and version 5's scorer were read four times by one before issue 84.
- **What the desk did before the hash,** on 1 January 2027: checked section 2's digests; ran version 5's scorer on test 22's files and got its card back in every field; refitted test 22's scan and got its seven values and the interval of b back; ran the format checks on test 22's files; made the turned runs of section 8; and ran both scorers on the made-up run of section 13, item 6, where version 4.1's scorer also ended in a scorecard, reading X.
- **The desk's count of this rule's faults** will be the rulings it needs after its hash. Tests 19 to 23 needed five, four, four, eight and ten, by the runners' counts.
