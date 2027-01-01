# Manacitra, the long version

The long version, for readers who want the circuits, the three map rules with their thresholds, the backends and the guards in one place; the later tests' rules are fixed in their rule files and stated in the findings. If it is too deep, read the [README](../README.md) and then [the method in six pictures](method.md) first.

This page explains the circuit and why its gap is known, the three rules and their thresholds, the backends, the
safety guards, how to reproduce the README's measured statistics from `data/`, and how sealing and signing work. The
README is the short version; the findings in full are in [`findings.md`](findings.md), the method in six pictures in
[`method.md`](method.md), and how each run was made in [`kickoffs.md`](kickoffs.md).

![How the map works, in five steps, from ibm_fez's Kickoff 31 (27 pairs, 32,000 shots per variant per pair). 1: two near-identical circuits, the same three CZ gates with different single-qubit angles; an exact model puts P(11) at 0.962 without the offset and 1.000 with it. 2: three pairs against that ideal gap of 0.038: 106-107 moved 0.040 (k = 1.06), the median pair 133-134 moved 0.033 (k = 0.87), and 20-21 moved 0.008 (k = 0.22). 3: k for all 27 pairs as a strip of dots, with k = 1 marked. 4: the 27 pairs on the chip, shaded from k = 0.22 to 1.06. 5: the three checks, repeats (r = 0.87, needs at least 0.5), carries over (r = 0.82, needs at least 0.4, with p below 1 in 10,000, needs below 0.05) and not already in x (r = −0.18, needs |r| below 0.5; with x removed, r = 0.82, needs at least 0.3), leading to DIAGNOSTIC.](diagrams/map-explainer.svg)

The whole method in one picture, on ibm_fez's 27 pairs from Kickoff 31; the sections below take each step in turn.

## 1. The circuit, and why the gap is known

Two qubits have four basis states, 00, 01, 10 and 11. Treat them as the four corners (sites) of a square. The
Hamiltonian

    H = −(X₀ + X₁) − c·X₀X₁ + (a/2)(1 + Z₀Z₁)

moves amplitude along the square's sides (X₀ flips one qubit, X₁ the other), across its diagonal (X₀X₁ flips both,
with strength c), and puts an on-site potential a on the two sites 00 and 11. Start in 00 and evolve for

    t* = π / (2 √(1 + c²))

and almost everything arrives at 11. Read P(11), the share of shots that read 11.

| circuit | c | t* | P(11), no offset (a = 0) | P(11), offset | P(11), wrong sign | gap |
|---|---|---|---|---|---|---|
| A | 1/8 | 4π/√65 = 1.558666 | 0.962235 | 1.000000 (a = −1/2) | 0.855691 (a = +1/2) | 0.037765 |
| B | 1/4 | 2π/√17 = 1.523896 | 0.857963 | 1.000000 (a = −1) | 0.523441 (a = +1) | 0.142037 |

The values are computed exactly, by statevector, from the 4×4 matrix (`manacitra.circuits.ideal_table()`; every one
agrees with the table to better than 5·10⁻⁷). With the offset the transfer is perfect; without it, a little amplitude
is left behind. So the **gap**, the difference between the two outcomes, is known in advance: 0.037765 for A and
0.142037 for B.

Each variant is the exact two-qubit unitary exp(−iHt*), synthesised with **exactly three CZ gates** by Qiskit's
`TwoQubitBasisDecomposer` with the number of basis uses forced to three. Three CZ suffice for any two-qubit unitary,
so both variants of a circuit carry the same three entangling gates and differ only in single-qubit angles. Whatever
a pair does to the gap is therefore about how its gates carry a small, known difference. The code refuses any
transpiled circuit in which a pair carries anything other than three two-qubit gates, or in which any two-qubit gate
lies outside the pairs (`circuits.require_three_per_pair`).

**Why the circuits are pinned.** Qiskit's three-CZ synthesis is numerical, and its single-qubit layers differ from
one platform's linear algebra to another's; the unitary is the same, but an error after each CZ lands differently on
different layers, so the package ships every circuit it runs as an exact gate list (`pinned_circuits.json`, checked
by `tools/pin_circuits.py --check`). The pinned circuits come from the same code, Qiskit version and machine as the
published runs, but they cannot be shown gate-for-gate identical to the circuits sent in Kickoffs 31 to 33, whose
records keep transpile checks rather than the circuits themselves.

## 2. The kept share

For one pair,

    k = (P_off − P_no) / gap

with P_off and P_no the measured P(11) of the offset and no-offset variants. k = 1: the pair kept the whole
difference. k = 0: it kept none of it. k can exceed 1, or fall below 0, by noise or by an error that happens to push
the variants apart or together.

**The job.** All pairs run at once. Kickoff 34's 16-circuit order is the default (`circuits.ORDER_16`):

    A no, A off, B no, B off, B off, B no, A off, A no, A no, A off, B no, B off, B off, B no, A off, A no

Kickoff 31 used the same 16 and then the two wrong-sign variants (`ORDER_18`). At 8000 shots per circuit, each
variant has 32,000 shots per pair.

**The split halves**, fixed in advance: for A, positions 1, 2, 15, 16 against 7, 8, 9, 10; for B, positions 3, 4, 13,
14 against 5, 6, 11, 12. Each half takes one copy from each end of the order, so slow drift cancels from the
comparison.

**Shot noise.** The SD of k from counting alone is √(P_off(1 − P_off)/N_off + P_no(1 − P_no)/N_no) / gap
(`keptshare.shot_noise_sd`). On ibm_fez on 5 October 2026, at 32,000 shots per variant, it was 0.055 for k_A,
against a spread between pairs of 0.205.

## 3. The three rules

Each rule is a pure function in `manacitra.verdicts` that returns the verdict, the rule's name, every input it used,
and each condition as tested. The thresholds were fixed before the data they were first applied to, according to the author's dated records, which are not part of this release.

The later per-shot words (SHARED, NO CHANGE, BETWEEN, CHANGE, MIDDLE HIGH, NOT SEEN) are defined in `data/ibm_fez/t15-rule.md` and `data/ibm_fez/t17-rule.md`, and stated in findings 29 and 30.

