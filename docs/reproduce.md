# Rerunning the wait on hardware

This page says how to rerun the hardware runs with the repository's own code, which commit built each, and why a rerun is a new measurement. It is for readers with provider access who want to run a design again. If it is too deep, read [Reproducing the numbers](../README.md#reproducing-the-numbers) in the README first, which needs no hardware.

The short version is in the [README](../README.md#install-and-try-it). This page says how to rerun [finding 13](findings.md#finding-13)'s Part B and how to run the wait test on a chain you choose, with code the repository owns (`manacitra.wait`, Amendment A18), and what such a rerun is. The wait test ran on hardware in [finding 14](findings.md#finding-14), on five chains of ibm_fez on 11 October 2026, built by this code at `f28642a`. [Finding 15](findings.md#finding-15) ran it again on the same five chains on 13 October 2026, built by this code at `a55354d` (v0.5.0). [Finding 16](findings.md#finding-16)'s neighbour test built its wait tests by this code at `a55354d` and its Ramseys from them, by the transformations kept in its data record; `manacitra.wait.build_wait_ramsey` builds its active-neighbour Ramsey, R1, the same way. [Finding 17](findings.md#finding-17) added a known phase, with circuits built the same way at `a55354d`; the `phase` argument of `build_wait_test` and `build_wait_ramsey` builds them. [Finding 18](findings.md#finding-18) swept that phase all the way round, with circuits built the same way at `a55354d`. [Finding 19](findings.md#finding-19) ran the revised check on four chains drawn at build, with circuits built the same way at `a55354d`. [Finding 20](findings.md#finding-20) ran it on ibm_kingston, on four chains drawn at build, and [finding 21](findings.md#finding-21) ran it again on ibm_fez, on the six chains of findings 16 to 19, each with its circuits built by this code at `e45f15d`, the head of pull request 34, unedited: `build_wait_test` and `build_wait_ramsey`, with its default and with `neighbours="idle"`. Both runs analysed their counts with finding 19's analysis, unchanged, and `tests/_reuse_runs.py` recomputes them the same way (`k55_kingston` and `k54_day_two`). [Finding 22](findings.md#finding-22) swept the phase on finding 20's three chains, [finding 23](findings.md#finding-23) ran the check at the peak phase on four chains drawn at build, [finding 24](findings.md#finding-24) compared the peak phase with +90° on finding 20's chains, [finding 25](findings.md#finding-25) ran the check at the peak phase on a second calibration day, all four on ibm_kingston; on ibm_fez, Kickoff 60 stopped at its draw, [finding 26](findings.md#finding-26) measured the readout of sixteen qubits, and [finding 27](findings.md#finding-27) surveyed every qubit's readout and ran the check at the peak phase on chains drawn on the survey. All seven built their code at `e45f15d`, unedited: the sweep and the check by `build_wait_ramsey` and `build_wait_test`, and finding 26's readout circuits and finding 27's survey outside the package, translated by its `to_backend`. `tests/_reuse_runs.py` recomputes the six that ran (`k56_phase_sweep`, `k57_peak_check`, `k58_placement`, `k59_peak_check_day_two`, `k61_readout`, `k62_peak_check_fez`). The package's `phase_sweep`, `peak_check` and `readout_survey`, written after the runs, build the same circuits ([the method](method.md#the-check-at-the-peak-phase); `tests/test_wait.py`). [Finding 28](findings.md#finding-28) measured qubit 143's Ramsey at every wait from 0 to 63 µs in two quadratures (test 7, on ibm_fez), with its circuits built unedited at `b782d00`, the commit of v0.7.0: Part B's Ramsey by `part_b_circuit`, with an S† inserted for the Y quadrature, translated by `to_backend`. The package's `ramsey_xy`, written after the run, builds the same circuits, and `tests/_reuse_runs.py` recomputes the run from its counts with `ramsey_xy_fit` and `copies_check` (`t7_ramsey_xy`, `t7_readings`). The weight per execution span and the copies check split by span are recomputed from `data/ibm_fez/spans-t7.json` and the archived counts by `t7_spans` and `t7_span_readings`, and `pytest tests/test_reproduction.py -k "spans and 7"` compares them with `data/ibm_fez/t7-span-readings.json`. The run's own analysis is kept in its record; in its hand-back it was reproduced with `MANACITRA_REPO=<checkout at 9b260fb> PYTHONPATH=<that checkout>/src python -B analyse_t7.py --counts results-t7-counts.json --stamps stamps-t7.csv`, then `python -B reading_t7.py`. The desk power check that preceded its rule reruns from a copy of `data/desk/` with `MANACITRA_REPO=/path/to/clone-at-9b260fb python power_t7v51.py fitcheck`, then `time` and `grid` ([its README](../data/desk/t7-power-check/README.md)). [Finding 29](findings.md#finding-29)'s four tests (tests 8 to 11, on ibm_kingston and ibm_fez) built their circuits unedited at `b782d00`, the commit of v0.7.0, by `part_b_circuit` and `to_backend`, and tests 8 and 9 fitted them by `ramsey_xy_fit` at `b7313bb`; test 11's job 1 was analysed by this repository's code at the v0.8.0 release, `09bdebd`. The package's `ramsey_monitor`, `monitor_phase` and `monitor_weight`, written after the runs, build and read the monitor as tests 10 and 11 did, and `tests/_reuse_runs.py` recomputes test 10's verdicts, test 11's three jobs, test 9's job 1 on 43 and 134 and the kingston spans from their counts and span records (`t10_monitor`, `t11_job1`, `t11_monitor`, `t9_job1_43_134`, `kingston_spans`), compared, with test 7's spans, by `pytest tests/test_reproduction.py -k "monitor or 134 or spans"`. In their hand-backs the runs' analyses were reproduced with `python -B analyse_t8.py --counts results-t8-job1-counts.json --survey survey-t8.json --snapshot SNAPSHOT.json` (test 9's job 1 by `analyse1_t9.py` the same way, its scan by `python -B analyse2_t9.py --counts results-t9-job2-counts.json --survey survey-t9.json`), `python -B analyse_t10.py --counts1 F1 --counts2 F2 --counts3 F3 --survey SV --sets SETS` and `python -B analyse_t11.py --dir DIR`, each script kept in its record. Tests 12 and 14 built their circuits at the v0.8.0 release, `09bdebd`, installed unedited, by `part_b_circuit` and `to_backend`, and analysed their counts by `monitor_t12.py` and `monitor_t14.py`, kept in their records with test 10's `phase_t10.py`; they are not recomputed here. Tests 13 and 15 read per-shot arrays that are not published: their reads (`read_t13.py`, `read_t15.py`, kept in their records) rerun only from those arrays, which each record names by its SHA-256. The desk model Sandhi reruns from its run's folder with its input copy beside it, by the commands its README lists in order, from `python3 scripts/check_input.py` to `python3 scripts/validate_output.py` ([its folder](../data/desk/sandhi/README.md)). [Finding 30](findings.md#finding-30)'s day 3 ran test 11's rule unchanged on 19 October 2026, its circuits built unedited at `b782d00`, the commit of v0.7.0, and its job 1 analysed by this repository's code at the v0.8.0 release, `09bdebd`, as day 2's was; test 17 built its short monitors with the v0.8.0 release (`09bdebd`) and its long monitor with the v0.7.0 release (`b782d00`), both installed unedited, whose circuits have identical digests. `tests/_reuse_runs.py` recomputes day 3's three jobs as it recomputes day 2's (`t11_job1`, `t11_monitor`), and tests 16's and 17's spans, boundaries, jobs and middle test through the package from the sweep means their reads published (`t16_day3_read`, `t17_read`), compared by `pytest tests/test_reproduction.py -k "third or 16 or 17"`. The reads themselves (`read_t16.py` and `read_t17.py`, kept in their records, each importing test 15's `read_t15.py` unchanged) rerun only from the per-shot arrays, which each record names by its SHA-256 and which are not published; given test 17's arrays in a folder named by `MANACITRA_SHOTS`, `pytest tests/test_wait.py -k long_job` reproduces its long job's read with the package. In their hand-backs the analyses were reproduced with `python -B analyse_t11_day3.py --dir DIR`, `python -I -B read_t16.py`, `python -B analyse_t17.py --dir DIR`, `python -I -B read_t17.py` and `python -I -B desk_t17.py --sets 2000`, each script kept in its record. The desk model Sandhi's version 4.1 scored test 17's long job by `python -I -B score_model_01_v4_1.py --job B1,shots-t17-B1.npz,shots-t17-B1-meta.json,counts-t17-B1.json --predictions predictions-model-01-v4.1.json --out scorecard-t17.json`, run once from test 17's hand-back with the scorer's folder beside it, its library compiled from its hashed C source ([its folder](../data/desk/sandhi/README.md)). The archived numbers are reproduced from the archived counts, with no hardware ([Reproducing the numbers](../README.md#reproducing-the-numbers)).

## What a rerun is

A rerun is a new measurement, not a check of the archived one. The chip it runs on is the chip of that day and that calibration: a qubit's wait loss can change between calibrations, and in finding 13 it did. Qubit 144's loss over a wait of about 3.4 µs in superposition went from 0.15 under IBM's 06:12 UTC calibration stamp (Kickoff 46) to 0.012 under the 09:56 UTC stamp (Kickoff 47), on the same morning, while 143's stayed. So a rerun that finds no loss on 143 does not undo finding 13, and one that finds it again does not extend it to another day: each says what that chip did when it ran.

A rerun gets its own brief, written before anything is sent, as [How the results were made](kickoffs.md) describes: the question, the circuits and how the qubits are chosen, the shots, the analysis, the verdict rule with every threshold, the time cap, and what goes in the hand-back. The tools here build and analyse the circuits; the brief is yours.

## What runs

One job, on the chain L1-M-L3 you name (three physical qubits, L1 and L3 each coupled to M by a CZ):

- **The wait test**, without and with XY4 refocusing, five copies of each in an order drawn from a seed, 10,000 shots each. [The method](method.md#the-wait-test) says what it measures.
- **Part B**, as in Kickoff 47: on each qubit of a group, a Ramsey circuit (H, a wait, H, measure) and an echo circuit (the same, with an X halfway through the wait), at waits of 0, 250, 500, 850, 1,000 and 2,000 dt; the qubits of a group are not neighbours and run in parallel, and every circuit runs twice, the second copy in reverse order, 4,000 shots each. The groups default to M alone and to the two end lines together. Built for Kickoff 47's groups and waits on ibm_fez, all 48 circuits, both copies, match a dated reconstruction of Kickoff 47's Part B instruction by instruction, and match the operation counts recorded from the circuits as sent. The reconstruction was made on 10 October 2026 by running the run's own builder again, and its [provenance record](../data/ibm_fez/k47-wait-part-b-reconstruction.json) carries the builder's Part B text, so it can be repeated. Whether the circuits are identical, instruction by instruction, to the ones actually submitted cannot be checked: those were not saved. `tests/test_wait.py` makes these checks.

With the defaults that is 58 circuits and 292,000 shots. The analysis gives the wait test's F without and with refocusing and the gain, and, on each qubit of Part B, the Ramsey and echo losses at the wait nearest 3.4 µs with their 90% intervals and Kickoff 47's kind of loss: NOT REPRODUCED, REFOCUSABLE, NOT REFOCUSABLE or MIXED. The rule's thresholds are parameters of `manacitra.wait.part_b_losses`, defaulting to Kickoff 47's.

## Running it

Install with the IBM and Aer extras, from a clone:

```bash
pip install -e ".[ibm,aer]"
```

A dry run on qiskit-ibm-runtime's offline snapshot of the processor, with no account; it prints M's waits, the circuits drawn, the shot count and the repository's time estimate:

```bash
python examples/04_wait_test.py --processor ibm_fez --chain 144-143-142 --offline
```

Without `--offline` the dry run reads the live backend through your saved IBM account, and still sends nothing. The snapshot's durations can differ from the live ones: M's waits are 786 dt in the snapshot, and in Kickoff 47 143's waits on the live backend were 836, 836 and 842 dt. On the live backend, M's waits are read from its target when the circuits are built. IBM gives its own time estimate only for a job that exists (Qiskit Runtime's `usage_estimation`), so a dry run cannot print it; a submission prints it after sending.

To rerun finding 13's Part B on Kickoff 47's qubits, name its groups; the job then carries the wait test on the chain too:

```bash
python examples/04_wait_test.py --processor ibm_fez --chain 144-143-142 --groups "143,131,124;142,144,125"
```

To send, add `--submit` and a usage cap in seconds, `--cap-s`. The job goes through the same submit-once guard as a map ([Before anything is sent to a provider](install.md#before-anything-is-sent-to-a-provider)): the usage is read, the cap is checked against the ledger's open reservations, and the job is recorded before it is sent; a second send of the same circuits is refused unless `--allow-resubmit` is given, and that is logged. The cap is the repository's check, not the provider's: `--cap-s` is checked against the repository's own estimate of the job's time and the reservations in a ledger that every process on the machine shares. The hard stop is the provider's own limit on your instance. The sampler's own dynamical decoupling and twirling are off, so every circuit runs with exactly the pulses it was built with. The handle is written to `wait-test-handle.json`. Then, once the job is done:

```bash
python examples/04_wait_test.py --fetch wait-test-handle.json
```

This writes the counts to `wait-test-counts.json` and analyses them. A saved counts file is analysed again, offline, with `--analyse wait-test-counts.json`.

Once a backend is created, Manacitra cleans account and instance identifiers, tokens and email addresses from the log records of the IBM and Open Quantum clients (with the IBM client's own libraries) and of `urllib3` and `requests`, and from a provider's error messages before they are stored or shown. If your own program uses those libraries for other services, their records are cleaned too. To keep identifiers out, an ordinary word that follows "instance", "account" or a similar word in a provider's error message may be replaced, and the original message is not kept.

## How the rule was tested offline

As Kickoff 36 tested the map's rule on a simulation with planted answers, `tests/test_wait.py` tests the wait rule on Qiskit Aer with an offset planted by a noise pass written here: every delay on M becomes the delay and an RZ of 2π f t. The circuits are built for a synthetic three-qubit target whose durations are round numbers; no vendor noise model and no device data enter. Fixed before the tests were run:

- **No offset.** Part B reads NOT REPRODUCED, and the wait test's F with and without refocusing differ by less than 0.05.
- **A steady 47 kHz on M.** Part B's Ramsey loss at 3.4 µs is within 0.03 of 0.229, the echo loss is below 0.02, and the verdict is REFOCUSABLE; the wait test's F is above 0.9 with refocusing and at least 0.3 lower without.
- **±47 kHz, the sign drawn per shot.** Part B again reads REFOCUSABLE: the rule does not separate a steady offset from one that switches, as finding 13 says.
- **Kickoff 47's archived counts.** The package's analysis gives the archived kind of loss on all six qubits.

Beside these, a control the rule must say no to: white dephasing on M, which no refocusing removes, reads NOT REFOCUSABLE, and refocusing does not raise the wait test's F. These are tests of the code and the rule on a simulation, not findings.

## The records of tests 18 to 21

Tests 18 to 21 (findings 31 to 33) were run under rules posted before them; their records are in `data/`, and their per-shot arrays are named there by SHA-256 and not published. Rerunning one on hardware is a new measurement on a new date, as above. What is published lets anyone recompute the numbers from the counts and the archived reads: `pytest tests/test_reproduction.py tests/test_field_inventory.py` runs the four cases below.

- **Test 18** (finding 31): `data/ibm_fez/t18-two-monitors.json`, with its rule, `t18-rule.md`, its rulings, hash check and desk checks beside it. The circuits were built at commit b782d00. The counts were read by test 12's `monitor_t12.py` and the per-shot arrays by test 15's `read_t15.py`, both unchanged; the case in `tests/_reproduce.py` is "Test 18, the per-shot read and the middle test".
- **Test 19, date 1** (finding 32): `data/ibm_fez/t19-readout-date1.json`, with `t19-rule.md`, its rulings, hash check and the withdrawn go's record beside it. The circuits were built by Kickoff 62's own `hw_62.py` (SHA-256 `c06bfd45f1d397be39f16f7d58a94ab86ae32f43c7a6b7eda02dcf3ec4f625ae`), imported unchanged by the date's script; the case is "Test 19, date 1 of the readout series".
- **Test 20** (finding 31): `data/ibm_fez/t20-fifth-date.json`, with `t20-rule.md`, its rulings, hash check, the shuffled job's record and the desk check's rerun beside it. The circuits were built at commit b782d00; job 1 was read by test 7's analysis at the v0.8.0 release (commit 09bdebd), and the monitors as test 18's were; the case is "Test 20, qubit 143 on a fifth date".
- **Test 21** (finding 33): `data/ibm_kingston/t21-two-qubits.json`, with `t21-rule.md`, its rulings, hash check and desk check beside it. The circuits were built at commit b782d00; job 1 was read by test 9's analysis at commit b7313bb, and the monitors by the package's own functions at v0.10.0 (commit dd9727a); the case is "Test 21, job 1 on qubits 11 and 95". No scorer ran.

**The scorer's command lines,** as tests 18 and 20's reports give them, with the scorer and its bets named by their file names alone, as for test 17 above. Each ran once, with its defaults, from the run's hand-back with the scorer's folder beside it; that folder holds the files of `data/desk/sandhi/v4.1/`, as its `FORECAST-SHA256SUMS` lists them. The per-shot arrays it read are not published; the scorecards it wrote are in `data/desk/sandhi/v4.1/`.

Test 18 (D1):

```bash
python -I -B score_model_01_v4_1.py \
  --job job1,shots-t18-job1.npz,shots-t18-job1-meta.json,counts-t18-job1.json \
  --job job2,shots-t18-job2.npz,shots-t18-job2-meta.json,counts-t18-job2.json \
  --predictions predictions-model-01-v4.1.json --out scorecard-t18.json
```

Test 20 (D1, SECOND RUN):

```bash
python -I -B score_model_01_v4_1.py \
  --job job2,shots-t20-job2.npz,shots-t20-job2-meta.json,counts-t20-job2.json \
  --job job3,shots-t20-job3.npz,shots-t20-job3-meta.json,counts-t20-job3.json \
  --shuffled job1,shots-t20-job1.npz,shots-t20-job1-meta.json,counts-t20-job1.json \
  --shuffled-fits job1,fits-t20-job1.json \
  --predictions predictions-model-01-v4.1.json --out scorecard-t20.json
```

## The record of test 22

Test 22 (finding 34) was run under a rule posted before it, scored against Sandhi version 5's bets, which were posted before the rule. Its record is `data/ibm_fez/t22-sixth-date.json`, with its rule, `t22-rule.md`, its rulings, the report before the go, the hash check and the format check beside it; its per-shot arrays are named there by SHA-256 and not published. Rerunning it on hardware is a new measurement on a new date, as above. The circuits were built at commit b782d00 (v0.7.0); the scan, job 2, was read by test 7's analysis at the v0.11.0 release (commit 938cb4a), as test 20's job 1 was, with the seeds the record gives; the case in `tests/_reproduce.py` is "Test 22, qubit 143's scan on its sixth date".

**Version 5's scorer,** by the rule's command (its section 7), from a folder holding `score_sandhi_v5.py` and the run's files, with `PACKAGE` a checkout of the repository at v0.11.0. The counts files, the fits file and the stamps file are in the record (`tests/_reuse_runs.py`'s `t22_scorer_inputs` writes them back under these names); the three monitors' per-shot arrays are not published. It wrote `data/desk/sandhi/v5/sandhi-v5-card-t22.json`.

```bash
python3 score_sandhi_v5.py --src PACKAGE/src --stamps stamps-t22.json --out sandhi-v5-card-t22.json \
  --scan counts-t22-job2.json fits-t22-job2.json --scan-job 2 \
  --m1 counts-t22-job3.json shots-t22-job3.npz \
  --m2 counts-t22-job4.json shots-t22-job4.npz \
  --m0 counts-t22-job1.json shots-t22-job1.npz
```

`python3 score_sandhi_v5.py --worked-cases` runs the scorer's worked cases without the arrays. With the arrays in a folder named by `MANACITRA_SHOTS`, `pytest tests/test_sandhi.py` runs the command above on the inputs written back from the record and compares the card with the published one.

**Version 4.1's scorer, for the carried outcomes,** as test 22's report gives the command, with the scorer and its bets named by their file names alone, as above. It wrote `data/desk/sandhi/v4.1/scorecard-v41-t22.json`.

```bash
python -I -B score_model_01_v4_1.py \
  --job job3,shots-t22-job3.npz,shots-t22-job3-meta.json,counts-t22-job3.json \
  --job job4,shots-t22-job4.npz,shots-t22-job4-meta.json,counts-t22-job4.json \
  --predictions predictions-model-01-v4.1.json --out scorecard-v41-t22.json
```

## The record of test 23

Test 23 (finding 35) was run under a rule posted before it, with its analysis script fixed by digest in the same issue (issue 86). Its record is `data/ibm_fez/t23-asymmetry-and-hadamard.json`, with its rule, `t23-rule.md`, the script, `analyse_t23.py`, its rulings, the report before the go, the hash check and the desk check beside it; the made-up job of its rehearsal and the card fixed for it are in `data/desk/t23/`. Its raw results are named in the record by SHA-256 and not published. Rerunning it on hardware is a new measurement on a new date, as above.

**The analysis,** by the rule's command (its section 6), once for each job, from a folder holding `analyse_t23.py` and the job's counts file. The record holds each counts file in `counts_files` (with its SHA-256), and `json.dumps(content, indent=1)` writes it back byte for byte. It wrote the two cards in the record's `archived/cards`.

```bash
python3 analyse_t23.py counts-t23-jobA.json card-t23-jobA.json
python3 analyse_t23.py counts-t23-jobB.json card-t23-jobB.json
```

`pytest tests/test_t23.py` writes the two counts files back from the record, runs the script on each and on the made-up job, and compares each card with its published one, the versions aside; `pytest tests/test_reproduction.py -k asymmetry` compares every field of the two cards with the record's.

Back to the [README](../README.md).

## The record of test 24

Test 24 (finding 36) was run under a rule posted before it (issue 92), the SECOND RUN of design D5, scored against the same bets as test 22. Its record is `data/ibm_fez/t24-seventh-date.json`, with its rule, `t24-rule.md`, its rulings, the report before the go, the hash check and the format check beside it; its per-shot arrays are named there by SHA-256 and not published. Rerunning it on hardware is a new measurement on a new date, as above. The circuits were built at commit b782d00 (v0.7.0); the scan, job 2, was read by test 7's analysis at the v0.11.0 release (commit 938cb4a), with the seeds the record gives; the case in `tests/_reproduce.py` is "Test 24, qubit 143's scan on its seventh date". The scans of tests 22 and 24 by execution span, a reading after the data, are the case "Tests 22 and 24, the scans by execution span" (`a32_span_readings` in `tests/_reuse_runs.py`).

**Version 5's scorer,** by the rule's command (its section 7), as for test 22. It wrote `data/desk/sandhi/v5/sandhi-v5-card-t24.json`.

```bash
python3 score_sandhi_v5.py --src PACKAGE/src --stamps stamps-t24.json --out sandhi-v5-card-t24.json \
  --scan counts-t24-job2.json fits-t24-job2.json --scan-job 2 \
  --m1 counts-t24-job3.json shots-t24-job3.npz \
  --m2 counts-t24-job4.json shots-t24-job4.npz \
  --m0 counts-t24-job1.json shots-t24-job1.npz
```

With test 24's arrays in a folder named by `MANACITRA_SHOTS`, `pytest tests/test_sandhi.py` runs this command on the inputs written back from the record and compares the card with the published one.

**Version 4.1's scorer, for the carried outcomes,** by the command test 22 used. It wrote `data/desk/sandhi/v4.1/scorecard-v41-t24.json`.

```bash
python -I -B score_model_01_v4_1.py \
  --job job3,shots-t24-job3.npz,shots-t24-job3-meta.json,counts-t24-job3.json \
  --job job4,shots-t24-job4.npz,shots-t24-job4-meta.json,counts-t24-job4.json \
  --predictions predictions-model-01-v4.1.json --out scorecard-v41-t24.json
```