The words of tests 19 to 21 (PUBLISHED ABOVE, MEASURED ABOVE and MIXED; CONFIRMED ON THE FIFTH DATE; NOT CONFIRMED ON A LATER DATE, TIMED, FASTER THAN THE CLOCK and DUTY NOT READ) are defined in `data/ibm_fez/t19-rule.md`, `data/ibm_fez/t20-rule.md` and `data/ibm_kingston/t21-rule.md`, and stated in findings 31 to 33.

The words of test 22 (HOLDS, COUNTS AGAINST and NOT READ for version 5's bets; NEAR THE MONITORS, NEAR THE SCAN, NEAR BOTH and NEAR NEITHER for the first monitor; DOES NOT COUNT AGAINST and REPORTED for the outcomes carried from version 4.1) are defined in `data/ibm_fez/t22-rule.md` and `data/desk/sandhi/v5/sandhi-v5-bets.md`, and stated in finding 34.

The words of test 23 (BETTER THAN A CONSTANT, WORSE THAN A CONSTANT, NOT SEPARATED FROM A CONSTANT and NOT READ, with ONE QUBIT DECIDES added where leaving one qubit out changes the word) are defined in `data/ibm_fez/t23-rule.md` and computed by `data/ibm_fez/analyse_t23.py`, and stated in finding 35.

Test 24 uses the words of test 22, with the same meanings; they are fixed again in `data/ibm_fez/t24-rule.md`, and stated in finding 36. SECOND RUN labels test 24's card and scorecard.

### The map rule (Kickoff 31)

The statistics, across pairs (Pearson r, with Spearman's ρ reported beside each):

- **r_split**: k_A from one half against k_A from the other. Does the map repeat within the job?
- **r_AB**: k_A against k_B, with a one-sided permutation p (10,000 shuffles, seeded). Does it carry over to a
  second circuit with a different gap and its own no-offset reference?
- **r_Ax**: k_A against the published score x (two-qubit error plus both readout errors).
- **r_AB·x**, the partial correlation: k_A and k_B each regressed on x, the residuals correlated. Does the transfer
  survive once the published score is removed?

The verdict, tested in this order:

| verdict | condition |
|---|---|
| NOISE | r_split < 0.3 |
| REDUNDANT | r_split ≥ 0.5, and either \|r_Ax\| ≥ 0.5, or r_AB ≥ 0.4 with r_AB·x < 0.15 |
| DIAGNOSTIC | r_split ≥ 0.5, r_AB ≥ 0.4 with p < 0.05, r_AB·x ≥ 0.3, and \|r_Ax\| < 0.5 |
| NOT SETTLED | anything else |

**When the provider publishes no per-pair figures** (Kickoff 34, Amendment A1), there is no x, and the verdict is
capped: NOISE as above; **MAP PRESENT** if r_split ≥ 0.5 and r_AB ≥ 0.4 with p < 0.05; NOT SETTLED otherwise. Pairs
whose mean P(11) for "A no" is below 0.5 are excluded first (a random outcome gives 0.25, so such a pair is not
working, and broken pairs would hand the correlations a trivial map); fewer than 20 working pairs gives NOT SETTLED.

What would discredit the map: NOISE (it does not repeat) or REDUNDANT (the published score already holds it).

### The payoff rule (Kickoff 33)

A map measured earlier (k_prior) chooses 8 pairs; the published score chooses another 8 (the 8 lowest x). Then every
pair runs 8 random two-qubit circuits, each three Haar-random unitaries with three CZ apiece (`workload.py`). A pair's
score W is the mean classical (Hellinger) fidelity, (Σ_s √(p_s q_s))², between the ideal and the measured
distribution.

- **G** = mean W of the map's 8 − mean W of the published 8, with a 90% bootstrap interval over the 8 circuits
  (10,000 resamples, seed 33).
- **The partial r(W, k_prior | x)**, with a one-sided permutation p on the residuals.

| verdict | condition |
|---|---|
| USEFUL | partial r ≥ 0.3 with p < 0.05, and G's 90% interval lies above 0 |
| NOT USEFUL | partial r < 0.15, or G's 90% interval lies entirely at or below 0 |
| NOT SETTLED | anything else |

Reported beside the verdict: the readout-corrected W_rc, the same correlations for the no-offset level L, and the
error ratio (1 − W of the map's pick) / (1 − W of the published pick), from which the README's "35.6% less error"
comes. What would discredit the map's use: NOT USEFUL.

### The persistence rule (Kickoff 35, with Amendment A1)

The map is measured on several days. Per day: k per pair; r_split between the first copies (positions 1 to 6) and
the second (7 to 12); the day's reliability by the Spearman-Brown formula, rel = 2·r_split/(1 + r_split). Across
days: r(k_a, k_b), and the **corrected r** = r / √(rel_a · rel_b), which removes the part of the day-to-day drop that
is only noise; and the **worst-decile overlap**, the share of the first day's worst tenth of pairs still in the last
day's worst tenth (round(0.1·n) pairs). A tie in k at the decile's edge goes to the earlier pair in the day's order,
as Kickoff 36's specification of the analysis says (Amendment A7: numpy's default sort left it to chance, and Kickoff
35's Day 3 had three pairs tied at ranks 18 to 20).

**Under Amendment A1** (the verdict Manacitra returns):

| verdict | condition |
|---|---|
| NOT SETTLED (too noisy) | fewer than two days have reliability ≥ 0.5 |
| FADES | the first two days that pass have corrected r < 0.5 |
| HOLDS | the earliest and latest days that pass have corrected r ≥ 0.7 and a worst-decile overlap ≥ 40% |
| PARTIAL | anything else |

**The original rule** is returned beside it (`original_rule`): FADES if corrected r(k₁, k₂) < 0.5; HOLDS if corrected
r(k₁, k₃) ≥ 0.7 and the worst-decile overlap from Day 1 to Day 3 ≥ 50%; PARTIAL otherwise; with two days, HOLDS or
FADES from r(k₁, k₂) alone. The original rule did not say what follows when a day's reliability is not positive and
its corrected r is undefined; here a condition on an undefined value is not met. Amendment A1 was written to close
that gap, after Kickoff 36's simulation found that a day's split-half r can fall below zero by chance at Kickoff 35's
shot count. In both forms FADES is tested before HOLDS, and a result meeting both is flagged.

**Pairs the vendor flags** (Amendment A7). The verdicts count every pair that runs, as the kickoffs fixed them. Beside
them, `persistence_analysis` returns a `flagged` block: the pairs the vendor flagged on any day as not measured or not
working (an IBM two-qubit error of exactly 1.0; a Braket CZ fidelity of exactly 0.5, `layout.vendor_flag`), the flag's
source, and, without those pairs, each day's reliability recomputed on the subset, the correlations and corrected
correlations of each pair of days, and the decile overlaps. `analyse_map` returns the same block with the verdict's
statistics (r_split, r_AB and its p, r_Ax, r_AB.x) without the flagged pairs. On ibm_fez (Kickoff 35) four edges carried
IBM's 1.0 on every day; three of them carried the most extreme k on the chip, at no-offset levels of 0.19 to 0.39
against a chip median of 0.89, where k is not a kept fraction. Without them the corrected r from Day 1 to Day 3 falls
from 0.89 to 0.74.

What would discredit the map's persistence: FADES.

## 4. Choosing pairs

- `layout.disjoint_pairs_by_score`: Kickoff 31's rule. Score every coupled pair by x, take the lowest, never use a
  qubit twice.
- `layout.disjoint_pairs_in_order`: Kickoff 34b's rule for a provider that publishes no score. Take edges in index
  order and accept a pair if neither qubit is taken.
- `layout.edge_rounds`: every coupled pair, split into the fewest rounds of disjoint pairs, so a whole chip can be
  mapped in a few circuits. A heavy-hex map has no qubit with more than three neighbours and no odd cycle, so three
  rounds suffice; on ibm_fez's 176 couplers the rounds hold 60, 59 and 57 pairs. The round count is computed and
  reported, never assumed; a plain greedy colouring is also available (`method="greedy"`).
- `layout.pick_pairs`: the n pairs with the highest values (or the lowest, for x).
- `layout.pick_by_kept_share` (Amendment A15): the n pairs whose kept share is closest to the ideal, |1 − k| smallest
  first, ties to the lower index, after the dead-pair filter (plain level at least 0.5).
- `manacitra pick --by kept-share` (the default) ranks a map's pairs by |1 − k|, closest to the ideal first, after the
  dead-pair filter; `--by kept-share-highest` by k, highest first, the rule as run in Kickoff 33. After the ranked list
  it prints how many usable pairs have k above 1.2 or below 0, and the three furthest from 1 with their k and plain
  level (Amendment A15). `--by level` ranks by the plain level, each pair's mean P(11) on circuit A without the
  offset; `--by x` by the published score. The kept share chose the better pairs
  on ibm_fez (Kickoff 33) and was not settled on ibm_kingston; the plain level chose better pairs on the
  Rigetti processor, on the same day and a day later (Kickoffs 40 and 41), where the kept share did not. On every payoff
  run both scores were scored against the published figures: on IBM the kept share was the primary test and the level
  a reference line; on Rigetti the reverse; no run has yet compared the two scores against each other under a rule
  fixed in advance.
- **Reading an archived file** (Amendment A8). `manacitra pick`, `verdict` and `report` read an archived map's counts
  by the bit reading its `meta.bit_reading` declares (`archive.p11_table`, one reader per reading) and refuse a file
  that declares none, or an unknown one, naming the field. They give that run's own analysis (`archive.map_view`): on
  every pair for IBM; on the working pairs, after the run's dead-pair filter, for Open Quantum; on the verdict set, the
  working pairs with a published figure, for Amazon Braket, whose published score comes from the figures file its
  `meta.figures_file` names. A record that is not a map run (a payoff, a scan, an isolation run) is refused.
- **What `verdict` and `report` print** (Amendment A11). Both begin with the run's context from its `meta`: the
  kickoff, the processor and the UTC time. Next come the bit reading and the pair set used (all pairs, or the working
  pairs after the dead-pair filter, with the count), then the verdict with every statistic the rule used. `report`
  prints that block byte for byte as `verdict` does, and then the table of each pair's k_A, k_B and published x; with
  `--figure` it also draws the chip map.
- **What `map` says first** (Amendment A11). On the simulator, its first line is `local simulation; nothing sent to a
  provider`. On a provider backend without `--submit`, it is `dry run; nothing sent; add --submit to submit`.
- `layout.published_score_braket`: x on Amazon Braket, (1 − CZ fidelity) + (1 − readout fidelity) of each qubit, from
  Braket's standardized device properties; a CZ fidelity of exactly 0.5 is the platform's placeholder, so x is None and
  the pair leaves the verdict set.
- The dead-pair filter uses the run's own levels (mean P(A no) below 0.5), never a list from an earlier day: on the
  Rigetti processor, dead pairs came and went between consecutive days (18-19 came back; 72-73 and 76-77 went).

## 5. The backends

Every backend offers `target()` (the coupling map, the native two-qubit gate, the per-pair and per-qubit figures
with their timestamps, or `None` where a provider publishes none), `estimate(job)`, `submit(job)` and `fetch(handle)`.
`fetch` returns counts in one form for every provider: per circuit, per pair, the four outcomes indexed s = a + 2b,
with a the bit of the pair's first qubit and b its second.

- **simulator** (always available). Each pair is simulated on its own as an exact two-qubit density matrix, with
  Qiskit Aer's density-matrix method if installed and numpy otherwise; the two agree to 10⁻¹⁵. Noise per pair:
  two-qubit depolarizing after each CZ; single-qubit depolarizing after each merged single-qubit layer; readout
  flips; and, as an option, a coherent Z over-rotation δ on both qubits after each CZ, the planted map of Kickoff 36.
  Noise-free, k_A moves by −4.01 per radian of δ (and k_B by −1.50), as Kickoff 36 found. Shots are drawn with numpy
  from one sub-seed per circuit position and pair, so runs reproduce.
- **ibm** (`[ibm]`): Qiskit Runtime's SamplerV2. See the guards below. `SnapshotService` runs a dry run on the
  offline snapshot that qiskit-ibm-runtime ships, with no account; it cannot submit.
- **openquantum** (`[openquantum]`, experimental): Rigetti processors through Open Quantum's Public plan, ported from
  Kickoff 34b. Programs are written on physical qubits in one fixed native template, so all variants share one gate
  sequence and differ only in rz angles. Two caveats: the platform's recompilation and qubit placement cannot be
  inspected on the Public plan, so the three-CZ check applies to the program as sent, not as run; and no calibration
  snapshot is returned, so there is no x and the map rule is capped. Tested only against recorded-shape responses.
  The extra is limited to the SDK versions every adapter call was checked against offline (openquantum-sdk 0.4.3,
  openquantum-sdk-qiskit 0.3.3; live responses are still untested), and the module stops at import, naming them, if
  the installed SDK lacks the two private methods it calls (`_wait_for_preparation`, `_resolve_organization_id`).
  On Open Quantum, a pair named in a program is not the physical pair: Kickoff 40 showed that the same named pairs,
  sent through a route that records placement, gave levels that do not match the Open Quantum programs' levels for
  the same named pairs; the reading is that the Open Quantum compiler placed them elsewhere, and that route records no
  placement. Use a map there only with the exact program that measured it, and read its pair names as labels. Placement cannot be pinned,
  because the platform's preprocessing breaks the provider's verbatim mode. In
  Kickoff 34b, pair levels held within a job (r = 0.93) but not between runs a few hours apart (r between 0.10 and
  0.23 on the shared pairs, computed after seeing the data).
- **Amazon Braket** (no adapter yet; Kickoff 02's work). Kickoffs 40 to 42 reached the same Rigetti processor
  through Amazon Braket, by their own runners; nothing in the package submits to Braket. What pins placement there:
  each program names its physical qubits (`$n`) inside one verbatim box. The device does not support Braket's rewiring
  flag, so placement came from the named qubits, and every compiled program Braket returned carries `PRAGMA
  INITIAL_REWIRING "NAIVE"` with a preserved block and each pair's gates on its named qubits. Those compiled programs
  are the placement records, archived in `data/rigetti_cepheus_1_108q/compiled/`, and `archive.compiled_record`
  reads one back: CZ per named pair, any gate or measurement off the names, the measured qubits. Each result carries
  `measured_qubits`, and character j of a counts key belongs to `measured_qubits[j]` (`archive.braket_outcomes`).
- **cirq_sim** (`[cirq]`, experimental): **a simulator only, not hardware access.** It loads the median calibration
  that Cirq ships for a Quantum Virtual Machine processor (willow_pink by default) and simulates each pair under
  either Kickoff 36's Pauli model built from those published figures or the QVM's own noise model. Under the same
  published Pauli noise it gives the same distributions as the simulator backend, to 10⁻¹².

## 6. The safety guards

- **Dry run by default.** On a provider backend, `manacitra map` sends nothing without `--submit`. The simulator runs
  at once, on your machine, and sends nothing.
- **The estimate first.** Before a send, the estimate is printed: on IBM, 0.3 ms per shot plus 5 s (the observed
  rate was about 0.28 ms); on Open Quantum, the platform's own quote in credits.
- **Submit once.** `backends/base.py` refuses a second send of the same job hash. `--allow-resubmit` (in Python,
  `allow_resubmit=True`) overrides that and is itself recorded, with the reason given (`--resubmit-reason`). The check
  and the reservation are one step: under an exclusive lock on a file beside the ledger (`fcntl.flock` on POSIX,
  `msvcrt.locking` on Windows, so it holds between processes as well as threads), the guard reads the ledger again,
  refuses a job already sent or reserved, does the budget accounting against every reservation, and writes and fsyncs
  the reservation and a "sending" record (job hash, provider, processor, UTC time). Only then is the lock released and
  the job sent, so two commands started together cannot both send one job, or both spend the last of one budget. A
  caller that cannot take the lock within 30 seconds is refused and sends nothing. A refusal before sending (a cap, a
  quote, a budget) is recorded as "refused", which is not a send. A reservation from a send that failed, or whose
  outcome is unknown, stays until a fetch settles it, and a second attempt needs the override. This holds for the
  library as well as the command line: a spending backend's public `submit()` is the guard, and its raw send is the
  private `_send()`. The simulators, which send nothing to a provider, keep a direct `submit()`. The ledger lives in
  `./.manacitra/ledger.jsonl` (or `$MANACITRA_LEDGER`) and holds no credentials.
- **The rule for every spending check** (Amendment A6). A check that depends on a shared quantity (an account
  balance, a run budget, a usage cap) is decided under the ledger's lock, against every open reservation in the ledger
  that draws on the same quantity. A check made before the lock, in a quote or in the provider reads just before
  sending, is only an early refusal; it is never the deciding one, because another process may reserve between it and
  the send. A reservation stays open until a fetch settles it, even when its charge may already show in a figure the
  provider reports: that can only refuse too much, never too little. A "settled" record settles only a reservation
  written before it, and the one whose send created the tasks it fetched, so a job sent again with the override is
  not taken as settled by the fetch of its earlier send. The rule holds between callers that share one ledger: runs
  that spend from one account or one usage window should use one ledger.
- **The IBM cap.** The usage is read from the runtime client before every submission (numbers and dates only; every
  identifier field is dropped). The provider's figure lags a submission, so a job is refused if the usage, plus the
  estimates of every open IBM reservation in the ledger, plus this job's estimate, exceeds the cap: 540 s of the Open
  plan's 600 s window by default. The estimate is reserved before sending, and a fetch that reports the job's charged
  time settles it. No usage read, no submission.
- **The Open Quantum tests.** Every task must be quoted at the expected credits, on the Public plan, within the
  budget, leaving the balance above the floor; a second wave is refused until the first has completed. The checks run
  again immediately before sending: the balance is read again; the quote must be younger than 10 minutes and every
  task still prepared at the expected price. Then, under the ledger's lock: the credits already committed in the ledger
  for the run (its budget scope, provider:processor:job name; settled charges and open reservations) plus this job
  must stay within the budget; and the balance read just before, less the credits of every open reservation on the
  same saved account (any run, any job name), less this job, must stay at or above the floor (Amendment A6). Any
  failure refuses the send and names the check; a floor refusal names the open reservations it counted. Between two
  waves, fetch the first before sending the second, or its credits count against the floor twice. A job's credits are
  reserved in the ledger before it is sent; after a failed send, which may have created tasks, the reservation stays
  until a fetch settles it. The ledger records the account as a hash of the saved account's local name, never the
  name or a provider identifier; reach one organization through one saved account name.
- **Three CZ per pair.** Every transpiled circuit is checked: exactly three two-qubit gates per pair, none outside the
  pairs, no swaps, the layout kept.
- **Credentials.** Only from each provider's own saved-account mechanism or environment variables. Nothing in this
  repository reads a credential file, and nothing prints, logs or stores a token, an account or instance identifier,
  a client ID or secret, or an email address.
- **The identifier scan.** `tools/scan_secrets.py` fails on credentials, identifiers, email addresses and home paths
  anywhere in the tree. It runs in CI and, once `git config core.hooksPath .githooks` is set, on every commit.

## 7. Reproducing the README's numbers

The dataset ships with the repository, not with the package. From a clone installed with `pip install -e .` it is
found by itself; with a plain install, point at a clone's `data/` with `MANACITRA_DATA` (or `manacitra --data`).
Without it, Manacitra stops and says how to get it, and the tests that need it are skipped with that reason.

```bash
pip install -e ".[dev]"
pytest tests/test_reproduction.py     # every field in tests/expected_fields.json, from the counts, to 1e-6 (*)
pytest tests/test_field_inventory.py  # every field of data/ listed once: compared, or excluded with a reason
pytest tests/test_readme_numbers.py   # the statistics, times, ranges and counts of the README and its pages
python tools/acceptance_table.py      # the table of archived against reproduced values
python examples/02_map_from_archive.py
python examples/03_pick_pairs.py
python docs/make_diagrams.py          # the twenty one diagrams, from data/
```

(*) Except the seeded resampling fields (Amendment A7, the author's ruling of 7 October 2026). numpy does not keep its
random streams the same across versions, and a multinomial draw can turn on the last bit of a probability, which
differs between platforms. So the intervals that also resample shots are compared at 10⁻³ (the largest difference seen
between platforms is 3.2·10⁻⁴), and Kickoff 42's bootstrap SDs are compared at 10⁻⁶ under numpy 2.5 or later, the runs'
version, and named as not compared under an older numpy. Every other field is compared at 10⁻⁶ everywhere.

Every statistic the runs measured, in the README and the pages it links to (`findings.md`, `method.md`, `kickoffs.md`,
`install.md`), is checked by a test; times, ranges and counts are taken from the data files and listed in
`tests/test_readme_numbers.py`. Times are rounded to the nearest minute, everywhere.

Where each README number comes from:

| README number | file in `data/` | how |
|---|---|---|
| gap 0.037765; ideal 0.962, 1.000 | (the model) | `circuits.ideal_table()` |
| pair [106, 107] k = 1.06; pair [20, 21] k = 0.22; 32,000 shots | `ibm_fez/k31-map.json` | `archive.map_from_record` |
| r_split 0.87 / 0.90, r_AB 0.82 / 0.89, r_Ax −0.18 / −0.05, DIAGNOSTIC | `ibm_*/k31-map.json` | `archive.map_from_record` |
| r = 0.68 against the run ten hours earlier | `ibm_fez/k29-settle.json`, `k31-map.json` | `archive.previous_k_for`, S4 |
| closed fraction 0.01 (−0.21, 0.21) and 0.03 (−0.09, 0.16) | `ibm_*/k32-isolation.json` | `archive.isolation_analysis` |
| 35.6% less error; G +0.0012 (+0.0004, +0.0021); USEFUL | `ibm_fez/k33-payoff.json` (prior map from `k32-isolation.json`) | `archive.payoff_from_record` |
| 16% less; G +0.0004 (+0.0001, +0.0008); partial 0.29, p 0.073; NOT SETTLED | `ibm_kingston/k33-payoff.json` | the same |
| NOISE without a planted map, DIAGNOSTIC with one | `simulated/k36-arm1.json`, `k36-arm2.json` | `archive.map_from_record` |
| Rigetti: 22 working pairs of 27; r_split 0.985, r_AB 0.971; MAP PRESENT; without 101-102, MAP PRESENT | `rigetti_cepheus_1_108q/main.json` | `archive.rigetti_map` |
| Rigetti, after the fact: 20 pairs, r_split 0.84, r_AB 0.79, MAP PRESENT | `rigetti_cepheus_1_108q/after-the-fact.json` | `archive.rigetti_map` |
| Rigetti: r = 0.93 between the waves; 0.10 to 0.23 across runs | `rigetti_cepheus_1_108q/main.json`, `screen.json` | `archive.rigetti_map` |
| Rigetti, Kickoff 37: r = 0.997 to 0.998 minutes apart, 0.97 and 0.76 across about 9 hours, 0.07 and −0.25 between the programs; PLACEMENT; 0.99 and 0.98 against Kickoff 34b; the five excluded pairs at 0.70 to 0.84 under the screen program | `rigetti_cepheus_1_108q/k37-placement.json` (with `main.json` and `screen.json` for the lines against Kickoff 34b) | `archive.placement_or_drift` |
| ibm_fez, Kickoff 35: r = 0.86 (corrected 0.89) Day 1 to Day 3; 9 of 18 worst; HOLDS under both rules; 0.74 without the four flagged edges; r = 0.99 for the published score, −0.07 to 0.07 against the map | `ibm_fez/k35-day1.json` to `k35-day3.json`, `k35-persistence.json` | `archive.full_chip_persistence` (`verdicts.persistence_analysis`) |
| Rigetti, Kickoff 38: r = 0.99 and −0.15; ACTIVITY | `rigetti_cepheus_1_108q/k38-activity.json` | `archive.footprint_or_activity` |
| Rigetti, Kickoff 40: d = 0.99, PINNED; r_split 0.97, r_AB 0.81, r_Ax 0.20, DIAGNOSTIC; the level's 31% less error; SD of k 1.1; r = −0.17 against Kickoff 34b; r = −0.18 and 0.24 against Kickoff 37 | `rigetti_cepheus_1_108q/k40-*.json` | `archive.braket_placement`, `braket_map`, `braket_payoff` |
| Rigetti, Kickoff 41: r = 0.85 (0.61 without the extremes), 0.80 for the level, HOLDS; 27% less error, G +0.0122 (+0.0077, +0.0168), USEFUL | `rigetti_cepheus_1_108q/k41-*.json` (with `k40-*.json`) | `archive.pinned_map_persistence`, `day_old_payoff` |
| Rigetti, Kickoff 42: the shape check; r = +0.24; pooled r 0.85, median 0.98; 0.72 and 0.90, HOLDS; the switch | `rigetti_cepheus_1_108q/k42-*.json` | `archive.offset_scan` |
| ibm_fez, Kickoff 43: G_reuse +0.2246 (+0.2227, +0.2267), USEFUL FOR REUSE; G without reuse +0.0182; the split by circuit; the original rule's chains through 33-34; the map NOT SETTLED | `ibm_fez/k43-map.json`, `k43-reuse.json`, `coupling-map.json` | `tests/_reuse_runs.py`: `k43_map`, `k43_placements`, `k43_reuse` |
| ibm_fez, Kickoffs 44 to 46: the collapsing and holding chains; D −0.034 (−0.039, −0.028), −0.042 corrected; D −0.018, +0.031 (+0.014 without 141), −0.003; 142's mid-circuit error | `ibm_fez/k44-reset.json`, `k45-collapse.json`, `k46-middle.json` | `tests/_reuse_runs.py`: `k44_probe`, `k45_collapse`, `k46_middle` |
| ibm_fez, Kickoff 47: F 0.071 and 0.843 on chain A, the gains; Ramsey loss 0.223, echo loss 0.015, REFOCUSABLE; the fit, 46.7 ± 2.7 kHz | `ibm_fez/k47-wait.json` (with `k43-reuse.json` for XOR_5's ideal) | `tests/_reuse_runs.py`: `k47_wait` |
| ibm_fez, Kickoff 48: the wait test's F without and with refocusing on five chains; the Ramsey loss at T_M, F_pred and d_M (+0.003 on 143), AGREE, informative; 143 REFOCUSABLE, the fit, 47.1 ± 1.8 kHz | `ibm_fez/k48-wait-test.json` | `tests/_reuse_runs.py`: `k48_wait_test` (with `manacitra.wait.analyse_wait_run` and `part_b_losses`) |
| ibm_fez, Kickoffs 49 to 53: the wait test on a second day, DISAGREE (+0.182 on 144); the neighbour test, NOT SUPPORTED (Kickoff 49's gap not present today); the known offset, SUPPORTED (A +0.159 on 144); the phase sweep, DIFFERENT on both (−7.2° and −21.6°); the revised check, AGREE, and the original DISAGREE on the same cells | `ibm_fez/k49-wait-test.json`, `k50-neighbour-test.json`, `k51-known-offset.json`, `k52-phase-sweep.json`, `k53-revised-check.json` | `tests/_reuse_runs.py`: `k49_wait_test` (with `k48_wait_test`), `k50_neighbour`, `k51_known_offset`, `k52_phase_sweep`, `k53_revised_check` |
| ibm_kingston, Kickoff 55: the revised check on a second processor, DISAGREE (+0.257 on 7 at +90°), and the original DISAGREE on all four informative cells; ibm_fez, Kickoff 54: the revised check on a second day, AGREE on seven informative cells, and the original DISAGREE (+0.184 on 74); the single-neighbour shifts on 144 and 143 | `ibm_kingston/k55-revised-check.json`, `ibm_fez/k54-revised-check-day-2.json` | `tests/_reuse_runs.py`: `k55_kingston`, `k54_day_two` (Kickoff 53's analysis, shared with `k53_revised_check`) |
| ibm_kingston, Kickoffs 56 to 59: the phase sweep, LARGE on 7 (L −36.7°), NOT SETTLED on 43, SMALL on 18; the check at the peak phase, AGREE on four cells, twice, on new chains; the placement comparison, PEAK SMALLER on 7 and 43 (D +0.170 and +0.108); ibm_fez, Kickoff 61: the readout check, PUBLISHED NOT READABLE (thirteen of sixteen qubits); Kickoff 62: the survey (median 0.0098 against 0.166 published) and the check at the peak phase, AGREE on four cells | `ibm_kingston/k56-phase-sweep.json`, `k57-peak-check.json`, `k58-placement-comparison.json`, `k59-peak-check-day-2.json`, `ibm_fez/k61-readout-check.json`, `k62-peak-check.json` | `tests/_reuse_runs.py`: `k56_phase_sweep`, `k57_peak_check`, `k58_placement`, `k59_peak_check_day_two`, `k61_readout`, `k62_peak_check_fez` (with `manacitra.wait.sweep_fit`, `peak_phase` and `readout_errors`) |
| ibm_fez, test 7: the two-quadrature Ramsey on 143, TWO FIXED FREQUENCIES (held-out error 0.0200 for two lines against 0.0733 for one; δ 44.82 kHz, b 0.355, lines at 93.5 and 3.8 kHz); the copies' sum of z² (871.7 on 128) and the weight in execution order, read after the data | `ibm_fez/t7-ramsey-xy.json` | `tests/_reuse_runs.py`: `t7_ramsey_xy` (with `manacitra.wait.ramsey_xy_fit`) and `t7_readings` (with `copies_check`) |
| ibm_kingston and ibm_fez, tests 8 to 11: test 10's 192 records, 189 QUIET and 1 SWITCHES AT BOUNDARIES ONLY, 17,398 qubit-seconds within spans; test 11 CONFIRMED ON DAY 2 (δ 44.70 kHz, b 0.466), QUIET and WEIGHT QUIET; test 9's 43 and 134 NOT CONFIRMED ON DAY 2; every job's execution spans; the desk model's counts (16 of the 47 kingston qubits compared across two stamps, by 4 kHz or more in the one-line fit; the weight at 4 of 4 of the monitor's boundaries) | `ibm_kingston/t10-monitor.json`, `ibm_fez/t11-day2-monitor.json`, `ibm_kingston/t9-day2-scan.json`, `ibm_kingston/spans-t8-t9.json`, `desk/sandhi/` | `tests/_reuse_runs.py`: `t10_monitor`, `t11_job1`, `t11_monitor`, `t9_job1_43_134` and `kingston_spans` (with `manacitra.wait.monitor_phase` and `monitor_weight`); `tests/test_sandhi.py` |
| ibm_fez, test 11 on a third day and tests 16 and 17: CONFIRMED ON DAY 2 (δ 44.97 kHz, b 0.452), QUIET and WEIGHT QUIET; SHARED in all eighteen monitor spans read; the duty at every boundary of the long job NO CHANGE; the monitor means 0.330, 0.341 and 0.313; the middle test NOT SEEN (Z = −0.97); the desk model's scorecard on test 17 | `ibm_fez/t11-day3-monitor.json`, `ibm_fez/t16-day3-per-shot-read.json`, `ibm_fez/t17-long-monitor.json`, `desk/sandhi/` | `tests/_reuse_runs.py`: `t11_job1` and `t11_monitor` on day 3, `t16_day3_read` and `t17_read` (with `manacitra.wait.two_state_reading`, `time_average_sd` and `boundary_ratio`); `tests/test_sandhi.py` |
| ibm_fez, tests 18 to 20, and ibm_kingston, test 21: SHARED in all twelve monitor spans of 143 read, with NO CHANGE at all eight boundaries; the middle test NOT SEEN (Z = −1.30); CONFIRMED ON THE FIFTH DATE (δ 44.99 kHz, b 0.485); the desk model's two D1 scorecards; the readout survey's date 1, MIXED (4, 13, 124 and 15); qubit 95 NOT CONFIRMED ON A LATER DATE, SHARED, FASTER THAN THE CLOCK and DUTY NOT READ | `ibm_fez/t18-two-monitors.json`, `ibm_fez/t19-readout-date1.json`, `ibm_fez/t20-fifth-date.json`, `ibm_kingston/t21-two-qubits.json`, `desk/sandhi/v4.1/` | `tests/_reuse_runs.py`: `monitor_per_shot_read` on tests 18 and 20, `t11_job1` on test 20's job 1, `t19_classes` and `t21_job1`; `tests/test_sandhi.py` |
| ibm_fez, test 22: the scan on 143's sixth date, TWO FIXED FREQUENCIES (δ 44.65 kHz, b 0.462); version 5's card, HOLDS on all three bets and NEAR THE MONITORS; version 4.1's scorecard for the carried outcomes | `ibm_fez/t22-sixth-date.json`, `desk/sandhi/v5/`, `desk/sandhi/v4.1/` | `tests/_reuse_runs.py`: `t22_scan` (with `t7_ramsey_xy`, `t7_readings` and `t7_spans`) and `t22_scorer_inputs`; `tests/test_sandhi.py` |
| ibm_fez, test 23: each job's words, D and its interval for the measured and the published asymmetry, with qubit 149 left out; the rank correlations, slopes, medians, residual counts and largest change between repeats; qubits 72, 143 and 149; the rank correlations between the jobs | `ibm_fez/t23-asymmetry-and-hadamard.json`, `ibm_fez/analyse_t23.py` | `tests/_reproduce.py`: `t23` (with `analyse_t23.analyse`); `tests/test_t23.py` |
| ibm_fez, test 24: the scan on 143's seventh date, TWO FIXED FREQUENCIES (δ 44.29 kHz, b 0.453); version 5's card, SECOND RUN, HOLDS on all three bets and NEAR THE MONITORS; version 4.1's scorecard for the carried outcomes; the scans of tests 22 and 24 by execution span, after the data | `ibm_fez/t24-seventh-date.json`, `ibm_fez/t22-span-readings.json`, `ibm_fez/t24-span-readings.json`, `desk/sandhi/v5/`, `desk/sandhi/v4.1/`, `desk/t24/` | `tests/_reuse_runs.py`: `t22_scan`, `t22_scorer_inputs` and `a32_span_readings` (with `t7_span_readings`); `tests/test_sandhi.py` |

The two simulated persistence sets (`simulated/k36-persistence.json`) give PARTIAL under the original rule on both,
as Kickoff 36 reported. Under Amendment A1 the same data give NOT SETTLED (too noisy) for the static days (only Day 3
passes the reliability floor) and FADES for the scrambled days. Those two A1 verdicts are computed here; they are not
in Kickoff 36's own report.

## 8. What kind of claim each part is

- **Lived facts**: the counts in `data/`, as two IBM processors and one Rigetti processor (through two routes) returned
  them on 5 to 7 October 2026 (and ibm_fez again on 10, 11, 13, 15 and 16 October, and ibm_kingston again on 14 and 15 October), and the simulation outputs, as run on the author's computer on 5 October.
- **Established findings**: the model values (the ideal P(11) of each variant) and the published calibrations used
  (IBM's figures at submission; the QVM's median calibration).
- **Falsifiable theory**: that the kept share is a per-pair property that published figures do not carry, that it
  picks better pairs for other work, and that it lasts long enough to plan by. Each part names what would discredit it
  (section 3). On two IBM processors on one day, the first held on both, the second held on one and was not settled
  on the other, and the third is open. Through Open Quantum, a per-pair map was present within one job, with no
  published figures to test it against. Through Amazon Braket, with placement pinned and figures published, the first
  held (DIAGNOSTIC), the second was not settled twice while the plain level chose better pairs, and the map held for a
  day; on ibm_fez's whole chip, it held for two days.

## 9. Sealing and signing

A SHA-256 hash beside a file only catches accidents: whoever can change the file can recompute the hash. To show a
stranger **who** sealed something and **when**, the hash has to sit somewhere the producer cannot edit, with a public
timestamp. Manacitra does this in two layers.

### Commitments (in the package)

```bash
manacitra seal predictions.md      # before the run
manacitra reveal predictions.md    # after the run
manacitra verify predictions.md    # anyone, any time after the reveal
```

- **`seal`** draws a 32-byte random salt (`secrets.token_bytes`), keeps it in `.seals/predictions.md.salt` (the
  `.seals/` folder is git-ignored), and writes `predictions.md.commit.json`: the algorithm, the hash SHA-256(salt ‖
  file), the UTC time and the tool's version. It prints the hash, to be posted somewhere the producer cannot edit, such
  as the chat with the reader. A file is sealed once; sealing it again is refused.
- **`reveal`** checks that the salt opens the commitment and then adds it to the commit record, for publication.
- **`verify`** recomputes the hash from the file and the revealed salt and says plainly whether they match. A commit
  record whose salt has not been revealed cannot be checked yet, and `verify` says so.
- The salt is why the hash can be posted early: without it, a short prediction ("DIAGNOSTIC") could be guessed by
  hashing the few possible answers.

### Keyless signing with a public timestamp (in CI)

`.github/workflows/sign.yml` signs with Sigstore's keyless signing, through the official action
(`sigstore/gh-action-sigstore-python`, pinned to v3.5.0). The workflow has `id-token: write`, gets a short-lived
certificate tied to its own GitHub identity, and writes each signature to Sigstore's public transparency log with a
timestamp. There is no key to store, rotate or keep secret.

- **What is signed:** every `*.commit.json` file and every file in `data/` when it lands on the default branch (those
  with no bundle yet, or changed in that push; `tools/sign_targets.py` lists them), and every release artifact: the
  sdist, the wheel and their `SHA256SUMS`, which the workflow's `build-release` job builds from the release's tag and
  attaches. Each bundle is committed beside the file it covers, as `FILE.sigstore.json`. Release bundles are attached
  to the release.
- **The gate:** a log entry is public and names this repository and workflow, so signing runs only when the
  repository variable `MANACITRA_SIGN` is `true`. It stays unset while the repository is private. The workflow's
  `gate` job runs on every push and states its decision in the log.

**To verify a signed file** (here, one data file):

```bash
pip install sigstore
sigstore verify identity data/ibm_fez/k31-map.json \
  --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/heads/main \
  --cert-oidc-issuer https://token.actions.githubusercontent.com
```

`sigstore` finds the bundle `data/ibm_fez/k31-map.json.sigstore.json` beside the file. The expected certificate
identity is this repository's signing workflow on the default branch, and the issuer is GitHub Actions' OIDC issuer.
A release's assets are signed under the identity ending `@refs/tags/<the release tag>`, because the workflow runs on
the release's tag. The data files in the tree stay signed under `@refs/heads/main`. For a release asset (here, the
wheel of `v0.1.0`, downloaded with its bundle from the release page):

```bash
sigstore verify identity manacitra-0.1.0-py3-none-any.whl \
  --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.1.0 \
  --cert-oidc-issuer https://token.actions.githubusercontent.com
```

**The transparency log.** Each bundle records its entry in Sigstore's public log: the field `logIndex`, under
`verificationMaterial.tlogEntries` in the `.sigstore.json` file. The entry can be read at
`https://search.sigstore.dev/?logIndex=<n>`, with that number for `<n>`. `sigstore verify` needs no account. Reading
the signing workflow's job logs on GitHub (the Actions tab) needs a signed-in GitHub account.

For a sealed prediction, verify both: the commit record's signature (`sigstore verify identity
predictions.md.commit.json ...`), which shows who published the commitment and when, and the commitment itself
(`manacitra verify predictions.md`), which shows the file is the one committed to.

**When to release.** A finding reaches `main`, with its data and its signatures, once the author has reviewed it. A
version is released when a line of work reaches a stopping point (a question answered or set down) or when the
package's behaviour changes. Several findings may share one version. Each version has a permanent DOI, so versions are
not cut for a change that the next one will replace.

**Releasing.** The steps a release takes, in order. Every release from v0.1.0 on has followed them; the tree check in
step 2 was written down after v0.5.0, which ran it afterwards (build report section 36).

1. **A release pull request.** It sets the version in `pyproject.toml`, the package (`__version__`), `CITATION.cff`
   (`version` and `date-released`) and the README's citation line, and adds a dated `CHANGELOG.md` entry.
   `test_the_version_is_the_same_everywhere` checks that they agree. `CITATION.cff` keeps the concept DOI,
   `10.5281/zenodo.23228518`, which always resolves to the latest version.
2. **The merge, then signing on `main`.** If a signed file changed, the bot commits new bundles. Tag that commit, so the
   release carries bundles that verify; otherwise tag the merge commit. The tag is annotated:
   `git tag -a vX.Y.Z -m "Manacitra X.Y.Z"`. Before tagging, verify every signed file in the tree against the
   `@refs/heads/main` identity (the tree check). A release whose runner cannot run it records that in the build report,
   and the check is run afterwards. The verification tool is installed for this check only: an exact `sigstore` version
   in a throwaway environment outside the repository, with no credentials, deleted afterwards.
3. **The release.** Publish it with the changelog entry as its notes. Watch `gate`, `build-release` and
   `sign-release`, then verify one asset from a fresh download with the `@refs/tags/vX.Y.Z` identity.
4. **The version DOI, once Zenodo has minted it.** The README's citation paragraph names the new version's own DOI
   (its parenthetical, "version X.Y.Z: <DOI>"), `CITATION.cff` lists it among its `identifiers`, beside the concept
   DOI, and `VERSION_DOIS` in `tests/test_repository_home.py` gains the version's line. These are the lines each
   release updates after the fact.

**Plain SHA-256 stays** for catching corrupted files: `data/SHA256SUMS` (checked by `python tools/sha256sums.py
--check` and by the tests) and the `sources` hashes in every data file's `meta` block.
