# Build report: Kickoff 01, the initial implementation

Branch `feat/initial-implementation`, 5 October 2026. Built by Claude Code (Opus 5.5) in the confirmed clone of the
repository (`manacitra/` in the author's projects folder), default branch `main`. Nothing was submitted to any
provider; every test runs on simulation or on the archived results. Updated for the kickoff's section 7b (sealing and
signing; see section 8), for Amendment A1 (ownership and the open items; see section 10), for Amendment A2 (the
Rigetti result, and what a kickoff is; see section 11) and for Amendment A3 (fixes from the independent review; see
section 12). Pull request #1 was merged before A2 was applied, so A2 and A3 are on the branch
`feat/amendments-a2-a3`, in a new pull request into `main`.

**Summary.**
- Every reproduction test passes. Every archived statistic recomputes from the archived counts. Across 2,992 numeric
  values, the largest difference is 1.1·10⁻¹⁶, against the 10⁻⁶ bar. *(Narrowed by Amendment A4, section 14: the
  comparison then covered only the fields present on both sides, so "every archived statistic" overclaimed. The
  inventoried fields are now listed in `tests/expected_fields.json`, and the rest, with reasons, in
  `tests/excluded_fields.json`.)*
- 152 tests pass, Ruff is clean, and the identifier scan is clean on the whole tree.
- The first CI run failed one test on Linux. The cause was real: the three-CZ synthesis gives different single-qubit
  layers on different platforms. The circuits are now pinned (section 7).
- Section 7b is in place: `seal`, `reveal` and `verify`, with their tests, and a signing workflow that stays off. Its
  gate was dry-run on this branch and skipped as required (section 8).
- The two rulings asked for in section 6 were given in Amendment A1:
  - kingston's payoff is 16%;
  - the repository address stays.
  Section 10 records the amendment's changes.

## 1. Paths: what the kickoff named, and what was read

| kickoff names | read from | note |
|---|---|---|
| `<W1>-classical-runner/kickoff29/hardware-31/` | the same | Kickoff 31 |
| `.../kickoff29/hardware/` (as Kickoff 32) | `.../kickoff29/hardware/` holds Kickoff 29's settling runs; Kickoff 32 is in `.../kickoff29/hardware-32/` | both were read |
| `<W1>-ibm/hardware-33/` | `<W1>-classical-runner/kickoff29/hardware-33/` | the `<W1>-ibm/` folder has no `hardware-33/` |
| `hardware-35` (for the IBM backend) | `<W1>-classical-runner/kickoff29/hardware-35/` | read for the layout, the usage read and Amendment A1; no data copied |
| `<W1>-oq/hardware-34b/`, `<W1>-google/run-36/` | the same | |

Folder names are written with `<W1>` for the first word of the kickoff's section 1 list (see section 3).

All source folders were read only. The dataset builder ran from the session's scratch directory, not from the
repository, because it names the source folders.

## 2. The acceptance table

Produced by `python tools/acceptance_table.py`. The first table gives the headline statistics. The second covers every
numeric value compared in each case: every number in the archived analysis that the port also computes. A difference
of 0.0e+00 means the two values are bit-identical; the path shown beside it is then arbitrary.

The kickoff's acceptance bar, case by case:

- **Kickoff 31.** ibm_fez and ibm_kingston are both DIAGNOSTIC, and r_split, r_AB and r_Ax reproduce.
- **Kickoff 33.** ibm_fez is USEFUL with G = +0.0012, and ibm_kingston is NOT SETTLED.
- **Kickoff 36.** Arm 1 is NOISE and arm 2 is DIAGNOSTIC.

Every case meets the bar. The other cases (the settling-run baseline, Kickoff 32, arm 3 and the persistence days)
were reproduced too.

| case | statistic | archived | reproduced | difference |
|---|---|---|---|---|
| Kickoff 31, ibm_fez | verdict | DIAGNOSTIC | DIAGNOSTIC | same |
| Kickoff 31, ibm_fez | r_split(k_A) | 0.867691 | 0.867691 | 0.0e+00 |
| Kickoff 31, ibm_fez | r_AB | 0.821290 | 0.821290 | 0.0e+00 |
| Kickoff 31, ibm_fez | p(r_AB), one-sided | p < 1/10000 (0 of 10000) | p < 1/10000 (0 of 10000) | 0.0e+00 |
| Kickoff 31, ibm_fez | r_Ax | -0.178918 | -0.178918 | 0.0e+00 |
| Kickoff 31, ibm_fez | r_AB.x | 0.816163 | 0.816163 | 0.0e+00 |
| Kickoff 31, ibm_fez | mean k_A | 0.821755 | 0.821755 | 0.0e+00 |
| Kickoff 31, ibm_fez | S4: r against the settling run | 0.677643 | 0.677643 | 0.0e+00 |
| Kickoff 31, ibm_kingston | verdict | DIAGNOSTIC | DIAGNOSTIC | same |
| Kickoff 31, ibm_kingston | r_split(k_A) | 0.899652 | 0.899652 | 0.0e+00 |
| Kickoff 31, ibm_kingston | r_AB | 0.894305 | 0.894305 | 0.0e+00 |
| Kickoff 31, ibm_kingston | p(r_AB), one-sided | p < 1/10000 (0 of 10000) | p < 1/10000 (0 of 10000) | 0.0e+00 |
| Kickoff 31, ibm_kingston | r_Ax | -0.047039 | -0.047039 | 0.0e+00 |
| Kickoff 31, ibm_kingston | r_AB.x | 0.897572 | 0.897572 | 0.0e+00 |
| Kickoff 31, ibm_kingston | mean k_A | 0.827333 | 0.827333 | 0.0e+00 |
| Kickoff 31, ibm_kingston | S4: r against the settling run | 0.896921 | 0.896921 | 0.0e+00 |
| Kickoff 31 step 0, ibm_fez settling run | baseline r_split | 0.739101 | 0.739101 | 0.0e+00 |
| Kickoff 31 step 0, ibm_fez settling run | baseline r(k, x) | -0.267361 | -0.267361 | 0.0e+00 |
| Kickoff 31 step 0, ibm_kingston settling run | baseline r_split | 0.683759 | 0.683759 | 0.0e+00 |
| Kickoff 31 step 0, ibm_kingston settling run | baseline r(k, x) | -0.130583 | -0.130583 | 0.0e+00 |
| Kickoff 32, ibm_fez | verdict | THE GATE | THE GATE | same |
| Kickoff 32, ibm_fez | Gap_D | 0.436361 | 0.436361 | 0.0e+00 |
| Kickoff 32, ibm_fez | Gap_S | 0.431810 | 0.431810 | 0.0e+00 |
| Kickoff 32, ibm_fez | F | 0.010430 | 0.010430 | 0.0e+00 |
| Kickoff 32, ibm_kingston | verdict | THE GATE | THE GATE | same |
| Kickoff 32, ibm_kingston | Gap_D | 0.457186 | 0.457186 | 0.0e+00 |
| Kickoff 32, ibm_kingston | Gap_S | 0.444084 | 0.444084 | 0.0e+00 |
| Kickoff 32, ibm_kingston | F | 0.028658 | 0.028658 | 0.0e+00 |
| Kickoff 33, ibm_fez | verdict | USEFUL | USEFUL | same |
| Kickoff 33, ibm_fez | G (top 8 by map minus top 8 by x) | 0.001221 | 0.001221 | 0.0e+00 |
| Kickoff 33, ibm_fez | G 90% interval, low | 0.000442 | 0.000442 | 0.0e+00 |
| Kickoff 33, ibm_fez | G 90% interval, high | 0.002134 | 0.002134 | 0.0e+00 |
| Kickoff 33, ibm_fez | r(W, k_prior) | 0.618411 | 0.618411 | 0.0e+00 |
| Kickoff 33, ibm_fez | partial r(W, k_prior | x) | 0.603074 | 0.603074 | 0.0e+00 |
| Kickoff 33, ibm_fez | p(partial), one-sided | p = 0.0012 (12 of 10000) | p = 0.0012 (12 of 10000) | 0.0e+00 |
| Kickoff 33, ibm_fez | mean W | 0.995174 | 0.995174 | 0.0e+00 |
| Kickoff 33, ibm_kingston | verdict | NOT SETTLED | NOT SETTLED | same |
| Kickoff 33, ibm_kingston | G (top 8 by map minus top 8 by x) | 0.000447 | 0.000447 | 0.0e+00 |
| Kickoff 33, ibm_kingston | G 90% interval, low | 0.000132 | 0.000132 | 0.0e+00 |
| Kickoff 33, ibm_kingston | G 90% interval, high | 0.000759 | 0.000759 | 0.0e+00 |
| Kickoff 33, ibm_kingston | r(W, k_prior) | 0.292295 | 0.292295 | 0.0e+00 |
| Kickoff 33, ibm_kingston | partial r(W, k_prior | x) | 0.292302 | 0.292302 | 0.0e+00 |
| Kickoff 33, ibm_kingston | p(partial), one-sided | p = 0.0732 (732 of 10000) | p = 0.0732 (732 of 10000) | 0.0e+00 |
| Kickoff 33, ibm_kingston | mean W | 0.996823 | 0.996823 | 0.0e+00 |
| Kickoff 36, arm 1 | verdict | NOISE | NOISE | same |
| Kickoff 36, arm 1 | r_split(k_A) | 0.100870 | 0.100870 | 0.0e+00 |
| Kickoff 36, arm 1 | r_AB | -0.036457 | -0.036457 | 0.0e+00 |
| Kickoff 36, arm 1 | r_Ax | -0.003486 | -0.003486 | 0.0e+00 |
| Kickoff 36, arm 1 | r_AB.x | -0.037068 | -0.037068 | 0.0e+00 |
| Kickoff 36, arm 2 | verdict | DIAGNOSTIC | DIAGNOSTIC | same |
| Kickoff 36, arm 2 | r_split(k_A) | 0.640893 | 0.640893 | 0.0e+00 |
| Kickoff 36, arm 2 | r_AB | 0.755024 | 0.755024 | 0.0e+00 |
| Kickoff 36, arm 2 | r_Ax | -0.151363 | -0.151363 | 0.0e+00 |
| Kickoff 36, arm 2 | r_AB.x | 0.757355 | 0.757355 | 0.0e+00 |
| Kickoff 36, arm 3 | verdict | DIAGNOSTIC | DIAGNOSTIC | same |
| Kickoff 36, arm 3 | r_split(k_A) | 0.928093 | 0.928093 | 0.0e+00 |
| Kickoff 36, arm 3 | r_AB | 0.834712 | 0.834712 | 0.0e+00 |
| Kickoff 36, arm 3 | r_Ax | -0.123020 | -0.123020 | 0.0e+00 |
| Kickoff 36, arm 3 | r_AB.x | 0.833915 | 0.833915 | 0.0e+00 |
| Kickoff 36, persistence, static days | verdict, original rule | PARTIAL | PARTIAL | same |
| Kickoff 36, persistence, static days | corrected r(k2, k3) | 0.516698 | 0.516698 | 0.0e+00 |
| Kickoff 36, persistence, scrambled days | verdict, original rule | PARTIAL | PARTIAL | same |
| Kickoff 36, persistence, scrambled days | corrected r(k2, k3) | 0.018566 | 0.018566 | 0.0e+00 |

| case | numeric values compared | largest difference | within 1e-6 |
|---|---|---|---|
| Kickoff 31, ibm_fez | 114 | 0.0e+00 (`.wrong_sign_kept_A[9]`) | yes |
| Kickoff 31, ibm_kingston | 114 | 0.0e+00 (`.wrong_sign_kept_A[9]`) | yes |
| Kickoff 31 step 0, ibm_fez settling run | 33 | 0.0e+00 (`.r_split.spearman`) | yes |
| Kickoff 31 step 0, ibm_kingston settling run | 33 | 0.0e+00 (`.r_split.spearman`) | yes |
| Kickoff 32, ibm_fez | 110 | 0.0e+00 (`.se_gap_S`) | yes |
| Kickoff 32, ibm_kingston | 110 | 0.0e+00 (`.se_gap_S`) | yes |
| Kickoff 33, ibm_fez | 882 | 1.1e-16 (`.mean_W_rc`) | yes |
| Kickoff 33, ibm_kingston | 882 | 0.0e+00 (`.readout_confusion[9][3][3]`) | yes |
| Kickoff 36, arm 1 | 80 | 0.0e+00 (`.shot_noise_sd_per_pair.B`) | yes |
| Kickoff 36, arm 2 | 80 | 0.0e+00 (`.shot_noise_sd_per_pair.B`) | yes |
| Kickoff 36, arm 3 | 80 | 0.0e+00 (`.shot_noise_sd_per_pair.B`) | yes |
| Kickoff 36, persistence, static days | 287 | 0.0e+00 (`.per_day.3.shot_noise_sd`) | yes |
| Kickoff 36, persistence, scrambled days | 287 | 0.0e+00 (`.per_day.3.shot_noise_sd`) | yes |

## 3. The vocabulary boundary: every word renamed or stripped

The seven words of the kickoff's section 1 are referred to here as W1 to W7, in the kickoff's order, so that this file
passes the scan too.

| where | word | what was done |
|---|---|---|
| source folder names (`<W1>-classical-runner`, `<W1>-google`, `<W1>-oq`, `<W1>-ibm`) | W1 | Not recorded anywhere in the repository. `data/` gives each source by file name and SHA-256 only, and the builder that names the folders stays outside the repository. |
| the ported scripts' "carried sentence" (each run report's first paragraph names W4) | W4 | Not ported. The code's docstrings describe the circuit as what it is: a four-site Hamiltonian encoded in two qubits. |
| Kickoff 34b's job name | none | The source had already chosen a neutral name. The adapter's default is `kept-share`. |
| `CITATION.cff`, `pyproject.toml`, `README.md`: the repository URL | W7 (the hosting organisation's name, as one word) | **Kept, and allow-listed in the scan as that one exact URL.** This needs the author's ruling; see section 6. |
| the archived data | none | The scan found none of the seven words in any copied file. |

The only other change made in copying data was not a vocabulary change. Every IBM usage block (8 files) lost its
`details` list, which carries IBM's metric UUID. The charged seconds, value, unit and status were kept.

## 4. The identifier scan on the full tree

```
$ python tools/scan_secrets.py
identifier scan: clean (86 files)
```

The tree has 91 tracked files; the 5 PNG diagrams are binary and skipped. The result is the same with `CI=1`, which
turns off the run-time user-name pattern.

**What the scan catches:**
- IBM CRNs and 44-character API keys;
- instance, client-ID, client-secret, organization-ID and token fields;
- UUIDs, bearer tokens, JWTs and private keys;
- email addresses;
- macOS, Linux and Windows home paths;
- the seven words;
- the user name of whoever runs it (outside CI);
- any literals given in `MANACITRA_SCAN_EXTRA`.

**What it allows:**
- IBM job IDs (20 lower-case characters);
- the repository URL;
- the synthetic `00000000-0000-0000-0000-…` identifiers in the test fixtures.

**What it skips:** binary files, and `*.sigstore.json` bundles. The bundles are public signatures, base64 certificates
and log entries written by the signing workflow; their base64 would trip the token patterns by chance.

**How it is checked:**
- The pattern file writes each word with a character class, so the file matches none of its own patterns; a test
  checks this.
- The pre-commit hook (`.githooks/pre-commit`, enabled with `git config core.hooksPath .githooks`) ran on every commit
  on this branch.
- CI runs the scan on the whole tree.

## 5. Experimental adapters, and what could not be tested without the network

**Open Quantum** (`backends/openquantum.py`, from Kickoff 34b's runner). Ported:
- account loading through `OpenQuantumService.from_saved_account`;
- discovery and the target;
- the fixed native program template, the OpenQASM 3 writer and parser, and the program checks;
- the quote and its tests (credits per task, Public plan, budget, balance floor);
- the wave submission, with the rule that wave 2 waits for wave 1;
- the classical-index counts reading and the bit-order covariance check.

The docstring carries both caveats: recompilation and placement cannot be inspected on the Public plan, and no
calibration snapshot is returned.

**Tested against recorded-shape responses.** The fixtures keep the field names and shapes of the 34b records, but every
value and identifier is synthetic, so that none of 34b's running data enters the repository. The SDK's enums and
request models are stubbed in the test.

**Verified offline against the real SDK (6 October 2026; see section 13).** Every call was checked against
`openquantum-sdk` 0.4.3 and `openquantum-sdk-qiskit` 0.3.3, installed but never connected:
- each method exists with the argument names it is given: `from_saved_account`, `get_backend_class`,
  `upload_job_input`, `prepare_job`, the private `_wait_for_preparation` and `_resolve_organization_id`,
  `create_job`, `get_job`, `download_job_output` and `get_credit_balance`;
- so does every model field and enum member the adapter reads or sets.

The `[openquantum]` extra is now limited to those versions (A3 addition, section 12).

**Still untested, because they need the network and an account:**
- the live responses;
- the enum values' meaning on the platform (their UUIDs);
- whether the platform still returns a plain counts dict.

**Cirq simulation** (`backends/cirq_sim.py`, from Kickoff 36). It is a simulator only, and its docstring says so. It
was tested in full, because the QVM calibration ships with cirq-google. On the device, it gives 105 qubits and 182
couplers, as Kickoff 36 recorded. Noise-free, the ideal values hold to 10⁻⁶. Under the same published Pauli noise, it
gives the same distribution as the simulator backend to 10⁻¹². It needs `ply`, which the source environment had and
the `[cirq]` extra now lists.

**IBM** (not marked experimental). It was tested against a fake runtime and the offline FakeFez snapshot, covering:
- the transpile checks;
- the ledger before sending;
- the refusal of a second send, and the logged override;
- the cap, and a missing usage read;
- the pub format (circuit, None, shots);
- the target's figures and the counts parsing.

**Not tested without the network:**
- a real SamplerV2 run;
- the live `service.usage()` field names (the port assumes `usage_consumed_seconds`, as the sources read it);
- `job.metrics()`;
- the classical register's name `c` on live results (the port falls back to the first register).

## 6. What needs the author's ruling, and what could not be verified

**Needed a ruling (given in Amendment A1; see section 10).**

1. **ibm_kingston's payoff: 16%, not 18%.** Ruled: 16% stands. The kickoff says "On ibm_kingston, 18% less". The figure that gives
   ibm_fez's 35% is the mean of (1 − W) for the map's 8 pairs against that of the published pick. From the archived
   counts it gives:
   - ibm_fez: 35.6% (0.00221 against 0.00343);
   - ibm_kingston: 16.1% (0.00234 against 0.00278).

   Other readings do not give 18% either:

   | reading | ibm_kingston |
   |---|---|
   | the readout-corrected W_rc | 21.8% |
   | the published pick's error over the map's | 1.19 (19% more) |
   | the mean of per-circuit ratios | 3.3% |

   Kickoff 33's report gives no kingston percentage. The README states 16% and 35.6%, and
   `tests/test_readme_numbers.py` checks both. Nothing in the code was changed to fit.
2. **The repository URL.** Ruled: the address stays. `github.com/dogmaguru/manacitra` carries W7 as one word. CITATION.cff must name the
   repository, so the URL is kept in `CITATION.cff`, `pyproject.toml` and the README, and allow-listed in the scan as
   that exact string. Options:
   - keep it;
   - move the repository to another organisation;
   - drop the URL from those three files, which leaves CITATION.cff without a repository.

**Decisions taken, logged here.**

- **Diagram 1 uses dots joined by the gap, not bars.** A gap of 0.038 in P(11) is invisible on bars that start at 0,
  and bars on an axis that starts at 0.80 misstate size. The two outcomes and the gap are as the kickoff asked; only
  the mark differs.
- **The persistence rule's gap.** Under the original rule, a condition on an undefined corrected r is "not met". This
  is Kickoff 36's reading, and the one A1 formalised. Kickoff 35's runner instead clamped a non-positive reliability to
  10⁻⁹, which would have produced a very large corrected r. The two readings agree whenever every reliability is
  positive, as on ibm_fez's Day 1 (0.972).
- **Decile size.** The decile is round(0.1·n), as in Kickoff 35's runner and A1. Kickoff 36's module used ceil(0.1·n).
  The two agree for 27 and for 176 edges.
- **Test order.** FADES is tested before HOLDS, as in Kickoff 35's runner and A1. A result that meets both is flagged.
- **A1 on the simulated persistence data (new numbers, not reproductions).**
  - Static days: NOT SETTLED (too noisy), because only Day 3 passes the reliability floor.
  - Scrambled days: FADES.
  - The original rule gives PARTIAL on both, as archived.
- **Edge colouring.** The kickoff says "greedy"; Kickoff 35's source used rustworkx's bipartite edge colouring. The
  port keeps the source's method as the default and offers greedy as an option. On ibm_fez it gives 3 rounds of 60, 59
  and 57 pairs, as in Kickoff 35's log; greedy reports its own round count.
- **Ties in choosing pairs by score** go to the lower pair, as in Kickoff 36. Kickoff 31's original used insertion
  order. The two differ only on exactly equal scores.
- **The simulator's single-qubit noise** applies once per merged single-qubit layer. Kickoff 36 applied it once per
  merged PhasedXZ gate, which is the same structure; the cross-check above confirms it.

**Added beyond the kickoff's layout.**
- `src/manacitra/archive.py`: reads `data/` back into the core. It holds Kickoff 32's isolation analysis as a
  reproduction, not as a fourth public rule.
- `tests/_reproduce.py` and `tools/acceptance_table.py`.
- `tests/test_readme_numbers.py`.

**Data beyond the list.**
- Both settling runs (fez and kingston): fez's is needed for Kickoff 31's step 0 and S4.
- The two coupling maps, from qiskit-ibm-runtime 0.50.0's offline snapshots: needed for the chip map, and for building
  the docs with no account.
- `k36-planted.json`.

No Kickoff 35 data was copied, because that run is still going.

**Licence text.** The full CC BY 4.0 legal code was not copied into `data/LICENSE` and `docs/LICENSE`. They state the
licence and link to the legal code; nothing was downloaded.

**Could not verify.**
- **Python 3.11 and 3.13 locally.** Only Python 3.14 is on this machine; CI runs 3.11 and 3.13 (section 7).
- **GitHub's rendering** of the README and the SVGs. The PNG fallbacks were inspected locally.
- **`CITATION.cff` against its schema**: `cffconvert` is not installed.
- **Any live provider call** (section 5).
- **The 18% figure** (above).

## 7. The first CI run, and why the circuits are now pinned

The first CI run (Linux, Python 3.11 and 3.13) passed every reproduction test and failed one other test. The
planted-error sensitivity dk_A/dδ came out at −4.06 per radian on 3.13 and −5.90 on 3.11, against −4.01 on this
machine, all with Qiskit 2.5.2.

**The cause.** Qiskit's three-CZ synthesis is numerical, and its single-qubit layers vary with the platform's linear
algebra. On 3.13 even numpy and scipy were the same versions as here. The unitary is the same on every platform, so
ideal values and the reproduction of archived counts are not affected. But a coherent error after each CZ lands
differently on different layers. A map made with circuits synthesised on one machine is therefore not strictly
comparable with one made on another, and re-synthesising elsewhere would not run what the hardware ran.

**The fix.** `src/manacitra/pinned_circuits.json` ships every circuit the package runs as an exact gate list:
- the six test variants;
- the eight workload circuits;
- the Open Quantum native template.

They were generated on this machine with Qiskit 2.5.2, the machine and version the published runs used, and `block()`
loads them. `block(label, synthesise=True)` still synthesises afresh. `tools/pin_circuits.py --check`, which the tests
run, confirms each is its exact unitary (to 6.7·10⁻¹⁶).

**Checks against the sources:**
- The pinned Open Quantum template matches the programs Kickoff 34b actually sent, angle for angle, on all four
  variants.
- The pinned IBM-side blocks match the gate counts Kickoff 36 recorded on all four variants (13 rz, 8 or 11 sx, 3 CZ).
- They give Kickoff 36's sensitivity (−4.01 and −1.50 per radian).

**What could not be verified:** that the pinned blocks are gate for gate the circuits Kickoffs 31 to 33 sent to IBM.
Those runs' records keep transpile checks, not the circuits. The pinned blocks come from the same code, Qiskit
version and machine, and they agree with everything that was recorded.

## 8. Sealing and signing (section 7b)

**Commitments.** `src/manacitra/seal.py` and `manacitra seal | reveal | verify`:
- `seal` draws a 32-byte salt with `secrets.token_bytes` and keeps it in `.seals/FILE.salt` (git-ignored).
- It writes `FILE.commit.json`: the algorithm, SHA-256(salt ‖ file), the UTC time and the tool version.
- It prints the hash to post.
- `reveal` checks the salt before adding it to the record.

The seal tests (`tests/test_seal.py`, 9, all passing):

| test | result |
|---|---|
| round trip: seal, reveal, verify gives MATCH; the salt is not in the record before the reveal | pass |
| a one-byte change to the file: NO MATCH | pass |
| a wrong salt, given by hand or written into the record: NO MATCH | pass |
| a commit record with the salt missing: fails, saying it has not been revealed yet | pass |
| reveal refuses a file changed since sealing, and leaves the record unrevealed | pass |
| a file is sealed once; a second seal is refused | pass |
| two files with the same content get different hashes (fresh salts) | pass |
| the command line: seal, verify (fails before reveal), reveal, verify (MATCH) | pass |
| `.seals/` is ignored by git | pass |

**Keyless signing.** `.github/workflows/sign.yml` uses `sigstore/gh-action-sigstore-python`, pinned to v3.5.0's
commit, with `id-token: write`.
- **What it signs:** every `*.commit.json` and every file in `data/` on the default branch, choosing those with no
  bundle yet or changed in the push (`tools/sign_targets.py`), and every release artifact.
- **Where the bundles go:** it commits the `FILE.sigstore.json` bundles beside the files, and attaches release bundles
  to the release.
- **Checking its own output:** it verifies each signature against this workflow's identity right after signing.
- **Documentation:** `docs/index.md` section 9 gives the exact `sigstore verify identity` command, with the expected
  certificate identity (`https://github.com/dogmaguru/manacitra/.github/workflows/sign.yml@refs/heads/main`) and
  issuer (`https://token.actions.githubusercontent.com`). The command's form was checked against sigstore 4.5.0's
  CLI.

**The gate, dry run.** The push of commit `26b8954` to this branch ran the workflow (run 37380885335) with the
repository variable unset. The gate job logged:

```
MANACITRA_SIGN:
MANACITRA_SIGN is not 'true': signing is off. Nothing is sent to Sigstore.
```

Both signing jobs, `sign-files` and `sign-release`, were **skipped**, and nothing was sent to Sigstore. `gh variable
list` shows no repository variables, and the repository is private.

**Not verified:**
- **Signing itself.** It cannot be exercised without turning the gate on, which writes a public log entry naming the
  repository.
- **The bundle commit-back and the release attachment.** They will first run when the author sets
  `MANACITRA_SIGN=true`.
- **Branch protection.** If `main` has rules, the push of the bundles by `github-actions[bot]` may be refused; this
  needs checking then.

**Plain hashes.** `data/SHA256SUMS` was added (18 files, checked by a test and by `tools/sha256sums.py --check`)
beside the `sources` hashes in each data file's `meta` block.

**Diagram 5**, "How to check a sealed prediction" (`docs/diagrams/sealed-prediction.svg`): a timeline of seal and post
the hash, run the job, reveal the salt, and anyone verifies, with one line under each step on what it shows. It is
in the README after the payoff.

## 9. Versions used

Python 3.14.7, qiskit 2.5.2, qiskit-aer 0.17.2, qiskit-ibm-runtime 0.50.0, numpy 2.5.3, scipy 1.18.1, rustworkx 0.18.1,
cirq-core and cirq-google 1.7.0, ply 3.11, matplotlib 3.11.2, ruff 0.16.10, pytest 9.1.1; sigstore 4.5.0 (in a
scratch environment, only to check the verification command's form). qiskit, numpy and scipy are
the same versions the source runs recorded.

## 10. Amendment A1: ownership, and the open items

**The author's rulings, as received.**
- The copyright holder is Dogma LLC (doing business as Dogma Guru), a New York limited liability company; Anish
  Patel stays the author.
- ibm_kingston's payoff is 16%. The README's figure and the test that checks it (`tests/test_readme_numbers.py`) stay
  as they were.
- The repository address stays.

**The changes, one by one.**

| # | change | what was done |
|---|---|---|
| 1 | copyright lines | "Copyright 2026 Anish Patel" replaced by "Copyright 2026 Dogma LLC" in all 46 files that carried it: every source file header, `NOTICE`, `CONTRIBUTING.md`, `data/LICENSE` and `docs/LICENSE`. No other copyright line remains. |
| 2 | `NOTICE` | The first lines are now "Manacitra / Copyright 2026 Dogma LLC (doing business as Dogma Guru) / Developed by Anish Patel." The rest is unchanged. |
| 3 | `CITATION.cff` | Unchanged: Anish Patel is the author, and nothing about ownership is in it. |
| 4 | `pyproject.toml` | Confirmed: `authors = [{ name = "Anish Patel" }]` and `license = "Apache-2.0"` (with `license-files = ["LICENSE", "NOTICE"]`). Nothing changed. |
| 5 | README | The licence section now names the code's licence (Apache 2.0), the data and docs' licence (CC BY 4.0), and the copyright holder, Dogma LLC (Dogma Guru). The last line is "Manacitra is developed by Anish Patel and published by Dogma Guru." |
| 6 | the vocabulary boundary | See below. |
| 7 | contributions | Apache 2.0, inbound as outbound, with no CLA. Each commit carries a DCO sign-off. A CI check fails a pull request with an unsigned commit and exempts the signing bot. See below. |
| 8 | the CC BY 4.0 text | Fetched from creativecommons.org (`legalcode.txt`, HTTP 200, 396 lines, SHA-256 `9ba9550a…`). The full legal code is now in `data/LICENSE` and `docs/LICENSE`, under a short preamble naming the licence and the copyright holder. |
| 9 | this section | |

**6. The vocabulary boundary, narrowed.** I read W7 as covering its first word on its own, since the amendment lists
"Dogma LLC" among the strings W7 may appear in. The scan's W7 pattern was widened to match: before, it caught only the
two words together; now it also catches the first word alone, in any case and spacing. A word that merely begins the
same way does not match ("dogmatic").

The allow-list holds exactly these strings, case-sensitive:
- "Dogma LLC";
- "Dogma LLC (doing business as Dogma Guru)" (the NOTICE line);
- "Dogma LLC (Dogma Guru)" (the README's licence line);
- "published by Dogma Guru" (the README's publisher line);
- the repository URL.

The trade name is not allowed on its own, only inside those ownership and publisher lines. The pattern file writes them
with a character class, so it matches none of its own patterns.

The new tests (`tests/test_scan.py`):
- W7 is still flagged in eight other contexts: the trade name in other prose, the one-word form outside the
  repository URL, another repository under the same organisation, upper case, an underscore, the first word alone, a
  reworded ownership line, and a capitalised "Published by".
- Each of the five allowed strings passes.
- "dogmatic" is not flagged.

The other six words stay banned everywhere, as before.

**7. Contributions.**
- **`CONTRIBUTING.md`:**
  - contributions are accepted under the Apache License 2.0, inbound as outbound, with no contributor licence
    agreement;
  - data and documentation are contributed under CC BY 4.0, the licence they are published under (my addition, so
    that each part keeps one licence);
  - each commit carries a `Signed-off-by:` line certifying the Developer Certificate of Origin 1.1, linked rather than
    copied;
  - the header template now names Dogma LLC.
- **The check:** `.github/workflows/dco.yml` runs `tools/check_dco.py` on every pull request. It fails if any commit
  in the pull request lacks a `Signed-off-by: Name <address>` line at the start of a line. Commits authored by
  `github-actions[bot]` (the Sigstore bundle commits) are exempt.
- **Tests** (`tests/test_dco.py`, on a throwaway repository):
  - signed commits pass;
  - an unsigned commit fails and is named;
  - a sign-off quoted mid-line does not count;
  - the bot is exempt.

**Signing off this branch.** All 12 earlier commits on this branch lacked a sign-off, so the new check would have
failed this pull request. On the author's go, the branch was rebased with `git rebase --signoff main`, so every commit
now carries a `Signed-off-by:` line under the branch's git identity. It was then force-pushed with
`--force-with-lease`. The commit hashes changed and the contents did not: the rebased tree is identical to the one
tested. `python tools/check_dco.py main HEAD` passes locally.

**The scan on the full tree afterwards.**

```
$ python tools/scan_secrets.py
identifier scan: clean (89 files)
$ CI=1 python tools/scan_secrets.py
identifier scan: clean (89 files)
```

After the amendment: 170 tests pass, Ruff is clean, and `data/SHA256SUMS` was regenerated for the changed
`data/LICENSE`.

**Not in this amendment, and not done:**
- merging the pull request;
- making the repository public;
- turning on signing;
- anything about the IP assignment.

## 11. Amendment A2: the Rigetti result, and what a kickoff is

**The source, checked before anything was copied.**
- The hand-back archive's SHA-256 is `9357a5f7…df97b28`, as the amendment gives it. The `.sha256` file beside it and
  a second copy elsewhere in the author's folders give the same hash.
- Every line of the folder's `SHA256SUMS` checks (109 files), and the folder is identical to the unpacked archive.
- The folder was read only. The builder ran from the session's scratch directory, as before, because it names the
  source folder.

**The new acceptance rows** (`python tools/acceptance_table.py`):

| case | statistic | archived | reproduced | difference |
|---|---|---|---|---|
| Kickoff 34b, Rigetti Cepheus-1-108Q | verdict | MAP PRESENT | MAP PRESENT | same |
| Kickoff 34b, Rigetti Cepheus-1-108Q | working pairs | 22.000000 | 22.000000 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | r_split(k_A) | 0.985388 | 0.985388 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | r_AB | 0.970614 | 0.970614 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | p(r_AB), one-sided | p < 1/10000 (0 of 10000) | p < 1/10000 (0 of 10000) | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | mean k_A | -0.284317 | -0.284317 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | leave-one-out (without 101-102): verdict | MAP PRESENT | MAP PRESENT | same |
| Kickoff 34b, Rigetti Cepheus-1-108Q | leave-one-out: r_split(k_A) | 0.972867 | 0.972867 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | leave-one-out: r_AB | 0.956238 | 0.956238 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | r(L_s, L_main) | -0.057658 | -0.057658 | 0.0e+00 |
| Kickoff 34b, Rigetti Cepheus-1-108Q | r(L_wave1, L_wave2) | 0.930650 | 0.930650 | 0.0e+00 |
| Kickoff 34b, after the fact: 20 pairs | verdict, rule applied | MAP PRESENT | MAP PRESENT | same |
| Kickoff 34b, after the fact: 20 pairs | r_split(k_A) | 0.842281 | 0.842281 | 0.0e+00 |
| Kickoff 34b, after the fact: 20 pairs | r_AB | 0.791168 | 0.791168 | 0.0e+00 |
| Kickoff 34b, after the fact: 20 pairs | p(r_AB), one-sided | p = 0.0004 (4 of 10000) | p = 0.0004 (4 of 10000) | 0.0e+00 |

| case | numeric values compared | largest difference | within 1e-6 |
|---|---|---|---|
| Kickoff 34b, Rigetti Cepheus-1-108Q | 686 | 0.0e+00 (`.working_pairs[9][1]`) | yes |
| Kickoff 34b, after the fact: 20 pairs | 11 | 0.0e+00 (`.sd_kA`) | yes |

The 686 values compared for the main job cover:
- the per-circuit P(11) table;
- the whole archived analysis (k_A, k_B, their halves, the spreads, S1 and S2);
- the dead-pair filter;
- the sealed leave-one-out;
- the descriptive lines.

The new tests (`tests/test_rigetti.py`), all passing:

| test | checks |
|---|---|
| `test_the_bit_reading_gives_the_archived_p11_exactly` | the amendment's reading, written out literally, gives the archived P(11) exactly (equality, not tolerance); so does the package's reader; the adapter reads the same key positions |
| `test_the_layout_is_the_published_one` | the 16-circuit order, the halves, 8000 shots, permutation seed 34 |
| `test_the_dead_pair_filter_excludes_five_and_leaves_22` | 0-1, 56-57, 63-64, 87-88 and 99-100 excluded; 22 working |
| `test_the_headline_statistics` | r_split(k_A) = 0.985388 and r_AB = 0.970614, to 10⁻⁶ |
| `test_the_verdict_is_map_present_under_the_capped_rule` | MAP PRESENT, by the capped rule, with no S3 |
| `test_the_sealed_leave_one_out_without_101_102` | the dropped pair is 101-102, and the verdict stays MAP PRESENT |
| `test_after_the_fact_20_pairs_without_13_14_and_101_102` | r_split 0.842 and r_AB 0.791, MAP PRESENT; the file carries its after-the-fact label |
| `test_nothing_left_out_came_in` | no task IDs, credit or balance fields, or provider-record fields in the three files |

`tests/test_readme_numbers.py` gained three tests: the new finding's numbers, the persistence question's Rigetti
numbers, and the name line, word for word.

**What was copied** (`data/rigetti_cepheus_1_108q/`, 7.6 MB):

| file | contents |
|---|---|
| `screen.json` | L_s for each of the 53 candidates; the pair rule, its outcome and the 27 pairs taken; the screen's bit-order check |
| `main.json` | the 27 pairs; the order and halves; the main job's bit-order check; the per-circuit P(11); the counts; and under `archived`: the dead-pair filter (with the working pairs), the analysis (k_A, k_B, the halves, S1, S2, the verdict), the sealed leave-one-out, and the descriptive lines r(L_s, L_main), r(k_A, L_s), r(L_wave1, L_wave2) and the across-run correlations |
| `after-the-fact.json` | the 20-pair check, labelled "computed after seeing the data, outside the verdict"; the source's own label is kept beside it |

Each `meta` block gives:
- the processor, as the amendment words it;
- the UTC times of the screen and of both waves of the main job, from the source's submit record and log;
- 8000 shots per circuit;
- "Kickoff 34b" as the source;
- each source file's SHA-256, the archive's SHA-256 and the source script's.

**What was left out:**
- the 16 main-job task IDs and the screen's (UUIDs);
- the credit balances and charges;
- the raw provider records;
- the programs as sent;
- the runner's sealed predictions and its report.

I also did not copy the screen's counts, because the amendment names only the levels and the pair rule for
`screen.json`; this is my reading. The cost is that L_s is archived as computed, not recomputed from counts. The
counts would add 0.9 MB and could be copied on the author's ruling. The programs as sent were not copied either. The
pinned Open Quantum template already matches them angle for angle (section 7).

**Three readings, logged.**
- **The across-run correlations keep their label.** The amendment places "the across-run correlations on the shared
  pairs" in `main.json`. In the source, the correlations on the 11 pairs shared by the test task, the screen and the
  main job are in the after-the-fact file. So in `main.json` each line records when it was fixed:
  - the 27-pair test-against-screen r (−0.16) was fixed before any main-job data (34b's section 5);
  - the 11-pair figures (0.10 to 0.23) and the screen-against-main r on all 27 chosen pairs (0.004) carry the
    source's after-the-fact label.
  The README's "r between 0.10 and 0.23" says "computed after seeing the data" for the same reason. The
  amendment's wording did not ask for this; the source labels the figures so.
- **The 27-pair test-against-screen r is archived, not recomputed.** It needs Kickoff 34's 27 test levels, which are
  not in 34b's archive. The 11-pair figures recompute, because 34b's after-the-fact file carries those 11 test levels.
- **The source's medians** of k_A and k_B (in its after-the-fact file) were not copied. They follow directly from the
  archived k values.

**The scan on the full tree.**

```
$ python tools/scan_secrets.py
identifier scan: clean (94 files)
$ CI=1 python tools/scan_secrets.py
identifier scan: clean (94 files)
```

The tree has 100 tracked files; the 6 PNG diagrams are binary and skipped. The source report uses W4 once, and it
was not copied. The scan finds none of the seven words in the copied files.

**The README.**
- **Findings.** A new finding 2: the map exists on a second vendor's chip, within one job. The old findings 2 to 4
  are now 3 to 5. "All four findings" is now "All five".
- **The persistence question** now covers both platforms:
  - ibm_fez, r = 0.68 over ten hours;
  - Rigetti through Open Quantum, 0.10 to 0.23 between runs and 0.93 within a job;
  - the two ordinary causes, placement and drift, and that the data cannot separate them;
  - the sentence that the difference is between the platforms' placement records, not the vendors' machines or
    products;
  - Kickoff 35 still running.
- **The second-vendor item** under "What it has not shown" became the question the capped rule cannot answer.
- **Limits.** "Two processors, one day" became "Three processors, one day".
- **The Open Quantum line** was added to the extras paragraph, to the adapter's docstring and to `docs/index.md`
  section 5.
- **New section** "How the results were made: kickoffs". It has the brief's contents, the four practices, the Kickoff
  36 line, diagram 6, the table of Kickoffs 31 to 36, the one sentence on the kickoff texts, and the credit line as
  given.
- **Placement, and a move.** The amendment places the new section after the findings and before installation. In
  this README, installation came before the findings. So "Install and try it" moved down, below the new section. The
  order is now: the findings, Limits, kickoffs, then installation. I read Limits as part of the findings. **This
  reorders the README and needs the author's look.**
- **The name line is unchanged**, as section 4 asks. The earlier version of A2 was never applied here, so nothing
  needed restoring. A test now checks the line word for word.
- **Related updates.** `docs/index.md` sections 7 and 8, `data/README.md` and `CHANGELOG.md` were updated to match.

**Diagram 6** (`docs/diagrams/kickoff.svg`, PNG beside it, made by `docs/make_diagrams.py`):
- the seven steps as a vertical timeline, with one line under each;
- a note on amendments below;
- alt text in the README.

The first draft was a horizontal row. It overlapped, and the author found it crowded. It was redrawn vertically, with
one short line per step. Regenerating left the other five diagrams byte-identical.

**After the amendment:** 184 tests pass, Ruff is clean, `data/SHA256SUMS` covers 21 files, and the acceptance table
covers 15 cases, all within 10⁻⁶.

**Not in this amendment, and not done:**
- merging;
- making the repository public;
- turning on signing;
- any provider submission;
- the Kickoff 35 data;
- publishing kickoff texts or sealed predictions.

## 12. Amendment A3: fixes from the independent review

**The review.** An OpenAI Codex agent reviewed commit `a982814` (A1 applied, A2 not yet) against the rubric. Its
marks were 30 PASS, 8 FAIL and 3 CANNOT CHECK. Its report and the three probe checks were read from its hand-back
archive, outside the repository. Every core number still reproduces after the fixes (the acceptance table, 15 cases,
all within 10⁻⁶).

**Where this landed.** Pull request #1 was merged into `main` at 23:44 UTC on 5 October, before A2 was applied. A2
and A3 are therefore on a new branch, `feat/amendments-a2-a3`, in a new pull request into `main`, at the author's
instruction (the amendment says #1). Nothing is merged.

**Each finding, what changed, and the test that now covers it.**

| review ID | finding | what was changed | test |
|---|---|---|---|
| E2 (Major) | a backend's public `submit()` bypassed the submit-once guard | `GuardedSubmit` in `backends/base.py`: on IBM and Open Quantum the public `submit()` is the guard (ledger record before sending, a repeat refused unless `allow_resubmit=True`, the override logged), and the raw send is the private `_send()`. The simulators keep a direct `submit()`, and their docstrings say why. The README's "a job already sent once is refused" now names the library as well as the CLI. | `test_ibm_fake.py::test_the_public_submit_is_the_guard`, `test_openquantum_recorded.py::test_the_public_submit_is_the_guard`; the CLI and `submit_once` tests unchanged and passing |
| E3 (Major) | Open Quantum: budgets did not add up across waves; a cached quote was trusted at send time | `_preflight`, run immediately before sending. It re-reads the balance and every task's preparation, then checks five things: the quote's own tests; the quote's age (10 minutes at most); each task's plan and price; the ledger's reservations plus this job against the budget; and the balance after against the floor. Any failure refuses the send and names the check (logged as "refused", not as a send). A passing job's credits are reserved in the ledger before sending; a failed send keeps its reservation; a fetch settles it. | `test_two_waves_against_a_budget_that_fits_one`, `test_the_balance_is_read_again_at_send_time`, `test_an_expired_quote_is_refused`, `test_a_price_change_after_the_quote_is_refused`, `test_a_failed_send_keeps_its_reservation_until_a_fetch_settles_it`, `test_a_fetch_settles_the_reservation` |
| E3, IBM part (passed) | the cap and the unreadable-usage checks | kept as they were; the public `submit()` now reaches them through the guard | `test_cap_refuses_before_anything_is_sent`, `test_no_usage_no_submission`, `test_snapshot_service_never_submits` |
| F1, scope | "every pair at once" | the README's opening, the pipeline's alt text and the pipeline diagram now say: on a set of non-overlapping qubit pairs at once (27 in the published runs); every coupler can be covered in a few rounds. `MapJob`'s docstring says the same. | README wording |
| F1, cause | "the share belongs to the pair's own gate" | Kickoff 32's finding is now "The gap between the best and worst pairs persisted when their neighbours were idle", with the sentence on what it rules out and what it does not separate. THE GATE stays as the sealed rule's name, explained as "not explained by the tested neighbours"; the kickoffs table's question and verdict say the same. | README wording |
| F1, timing | rules and predictions "fixed" or "sealed" before the data, with no records in the release | each such statement (the opening, the pipeline's paragraph, alt text and diagram note, finding 2's leave-one-out, and A2's kickoff section) now says "according to the author's dated records, which are not part of this release". Added: from this release on, new commitments can be checked by anyone with `manacitra seal` and, once signing is on, a public timestamp; the published runs cannot be checked that way. `docs/index.md` section 3 carries the same qualifier. | README wording |
| F1, status | "running" and "under way" undated | Kickoff 35 is "running as of 6 October 2026" (the open question, the kickoffs table, the pipeline diagram). The Rigetti line has been a finding since A2. | README wording |
| F1, workflow | the pipeline implied the verdict gates selection and Manacitra runs the user's job | the README says what each step does: `manacitra pick` ranks pairs from a map, does not check the verdict, and warns; Manacitra does not run your job. In the pipeline diagram, Run is drawn dashed, as "Run (yours)". `pick` now prints a warning on stderr when the verdict is not DIAGNOSTIC or MAP PRESENT. | `test_cli.py::test_pick_warns_when_the_verdict_is_not_usable`, `test_pick_is_quiet_on_a_usable_map` |
| F1, pinning (the review's qualifications) | the pinning rationale was only in this report | two sentences in `docs/index.md` section 1: why the circuits are pinned, and that they cannot be shown gate-for-gate identical to the circuits sent in Kickoffs 31 to 33 | documentation |
| F1, finding 5 | "every number … to a test" was broader than the tests | narrowed in the README and `docs/index.md` to: every measured statistic in the README is checked by a test; times, ranges and counts are taken from the data files and listed in `tests/test_readme_numbers.py`. This report never made the broader claim. New assertions cover the displayed metadata. | `test_every_ibm_run_time_shown` (7 cases), `test_the_rigetti_times_shown`, `test_the_payoff_prior_is_about_two_hours_older`, `test_the_published_score_range_on_the_chip_map`, `test_the_isolation_group_sizes`, `test_finding_2_the_second_vendor` |
| F1, times | the data index truncated 12:36:54 to 12:36, while the README rounded it to 12:37 | one convention everywhere: the nearest minute | the same time tests |
| E5 (Blocker under the rubric) | the public bot address `41898282+github-actions[bot]@users.noreply.github.com` appears twice | kept, and allow-listed in `tools/scan_patterns.py` as that exact string, with a comment. The scan had passed only because its email pattern stopped at `]`, so it never saw the address. The pattern now reads brackets, so any other bracketed address is caught, and the allow-list carries the policy. The DCO test's address, split in two before, is now written whole. | `test_scan.py::test_the_bot_address_is_allowed_and_nothing_else` |
| A5 (Minor) | metadata overclaimed "every file" | each JSON's `meta` carries six fields (processor, provider, kickoff, utc, shots per circuit, sources), with "not applicable" where a field does not apply. The coupling maps carry the snapshot (qiskit-ibm-runtime 0.50.0, `FakeFez` and `FakeKingston`), the SHA-256 of each snapshot's `conf_*.json`, and the extraction time: they were re-extracted at 00:41:38 UTC on 6 October, with edges identical to those first committed. `data/README.md` describes the fields by kind. Only `meta` changed in the IBM and simulated files. | `test_data_meta.py` (39 tests) |
| G2 (Minor) | the chip map encoded values by shade alone | the measured pairs are drawn thicker the better they are, on both maps, and the main map numbers each pair by its rank. `docs/diagrams/chip-map-table.md`, generated with the diagram, lists rank, pair, k, x and rank by x, and the README's caption links to it. The alt text says so. | `test_the_chip_map_table_matches_the_data` |
| H2 (Minor) | missing headers | the short header added to `src/manacitra/backends/__init__.py`, `.githooks/pre-commit` (after the shebang) and the three workflow files | `test_headers.py` (every Python file, the hook and the workflows) |
| H3 (Minor) | NOTICE omitted requests and PLY | requests (Apache 2.0) and PLY (BSD 3-Clause) added. So that the test can cover every package `pyproject.toml` declares, NOTICE also lists the build and development tools (setuptools, wheel, pytest, ruff; MIT), under their own heading. | `test_notice.py` |
| A2 note (portability) | the `git check-ignore` seal test failed outside a git repository | it skips, with its reason, outside a git work tree. Checked on a `git archive` extraction: 8 passed, 1 skipped. | `test_seal.py::test_the_seals_folder_is_ignored_by_git` |
| B6 (passed; the interpretation) | a permutation p of zero reported as 0 | zero exceedances is reported as "p < 1/N (0 of N)", and other values as "p = … (k of N)" (`stats.format_p`). This covers the verdict printout and the acceptance table. The archived values are unchanged, and the rows above in sections 2 and 11 are shown in the new form. | `test_stats.py::test_a_permutation_p_of_zero_is_reported_as_a_bound` |

**The reviewer's fake-service checks, rerun against the fixed code.** These are the reviewer's own calls (its
`probes.py`, the Open Quantum part), with the recorded-shape fake service and each probe given its own ledger:

| probe | at `a982814` | now |
|---|---|---|
| the same eight-task job, `submit()` twice | 16 tasks created, no ledger | 8 created; the second call refused: "this job … was already sent …; pass allow_resubmit … to send it again" |
| two 24-credit waves against a 30-credit budget | 16 tasks, 48 credits of quoted work accepted | 8 created; the second wave refused: "quote test failed: within_budget; budget: 24 reserved + 24 for this job > 30" |
| the balance drops to 0 after the quote, floor 10 | 8 tasks created | none created; refused: "balance floor: balance now 0 - 24 < floor 10" |

**Readings and choices, logged.**
- **IBM and Open Quantum log a refusal differently.** An IBM cap refusal is still logged as an attempt ("sending",
  then "failed"), so a retry needs the override. This is the behaviour the kept tests check. An Open Quantum preflight
  refusal is logged as "refused", which is not a send, and no reservation is made.
- **What the budget counts.** The budget counts every reservation in its scope, settled or not: a settled one was
  spent, and an open one may have been. The scope is provider:processor:job name, so a new run with the same job name
  and ledger shares the budget. The docstring says to give such a run its own ledger or job name. No reservation is
  released automatically.
- **The quote's lifetime of 10 minutes is a local policy.** The platform's own quote lifetime is not known.
- **Not exercised against the network.** Re-reading each preparation uses the SDK's private `_wait_for_preparation`,
  as the quote already did. It is tested only against the fake service.
- **Four displayed times changed** under the nearest-minute rule:
  - ibm_kingston's payoff, 15:22 to 15:23 (README and data index);
  - the Rigetti screen, 18:54 to 18:55;
  - the Rigetti main job, 22:14 to 22:15 (README, the data index, and the notes in the Rigetti files, rebuilt with a
    `utc` field; their counts and analyses are unchanged);
  - in the data index only, ibm_fez's map, 12:36 to 12:37, and the simulated runs, 18:34 to 18:35.
  The Kickoff 34 test task stays 17:01, as its source gives it to the minute.
- **The rubric's three CANNOT CHECK items** are unchanged and still need the network or tools this machine lacks: a
  fresh install (A1), CFF schema validation (H5) and a full licence inventory (H8).

**Two additions to A3, approved by the author on 6 October, before the next review.**

| addition | what was changed | test |
|---|---|---|
| the dataset when it is not beside the source | `archive.data_dir()` looks in three places, in order: `--data` on the command line (`set_data_dir`), then `$MANACITRA_DATA`, then `data/` beside the source (an install from a clone). A folder counts only if it holds `SHA256SUMS`. If none is found, it stops with `DataNotFound`, which says to `git clone` the repository and then install from the clone, or set `MANACITRA_DATA` or `--data`. A wrong folder is named. The command line prints that message and exits 2, and `--data` holds for one command only; a file argument not found as given is looked up inside the dataset. A conftest hook turns `DataNotFound` in a test into a skip with that reason. `data/` stays out of the wheel: it holds only the package and its metadata (checked by building it). The README describes both install routes. | `test_data_location.py`: a clone finds its data; the stop and its wording; the environment variable; a wrong folder; the command line with and without `--data` |
| Open Quantum's SDK versions | `[openquantum]` now requires `openquantum-sdk>=0.4.3,<0.5` and `openquantum-sdk-qiskit>=0.3.3,<0.4`. At import, and again when the service is first created, the adapter checks that the SDK's `SchedulerClient` has `_wait_for_preparation` and `_resolve_organization_id`. If either is missing, it stops with `SDKIncompatible`, naming both methods, the missing one or ones, the version they were checked against, and the install command. With no SDK installed, the import checks nothing, so the adapter's helpers stay usable. | `test_openquantum_recorded.py`: the import stops in a fresh process with a fake SDK that lacks one method, and passes with one that has both; the message when both are missing; the extra's pins |

**Checked in a plain install.** A non-editable install of the working tree, from a fresh export, with every extra:
- it resolved `openquantum-sdk` 0.4.3 and `openquantum-sdk-qiskit` 0.3.3, and `check_sdk()` passes against the real
  SDK;
- with no data: 159 tests pass and 61 skip, each with the dataset's reason, and none fail. Before the addition, 59
  failed;
- with `MANACITRA_DATA` set to the export's `data/`: 257 pass, and 1 skips (the `git check-ignore` test, outside a
  work tree);
- the command line without data exits 2 with the message, and with `--data` gives the verdict; example 2 stops with
  the same message, and runs with `MANACITRA_DATA` set.

**After the amendment:**
- 258 tests pass, and Ruff is clean;
- every pinned circuit is its exact unitary (to 6.7·10⁻¹⁶);
- `data/SHA256SUMS` was regenerated;
- the scan is clean on the full tree (99 files scanned; the PNG diagrams skipped).

**Not in this amendment, and not done:**
- merging;
- making the repository public;
- turning on signing;
- publishing kickoff texts or sealed predictions;
- any provider submission.

## 13. The review's three CANNOT CHECK items, run with the network (6 October 2026)

All of this ran in throwaway environments outside the repository, with Python 3.14.7, the only version on this
machine. Nothing was sent to any provider, and no account was used.

| review ID | check | result |
|---|---|---|
| A1 | a fresh environment, from a `git archive` export of this branch, with `pip install -e ".[ibm,aer,cirq,openquantum,docs,dev]"` from PyPI | **passes.** The install took 24 s. 248 tests pass and 1 is skipped (the `git check-ignore` test, as expected outside a work tree). Ruff is clean. All 15 acceptance cases are within 10⁻⁶. Example 1 runs, and the six diagrams build. CI on the pull request passes on Python 3.11 and 3.13. |
| H5 | `cffconvert --validate -i CITATION.cff` (cffconvert 2.0.0) | **passes**: "Citation metadata are valid according to schema version 1.2.0." |
| H8 | the licence of every installed package, from that full install (`pip-licenses` 5.5.5, run from a separate environment so it is not counted) | **No GPL, LGPL or AGPL package, and none unknown.** The 76 packages are Apache 2.0, BSD, MIT, ISC, PSF or MIT-0/MIT-CMU, with three carrying MPL-2.0 (certifi, tqdm, and part of orjson). MPL-2.0 is file-level copyleft and binds only modified or distributed copies of those files; Manacitra depends on them and does not include them, as NOTICE says. The inventory reads each package's own metadata; it is not a legal review. |

**Found on the way: a plain install has no data.** With `pip install .` (not editable), 59 tests fail with
`FileNotFoundError`. `archive.data_dir()` looks for `data/` beside the source tree, and an installed package has no
`data/`. The README documented only the editable install from a clone, which works. Fixed by the A3 addition in section 12:
a clear stop, `MANACITRA_DATA` and `--data`, and both routes in the README.

**The Open Quantum adapter against the real SDK, offline.** Section 5 listed the real SDK calls as untested without
the network. With `openquantum-sdk` 0.4.3 and `openquantum-sdk-qiskit` 0.3.3 installed, their code was read; no account
was used and no request sent:
- every method the adapter calls exists with the argument names it passes: `get_backend_class`,
  `upload_job_input`, `prepare_job`, `_wait_for_preparation(preparation_id, timeout, interval)`,
  `_resolve_organization_id`, `create_job`, `get_job`, `download_job_output` and `get_credit_balance`;
- every model field it reads or sets exists (`JobPreparationCreate`, `JobCreate`, `JobPreparationResultResponse`,
  `CreditBalanceRead`, `JobRead`, `QuotePlan`, `QueuePriority`);
- `ExecutionPlanType.PUBLIC` and `QueuePriorityType.STANDARD` exist.

**Every call is verified against SDK 0.4.3 offline. The live responses are still untested.** Two of the methods,
`_wait_for_preparation` and `_resolve_organization_id`, are private and may change without notice. The extra is now
limited to the checked versions, and the adapter stops at import if either method is missing (section 12).

## 14. Amendment A4: fixes from the second review (6 October 2026)

**The review.** A second independent review, by an OpenAI Codex agent in run mode, against the rubric as revised on
6 October, of commit `481cb93`. Its marks were 41 PASS, 3 FAIL and 0 CANNOT CHECK, with 258 tests passing. It
reproduced every Section B number with its own code. Its report and probes were read from its hand-back folder,
outside the repository, and are not copied into it.

**Numbering.** The amendment asks for "a section 13, as A3 did for section 12". Section 13 already holds the review's
three CANNOT CHECK items, so this is section 14.

**Every number still reproduces.** That includes every statistic brought under test here for the first time (below).
Nothing in `data/` changed, and all 21 files match `data/SHA256SUMS`.

**Each finding, what changed, and the test that now covers it.**

| review ID | finding | what was changed | test |
|---|---|---|---|
| R1 (Blocker; E2) | the guard's ledger lookup and its reservation were separate, unlocked steps: two callers held after both had read the ledger both sent one job | **One lock around the check.** Every spending path (IBM and Open Quantum, library and command line) goes through `submit_once`, which takes an exclusive lock on `ledger.jsonl.lock` beside the ledger. It uses `fcntl.flock` on POSIX and `msvcrt.locking` on Windows, and each acquisition opens its own descriptor, so the lock holds between processes and between threads. **In order, under the lock:** the ledger is read again from disk; the job hash is checked against earlier sends and open reservations; the backend's `_reserve` does the budget accounting from those entries; the reservation and the "sending" record are written in one write, then flushed and fsynced. The lock is released, and only then is the job sent. **Timeout.** A caller that cannot take the lock within 30 s is refused (`LockTimeout`) and sends nothing. **Durability.** Every ledger write is flushed and fsynced. A last line without its newline (a crash mid-write) is ignored when read and cut off before the next write; any other line that is not JSON stops the read. No new dependency. | `test_guard_concurrency.py`: `test_two_processes_one_job_exactly_one_send`, `test_a_held_lock_refuses_after_the_timeout`, `test_a_crash_after_the_reservation_still_refuses_a_repeat`, `test_an_unfinished_write_is_ignored_and_cut_off`, `test_a_corrupt_line_in_the_middle_stops_the_read`, and `test_the_reviewers_thread_race` (the reviewer's barrier script, adapted to the fake backend in `tests/_fakes.py`) |
| R1, budgets | ledger budgets were not atomic across callers | **Open Quantum:** committed credits are settled charges plus open reservations, as in A3, now read and checked under the lock. **IBM:** the cap check is now the usage read from the provider, plus the estimates of every open IBM reservation, plus this job's estimate, against the cap. The estimate is reserved in the ledger. A fetch that reports the job's charged time settles the reservation. | `test_two_processes_two_jobs_one_open_quantum_budget`, `test_two_processes_two_jobs_one_ibm_cap`; `test_ibm_fake.py`: `test_open_reservations_count_against_the_cap`, `test_a_fetch_without_the_charged_time_settles_nothing` |
| R1, after a failure | — | As A3 said: a reservation from a failed or ambiguous send stays until a fetch settles it, and a repeat needs `allow_resubmit=True` (`--allow-resubmit`). The override is logged with the caller's reason (`reason=`, `--resubmit-reason`); without one, it logs "none given". | `test_a_failed_send_keeps_its_ibm_reservation`, `test_a_resubmission_logs_the_reason`; the A3 Open Quantum tests, unchanged and passing |
| R3 (Major; F1) | the acceptance comparison read only the keys present on both sides and let some missing keys and type changes through; the settling run's `archived.analysis` was never compared | **The inventory.** `tests/expected_fields.json` lists, per acceptance case, every archived field it recomputes, by its path in the data file, with a rename (`"as"`) where the recomputed value sits at another path: 1,055 fields, 38 of them renamed. Every field is compared at 10⁻⁶, and none states its own tolerance. **The exclusions.** `tests/excluded_fields.json` names every other field of every data file, with a one-line reason each (201 entries). **The strict comparison** (`tests/_reproduce.py`) fails when a listed field is missing on either side, its type differs (a number against `None`, a string or a list; a list of another length; a dictionary with other keys), a recomputed number is not finite, or the difference exceeds 10⁻⁶. **The inventory test** fails when a field is in neither file or in both, when a listed or excluded path does not exist, or when an exclusion has no reason. | `test_field_inventory.py` (33 tests); `test_reproduction.py` |
| R3, k29 | the settling analysis, z among it, was not under test | `archive.settle_analysis` recomputes it from the archived P(11) table (the settling run archived no counts), with its decision rule. The case "Kickoff 31 step 0" is renamed "Kickoff 29 settling run and Kickoff 31 step 0". | **It reproduces with a difference of 0.0 on every field**, on both processors: z = 21.75267698823275 (ibm_fez) and 18.24544062466692 (ibm_kingston); verdict SETTLED-DETECTED on both. The ideal values differ by 2.2·10⁻¹⁶. |
| R3, mutations | — | **Four mutations, in memory**, each on one inventoried statistic: set to 999, removed, set to `None`, set to NaN. **Where:** ibm_fez's settling run (z), ibm_kingston's Kickoff 31 leave-one-out (r_AB), ibm_fez's Kickoff 33 shots-resampled interval, and Rigetti's r_AB. **Result:** each mutation fails the comparison and names the field. The files on disk are hashed before and after each test and never change. **End to end:** two more tests mutate the loaded record and rerun the whole case from the data, as the reviewer's probe did. | `test_a_mutated_statistic_fails_the_comparison` (16 cases), `test_the_reviewers_probe_end_to_end` (2), `test_the_comparison_is_strict` (9), `test_the_comparison_reports_a_missing_key_and_a_type_change` |
| R3, prose | README:43 and CONTRIBUTING claimed "every archived statistic" | **README and CONTRIBUTING.** Both now say: "Every statistic listed in `tests/expected_fields.json` is recomputed from the archived counts and compared at 10⁻⁶. Fields that cannot be recomputed from this release are named, with reasons, in `tests/excluded_fields.json`." The A3 wording on README numbers is kept. **Elsewhere:** the same narrowing is in `docs/index.md` section 7, the CHANGELOG and `test_reproduction.py`'s docstring. Section 0's summary line in this report keeps its words, with a dated note that this amendment narrows it. | wording |
| R2 (Blocker under the rubric; E5) | the reviewed zip shipped the working `.git`: reflogs, and 15 unreachable commit objects | **No history is rewritten**, by the author's ruling of 6 October: public authorship identities in git metadata are allowed. **The archive script.** `tools/make_review_archive.sh` makes a fresh `git clone --no-local --single-branch --branch <branch>`. It then removes the clone's own traces: the remote, a local path; the remote-tracking refs; and every reflog, which would name whoever cloned and the path cloned from. It runs both scans, and stops without writing anything on a finding. Only then does it zip the clone and write the zip's SHA-256 beside it. **Documentation:** `CONTRIBUTING.md`, under "Independent review". | **The script on `94f1928`:** 30 reachable commits; one ref; no reflog; no remote; 0 unreachable objects (`git fsck --unreachable --no-reflogs` in the extracted archive); no local path anywhere in its `.git`. Both scans are clean. The zip's SHA-256 was `7fbb9a37…77c3`. It is a check of the script, not the archive for the re-review: that one is made on the commit to be reviewed. |
| R2, the scan | — | **What it reads.** `tools/scan_secrets.py --git` reads the author, the committer and every address in the message of every commit reachable from any ref. It reports any address not approved for its role. **The approved list.** It is in `tools/scan_patterns.py` (`GIT_IDENTITIES`), written as escaped regular expressions so the tree scan does not match it: the author's public address as author, committer and in `Signed-off-by:`; the assistant's no-reply address in `Co-Authored-By:` only; GitHub's no-reply address as committer. **Unchanged:** the default tree scan. | `test_scan.py`: `test_the_approved_identities_pass_in_their_roles`, `test_anything_else_is_a_finding` (8 cases), `test_this_repository_has_only_approved_identities`, `test_the_approved_list_carries_no_address_the_tree_scan_would_match`. On this repository at `94f1928`: clean, 30 reachable commits. |

**What R3 brought under test for the first time, all reproducing.** 9,905 values in the 15 cases, the largest
difference 1.9·10⁻⁷ (before: 2,992 numeric values, through the lenient comparison). New, beside the settling runs:

- Kickoff 31: the leave-one-out (`archived/robustness`, by `verdicts.leave_one_out`), the hours since the settling
  run, the settling run's time, and the per-circuit P(11) table.
- Kickoff 32: each test pair's group, its four levels and its shots, ibm_kingston's line for pair 16-23, the selection's
  k_A and k_B from Kickoff 31's map, and the per-circuit P(11) table.
- Kickoff 33: the per-circuit scores with readout correction, the measured distributions, P(11) of A without and with
  the offset, the predictors, the shots-resampled 90% intervals, and the hours since Kickoff 32's job and its ID.
- Kickoff 36: each arm's per-circuit P(11) table, and arm 2's correlations of k_A and k_B with the planted error.
- Kickoff 34b: the bit-order check, the two waves' levels, the dead-pair filter's excluded pairs, the screen's pair
  rule applied again to its L_s (passing, taken, the counts, the 27 pairs), the screen's L_s on the 11 shared pairs,
  and whether the test run's low pairs stayed below 0.5 in the screen.

**The reviewer's probes, rerun against the fixed code.** Both scripts were copied, byte for byte (SHA-256
`e91988f7…1cdc` and `bec820a0…6c25`), with their relative paths pointed at this checkout.

`adversarial.py`, the thread race. At `481cb93` it reported `{"sends": 2, "distinct_job_hashes": 1,
"override_flags": [false, false]}`.
- **Unmodified, it now stops at its concurrent step.** Its earlier sections complete: the four verdict cases give
  NOISE, NOISE, DIAGNOSTIC and MAP PRESENT, there are 256 map and 72 payoff boundary checks, and the sequential guard
  gives `{"sends": 2, "override_flags": [false, true]}`. Then line 71 (`f.result()`) raises:
  `ResubmitRefused: refused: this job (hash 06771dba88d2) was already sent at 2026-10-06T02:53:20Z; its reservation
  from 2026-10-06T02:53:20Z (no amount) is open; pass allow_resubmit (CLI: --allow-resubmit) to send it again`.
- **With that one line changed** to collect each thread's exception instead of raising, it reports:
  `{"outcomes": ["ResubmitRefused", "sent"], "sends": 1, "distinct_job_hashes": 1, "override_flags": [false]}`.
  Its ledger holds one "reserved", one "sending" and one "sent".
- **Across processes as well.** The same race, run in two processes against the reviewed commit, sent twice; against
  the fix it sends once.

`coverage_probe.py`, the z mutation. At `481cb93` it reported `"acceptance_rows_and_diffs_unchanged": true`,
33 leaves compared, worst difference 0.0. Now:

```json
{"missing_key": [[0.0, ".checked"], [Infinity, ".omitted (missing on the recomputed side)"]],
 "numeric_changed_to_none": [[0.0, ".checked"], [Infinity, ".omitted (type: recomputed None, archived number)"]],
 "archived_path": "ibm_fez/k29-settle.json: archived.analysis.z", "original_z": 21.75267698823275,
 "mutated_in_memory_z": 999, "acceptance_rows_and_diffs_unchanged": false, "compared_leaves": 157,
 "worst_difference": 977.2473230117672}
```

**The excluded fields and their reasons** (`tests/excluded_fields.json`, 201 entries, grouped here by reason).

| reason | fields (in which files) |
|---|---|
| record metadata (provenance, sources, identifiers, descriptions), not a statistic | `meta` (all 19 files) |
| the provider's job times, record metadata; the hours between runs are recomputed from them where archived | `timestamps` (the 8 IBM runs) |
| the provider's usage record for the job, metadata | `usage` (the 8 IBM runs) |
| input: the archived counts, from which the statistics are recomputed | `counts` (10 files) |
| input: the pairs, the circuit order, the halves, the plan, the coupling map | `pairs`, `order`, `order35`, `halves`, `plan`, `edges`, `rounds`, the selection's pairs, groups and dense pairs, Rigetti's 11 shared pairs and two dropped pairs, the screen's candidate pairs and edge indices |
| input: the provider's published figures at submission, read from the provider | `published_at_submission`; the settling runs' `x` |
| input: the settling run archived no counts; this P(11) table is what its analysis is recomputed from | `k29-settle.json: per_circuit_P11` (both) |
| a copy of another field, not a statistic | `k29-settle.json: archived/k31_baseline/x`; `k31-map.json: archived/analysis/S4/calibration_last_update_at_submission`; `k36-persistence.json: arm1_verdict` |
| metadata: the provider's calibration date; a note that no calibration snapshot was returned | `k31-map.json: calibration`; Rigetti `calibration_snapshot(s)` |
| a record of the provider's transpiler at submission; the transpiled circuits as sent are not in this release | `transpile_checks` (Kickoff 31 and 33, both processors) |
| the selection's checks and records, made on the coupling map before the run | `k32-isolation.json: selection/group_balance`, `distance_checks`, `all_distance_checks_ok`, `replacements` |
| a note or definition in words, not a statistic | Rigetti: `L_s_definition`, `pair_rule/rule`, the descriptive notes, `fixed`, `pairs`, `L_main`, `definition`, `label`, `program_widths`, `archived/analysis/S3`, `archived/robustness/note`; persistence: `layout_note`, `layout`, `x_rule`, `seeds`, and the original `rule`'s wording (its verdict is compared); the arms' `model` and `seeds` |
| needs the screening run's counts, which are not in this release (only its L_s per candidate is) | `screen.json: bit_order_check`, `pair_rule/candidates/[*]/L_s` (the pair rule is recomputed from these) |
| needs Kickoff 34's test run, whose levels are in this release only for the 11 shared pairs | `main.json: …/test_vs_screen_27_test_pairs/r`; the shared pairs' `test_17_01` levels (an input) |
| input: the simulated days, their seeds and scrambles, the arms' noise models, numbers and published scores | persistence `static/days`, `scrambled/days`, `day_seeds`, `scramble`, `shots_per_circuit`, `noise_source_arm`; the arms' `arm`, `pairs`, `x` |
| the simulation's ground truth, from the noise model without shot noise; not a statistic of the archived counts, and not recomputed by the acceptance suite | the arms' `exact_P_per_variant`, `exact_k_no_shot_noise`, `exact_sd_kA_no_shot_noise`, `exact_r_kA_x_no_shot_noise` |
| the planted map's design, computed from the noise-free model before the simulated runs; the planted model is tested in `tests/test_simulator.py` | `k36-planted.json`, every field but `meta` and the planted errors themselves (an input) |
| input: Kickoff 33's workload, drawn from its seed; checked against a fresh draw by `tests/test_workload.py` | `k33-workload.json: unitaries`, `circuits/[*]/ideal` |
| a noise-free check of the workload's synthesis at design time; `tests/test_workload.py` checks the same property | `k33-workload.json: circuits/[*]/synthesised_noise_free`, `W_noise_free`, `max_abs_1_minus_W_noise_free` |

**Readings and choices, logged.**
- **A recorded reversal: an IBM cap refusal is now "refused", not a send.** A3 logged a cap refusal as "sending" then
  "failed", so that a retry needed the override; section 12 listed this as a difference between IBM and Open
  Quantum. With the cap checked under the lock before anything is reserved, both providers now log a refusal before
  sending the same way, and a job refused at the cap goes without the override once the usage allows it.
  `test_cap_refuses_before_anything_is_sent` was changed to say so.
- **What runs before the lock.** The provider's reads run before the lock (`_preflight`), so the lock never spans a
  network call: IBM's usage and the transpile checks; Open Quantum's quote, preparations, balance and earlier wave.
  Only the accounting against the ledger runs under it (`_reserve`). A refusal from either is logged as "refused".
- **The Open Quantum balance floor** uses the balance read before the lock and, as in A3, does not subtract other
  open reservations. The budget does count them. To bound concurrent spending, set `budget_credits`.
- **IBM reservations share one scope, `ibm`.** The usage window is the account's, across processors. Several accounts
  sharing one ledger would count each other's reservations, which errs toward refusing.
- **A reservation whose send failed, with no job created, never settles by itself**, because there is nothing to
  fetch. As A3 specified, it keeps counting against the cap or the budget in that ledger. A logged way to release
  one by hand is not in this amendment.
- **After the send.** If the lock cannot be taken to write the "sent" or "failed" record, the record is printed
  rather than lost. The reservation written before the send already refuses a repeat.
- **Not run on Windows.** The `msvcrt.locking` path has not been run: this machine is macOS, and CI runs Linux.
- **The settling analysis's formula.** It was read from the runner's script for the settling runs, outside the
  repository. That script's hash on disk differs from the one recorded in the ibm_fez file (`7ccce2…`): it is the
  later copy for ibm_kingston, whose predictions note says it kept the same decision rule. The formula reproduces
  every archived field on both processors with a difference of 0.0.
- **The bit-order check's formula.** It was read from Kickoff 34b's script, whose hash matches the one recorded in
  `main.json` (`5678d9…`). Its `ideal` differs by 1.9·10⁻⁷, within 10⁻⁶: the script computed it from six-place
  constants, and the package from the exact unitary.
- **Kickoff 32's analysis takes Kickoff 31's k_A from the archived file**, as before; the Kickoff 31 case compares
  that k_A with its recomputation.
- **What `excluded_fields.json` holds, for the author's ruling.** The prescribed sentence names fields "that cannot
  be recomputed from this release". To make the inventory total, the file also holds inputs and metadata. It also
  holds three groups this release could recompute in principle and does not: the simulated arms' ground truth, the
  planted map's design, and the workload's noise-free check. Each says so in its reason. Whether to bring them under
  test, or keep them excluded, is the author's call.
- **The GitHub Actions bot is not approved as a git identity.** The rubric's E5 approves it "in workflows and the
  sign-off checker", so the `--git` scan approves it in no git role. Once signing is on, the workflow's own commits
  would be findings unless the list adds it as their author and committer. That needs a ruling before signing is
  turned on.
- **New package functions.**
  - New: `archive.settle_analysis`, `archive.isolation_p11`, `archive.bit_order_check`, `archive.screen_pair_rule`
    and `circuits.ideal_exact`.
  - More fields from existing functions: `archive.isolation_analysis` (each row's group, levels and shots),
    `archive.payoff_from_record` (scores, distributions, levels, predictors) and `archive.rigetti_map` (the bit-order
    check and the wave levels).
- **The date.** The amendment is dated 6 October. This machine's local date was still 5 October when the work began;
  the ledger times above are already 6 October in UTC.

**After the amendment:**
- 314 tests pass (258 before; 56 new), and Ruff is clean;
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit (30 at
  `94f1928`, before this report's commit);
- nothing in `data/` changed, and `data/SHA256SUMS` still matches.

**Not in this amendment, and not done:**
- merging;
- making the repository public;
- turning on signing;
- rewriting git history;
- publishing kickoff texts or sealed predictions;
- any provider submission.

## 15. Amendment A5: the Kickoff 37 result (6 October 2026)

**The source, checked before anything was copied.** The hand-back folder's `SHA256SUMS` passes on all 39 files. The
archive's SHA-256 is `f4d3e6d7351f…ee50`, as the amendment states and as its `.sha256` file records. The archive,
unpacked into a scratch folder, is identical to the folder. The folder was only read.

**What was copied** into `data/rigetti_cepheus_1_108q/`:

| file | contents |
|---|---|
| `k37-placement.json` | the pairs of each program (P27: 27 pairs on 54 qubits; P53: 53 pairs on 106 qubits); the bit reading, with n = 54 or 106; the label, wave, task and program of each task; the raw counts of all six tasks, as bitstring-to-count tables, each summing to 8000; each task's P(11) per pair; and, under `archived`, untouched from `results-37.json`: the measures (Pearson and Spearman, and the two correlations behind each d), the verdict with its conditions, the Spearman reading and the A1 and A2 readings, the gap, the completion order, and the descriptive lines (against Kickoff 34b, and the crowding lean) |
| `k37-after-the-fact.json` | `after-the-fact-37.json`'s checks, labelled "computed after seeing the data, outside the verdict", with the source's own label kept in `meta` |
| `k37-P27-A-no.qasm`, `k37-P53-A-no.qasm` | the two programs as sent, byte for byte (see below) |

Each JSON file's `meta` gives the processor ("Rigetti Cepheus-1-108Q, through Open Quantum, Public plan"), the UTC
creation and completion time of every task, 8000 shots per task, "Kickoff 37" as the source, each source file's
SHA-256, the archive's and the script's SHA-256, and the line on the second wave as the amendment words it.
`k37-placement.json`'s `meta` also gives the two programs' SHA-256 values (`81e1e149…` and `d312052a…`, Kickoff 34b's
`01-A-no.qasm` and `screen-A-no.qasm`).

**The programs.** The amendment says to leave them out "unless the identifier scan passes on them". It passed on both
(`tools/scan_secrets.py` on the two files: clean), so they are copied. If the clause was meant only to permit this,
not to ask for it, removing them is two files, two index rows and two checksum lines.

**What was left out:** the task IDs (and the task names); the credit balances, quotes and cost record; the raw
provider records and the platform's processed copies; the preparations; the target reads; the runner's sealed
predictions, its report and its plot; the run log; the reproduction file and the program check file (their results
are recorded above and in `meta`); and the per-task spread table in `results-37.json` (mean level, between-pair SD,
shot-noise SD), which the amendment's list does not name. The report's carried sentence is not copied; no file in
`data/` contains it.

**The inventory.** Two new acceptance cases, "Kickoff 37, Rigetti Cepheus-1-108Q" and "Kickoff 37, after the fact".

- `tests/expected_fields.json`: 86 fields of `k37-placement.json` (the six P(11) tables, every measure, every verdict
  field including the readings' text, the gap's seconds, minutes, midpoint gap and short-gap flag, the completion
  order, the four lines against Kickoff 34b and every crowding-lean field) and 65 of `k37-after-the-fact.json` (every
  field but the three below). No field is renamed.
- `tests/excluded_fields.json`, 10 entries:

| file | path | reason |
|---|---|---|
| `k37-placement.json` | `meta` | record metadata; the gap and the run order are recomputed from the task times in it |
| | `programs` | input: each program's pairs and size |
| | `bit_order` | a definition in words |
| | `tasks` | input: label, wave, task and program of each task |
| | `counts` | input: the counts the statistics are recomputed from |
| | `archived/gap/definition` | a definition in words |
| | `archived/descriptive/crowding_lean/note` | a note in words |
| `k37-after-the-fact.json` | `meta` | record metadata |
| | `label` | a note in words |
| | `selection_note` | a note in words; its two SDs (0.039 and 0.042) are checked at its rounding by `test_k37_selection_note_sds` |

**The recompute.** `archive.placement_or_drift` recomputes Kickoff 37 from `k37-placement.json`'s counts and task
times, with `main.json` and `screen.json` for the lines against Kickoff 34b. `archive.placement_rule` is the rule, with
its thresholds fixed as module constants (control ≥ 0.7; W: both d < 0.4; N: both d ≥ 0.7; T: both t < 0.4; S: both
t ≥ 0.7; short gap under 60 minutes). It sits in its own section of `archive.py`, after Kickoff 34b's, and like
`settle_analysis` it recomputes one archived run's own rule: no new verdict in `verdicts.py`, no new command. The
amendment's "beside settle_analysis" was read as "in the same way as"; the function is not next to it in the file.

**Reproduction.** Every listed field, compared strictly: 380 values in `k37-placement.json` and 80 in
`k37-after-the-fact.json`, the largest difference 0.0 in both.

| statistic | archived | recomputed | amendment |
|---|---|---|---|
| each task's P(11), 6 tasks | | difference 0.0 | at 10⁻⁶ |
| c_1 | 0.9983836521792997 | the same | 0.998384 |
| c_2 | 0.997482026465647 | the same | 0.997482 |
| d_1 | 0.06899004265600006 | the same | 0.068990 |
| d_2 | −0.2521745164008942 | the same | −0.252175 |
| t27 | 0.9680385015171348 | the same | 0.968 |
| t53 | 0.7584356165289697 | the same | 0.758 |
| gap | 32,950 s (549.17 min) | the same, from the completion times in `meta` (11:31:39 minus 02:22:29) | 9 h 09 min |
| verdict | PLACEMENT; W and S true, N and T false | the same, from the fixed thresholds | PLACEMENT |
| wave 1 P27 against 34b's main-job "A no" levels (the mean of its four identical tasks, from `main.json`'s counts), 27 pairs | 0.98877 | the same | 0.989 |
| wave 1 P53 against 34b's screen levels (`screen.json`), 53 pairs | 0.97595 | the same | 0.976 |

The Spearman values, the two lines beside them (against 34b's first "A no" task alone, 0.947; on the 27 shared pairs
of the screen, 0.850), the completion order, the crowding lean and every after-the-fact check also reproduce with a
difference of 0.0. `test_k37_as_amendment_a5_states_it` checks the amendment's figures at its stated precision, and
`test_the_placement_rule_at_its_thresholds` checks each verdict of the rule at its boundaries. No number failed to
reproduce.

**The mutation test.** `archived/measures/d_2/pearson` in `k37-placement.json` joins the mutation list in
`tests/test_field_inventory.py`. Set in memory to 999, removed, set to None or set to NaN, it fails the comparison,
which names the field; the files on disk are unchanged (4 tests).

**README lines changed**, as the amendment words them:
1. the findings' opening line: "The findings come from runs on 5 and 6 October 2026.";
2. finding 6, after finding 5;
3. finding 2: the sentence on the five excluded pairs, after the dead-pair sentence;
4. "How long a map lasts": the Rigetti sentences replaced (the placement-records sentence and the Kickoff 35 and 36
   sentences kept);
5. the new "has not shown" bullet on why the program matters;
6. the Open Quantum guidance, in the extras paragraph, with the verbatim-mode sentence kept after it;
7. Limits: "Three processors, two days", ending "on 5 and 6 October 2026.";
8. the kickoffs table's row for 37, after 36; Kickoff 35's row unchanged.

**The README tests.** Seven new tests in `tests/test_readme_numbers.py` check every new number and time against the
data at the README's rounding, with times to the nearest minute: the waves' 00:45 to 02:22 and 11:31 to 11:35 UTC (the
first creation to the last completion of each wave); the second wave's completions within 3 minutes; 0.997 to 0.998,
0.97 and 0.76, 0.99 and 0.98, 0.07 and −0.25; PLACEMENT; the 9-hour gap; the five excluded pairs at 0.70 to 0.84
under the screen program (the same five pairs as Kickoff 34b's dead-pair filter); the dates; the table row; and the
new guidance. Two earlier tests were changed because the README no longer shows what they checked: the screen's and
the test task's times (18:55 and 17:01 UTC) left with the replaced sentences, so `test_the_rigetti_times_shown` now
checks only the main job's, and the test of the 0.10 to 0.23 and 0.93 lines is renamed `test_kickoff_34b_across_runs`
(those lines are still shown in `docs/index.md`).

**Other files changed to match.**
- `data/README.md`: the index rows for the two new files; the programs; the date line; the Kickoff 37 counts format;
  and what was left out.
- `data/SHA256SUMS`: rewritten, 25 files; `--check` passes.
- The adapter's docs (`docs/index.md`, section 5, and `backends/openquantum.py`'s docstring): the same guidance
  sentence, replacing "use a map only within the job that measured it". `docs/index.md` also gains a Kickoff 37 row
  in its reproduction table, and its "Lived facts" line now says 5 and 6 October.
- `tests/test_data_meta.py`: a run record's UTC may now start with 2026-10-06 as well as 2026-10-05.
- `CHANGELOG.md`: the dataset line names Kickoff 37.

**Scans.**
- The identifier scan on the full tree: clean (110 files).
- The git identity scan (`--git`): clean on every reachable commit (32 at `983bd8c`, before this amendment's
  commits).

**Readings for the author's ruling.** Each names a checkable difference. The text was written as the amendment gives
it; nothing here was changed on my own reading.
- **"Over a day."** The README's "a fixed program's pair levels held over about 9 hours and over a day (Kickoff 37)"
  rests on the lines against Kickoff 34b. Those compare wave 1 (completions 01:24 to 02:22 UTC, 6 October) with
  34b's screen (completed 18:55 UTC) and main job (22:15 to 22:29 UTC) on 5 October: about 3 to 7.5 hours apart,
  across a change of date. The longest gap over which a program's levels were compared is 9 h 09 min, between
  Kickoff 37's own waves. "The day before", in finding 6, is right as a calendar date.
- **"Each program agreed with itself: r = 0.997 to 0.998 minutes apart."** Only the 27-pair program ran twice in a
  wave; the 53-pair program ran once per wave, so it has no minutes-apart repeat. Its self-agreement is t53 = 0.76
  across the waves and 0.98 against 34b.
- **The adapter's docs keep the Kickoff 34b sentence** after the new guidance: levels held within a job (r = 0.93)
  "but not between runs a few hours apart". It is still a true record of 34b, but it now sits next to Kickoff 37's
  finding that those runs differed in program, not only in time.

**After the amendment:**
- 340 tests pass (314 before; 26 new), and Ruff is clean;
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit;
- `data/SHA256SUMS` matches every file.

**Not in this amendment, and not done:**
- Kickoff 35's data;
- Kickoff 38;
- merging, making the repository public, or turning on signing;
- any provider submission.

## 16. Amendment A6: fixes from the third review (6 October 2026)

**The review.** A third independent review, by an OpenAI Codex agent in offline run mode, of commit `983bd8c` (the A4
commit). Its marks were 38 PASS, 3 FAIL and 3 CANNOT CHECK, with 314 tests passing. The three CANNOT CHECK items
(fresh install, CITATION validation, the licences of the Open Quantum extras) needed the network, which the reviewer
did not have; section 13 covers them from a networked run. Its report and probes were read from its hand-back folder,
outside the repository. Only `balance_race.py` was taken from it, adapted into `tests/`; its SHA-256,
`78c3ee19…0600`, matches the folder's `SHA256SUMS`.

**Line numbers.** The amendment cites `openquantum.py` lines 487 to 495 and 497 to 504, from the reviewed commit. At
`73b570c` (after A5's docstring lines) the same code was at 487 to 496 and 498 to 505.

**Every number still reproduces.** The full suite passes, the acceptance cases among it. Nothing in `data/` changed,
and `data/SHA256SUMS` matches every file.

**Each finding, what changed, and the test that now covers it.**

| review ID | finding | what was changed | test |
|---|---|---|---|
| E3 (Major) | Open Quantum's balance floor was checked in `_preflight`, before the lock, and `_reserve` never counted open reservations against it. Two processes, each reading a balance of 122 credits, each sent a wave of 24 against a floor of 90, leaving 74 | **The rule** (module docstring of `backends/base.py`; `docs/index.md` section 6): every spending check on a shared quantity (an account balance, a run budget, a usage cap) is decided in `_reserve`, under the ledger's lock, against every open reservation that draws on that quantity. A check made before the lock is only an early refusal. **The floor, under the lock:** the balance read in `_preflight`, less the credits of every open reservation on the same account, less this job's quote, must stay at or above the floor. A refusal names each open reservation it counted (job hash, credits, time reserved). **No double counting in the unsafe direction:** an open reservation is counted until a fetch settles it, even if its charge may already show in the balance; the docstrings of `base.py` and `OpenQuantumBackend` say so. **The account** is the saved account's name; the ledger records it as a hash (`account_scope`), and each reservation now carries it. **The early checks:** the quote's `balance_after_at_least_floor` test now counts open reservations too, read without the lock. `_preflight` no longer checks the floor, because the deciding check follows it at once with the same balance, and two checks would have given the same refusal twice | `test_guard_concurrency.py`: `test_two_processes_one_open_quantum_balance_floor` (the reviewer's race: one sends, the other is refused with the floor and the counted reservation named) and `test_the_reviewers_balance_race` (`balance_race.py`, adapted; its worker is `balance_race_worker` in `tests/_fakes.py`, beside A4's thread race). `test_openquantum_recorded.py`: `test_a_settled_reservation_no_longer_counts_against_the_floor`, `test_open_reservations_on_the_account_count_against_the_floor`, `test_the_floor_counts_every_job_name_on_the_account_and_no_other_account`, `test_a_reservation_from_before_a6_counts_against_every_account`. Changed: `test_the_balance_is_read_again_at_send_time`, which matches the new refusal text |
| E3, item 5: the order of settlement | found here, not by the reviewer: a "settled" record settled every reservation of its job hash, wherever it stood. A job sent again with the override after its first send was fetched had its new reservation counted as settled at once, so neither the IBM cap nor the new floor counted it | `Ledger.all_reservations` reads the ledger in order. A "settled" record settles only an open reservation of its hash written before it. A fetch now records the task IDs it fetched (`job_ids`, both providers), and the record settles the reservation whose send created them, or nothing; a record without IDs (from before A6) settles the earliest open one | `test_a_settled_record_settles_only_an_earlier_open_reservation`; `test_a_resubmitted_job_is_not_settled_by_the_earlier_fetch` |
| E3, item 5: settled after the read | found here, not by the reviewer: the balance (Open Quantum) and the usage (IBM) are read before the lock. Another process's reservation, settled between that read and the lock, stopped counting, though the figure read did not include its charge | Each `_preflight` notes the ledger's length before the provider read (`ledger_mark`). Under the lock, `Ledger.unsettled_at` counts a reservation as settled only if its settlement was already in the ledger at that mark. This applies to the floor and to the IBM cap | `test_a_reservation_settled_after_the_balance_read_still_counts`; `test_ibm_fake.py`: `test_a_reservation_settled_after_the_usage_read_still_counts`. With `unsettled_at` changed to ignore the mark, both fail |
| E3, item 5: the CLI's ledger | found here: `manacitra map --submit --ledger PATH` quoted against the default ledger, and gave the backend no ledger, so a later fetch through that backend settled into the default ledger | The command builds its ledger first and gives it to the backend before the quote. Its "sent" line now says to fetch with a backend given that ledger | covered by the guard's tests; the CLI's submit path is not run by any test, since it needs a provider |
| F1 (Minor) | "from the archived counts" overstated the inputs | `README.md` (line 45) and `CONTRIBUTING.md` (line 25) now say the statistics are recomputed "from the archived inputs: the raw counts where the release includes them; for the Kickoff 29 settling runs and some Rigetti comparisons, the archived probability or level tables, whose counts are not in this release; and, for elapsed times, the archived timestamps", with the rest of the sentence and the pointer to `tests/excluded_fields.json` kept. CONTRIBUTING's paragraph was rewrapped to the file's width | wording |
| E5 (Blocker under the rubric) | GitHub Actions' public bot address appears in this report and in `tests/test_dco.py` and `tests/test_scan.py`, outside the two files the rubric approved | **No change.** The rubric is being revised to approve the address anywhere in the tracked tree. `tools/scan_patterns.py` already allows it tree-wide: its `ALLOW` entry `github-actions-bot` matches the exact address in any file, with no restriction by file, so there was nothing to widen. The other approved identities keep their roles | the identifier scan, clean |

**Every spending check, and where it is decided** (section 1, item 5). "Early" means before the ledger's lock:
an early refusal only. "Deciding" means under the lock, against the ledger as read under it.

| backend | check | evaluated in | where | counts open reservations |
|---|---|---|---|---|
| guard | the same job already sent or reserved | `submit_once`, first quick check | early | its own job hash |
| guard | the same, again | `submit_once`, `_repeat_check` | **deciding** | its own job hash |
| guard | the ledger's lock taken within 30 s | `Ledger.lock` | at the lock | — |
| Open Quantum | every task quoted at the expected credits, on the Public plan, prepared, shots echoed | `quote()`, then `_preflight` (the quote's tests must have passed) | early; per job, not a shared quantity | — |
| Open Quantum | the budget: committed in the run's scope plus this job | `quote()` (`within_budget`) | early | yes, read without the lock |
| Open Quantum | the balance floor | `quote()` (`balance_after_at_least_floor`) | early | yes, read without the lock (new) |
| Open Quantum | the quote younger than `quote_valid_s`; each preparation still completed, on the Public plan, at the expected price; the earlier wave completed | `_preflight` | early; per job | — |
| Open Quantum | the budget | `_reserve` | **deciding** | yes: settled and open, in the run's scope |
| Open Quantum | the balance floor | `_reserve` (new; it was in `_preflight`) | **deciding** | yes: every open reservation on the account, including any settled after the balance read |
| IBM | the usage can be read | `_preflight` | early; no usage read, no send | — |
| IBM | 3 CZ per pair, no swaps, layout kept, every pair with a reported CZ | `_preflight` (`transpile`) | early; per job | — |
| IBM | the cap, for a look before submitting | `check_cap()`, not called by the guard | early | yes, read without the lock |
| IBM | the cap: used, plus open reservations, plus this job's estimate | `_reserve` | **deciding** | yes: every open IBM reservation, including any settled after the usage read (new) |

The simulators spend nothing and have no checks. No other spending path exists: every spending send goes through
`submit_once` (A3).

**The reviewer's `balance_race.py`, rerun.** The script was run unmodified from a scratch copy, with
`MANACITRA_REVIEW_ROOT` pointing at this checkout. Its output, less the ledger records it also prints:

Before the fix (at `73b570c`):

```json
{"initial_balance": 122, "floor": 90, "budget": 100,
 "process_results": [{"who": "a", "result": "sent", "quote": 24, "tasks": 8},
                     {"who": "b", "result": "sent", "quote": 24, "tasks": 8}],
 "sent_tasks": 16, "reserved_total": 48, "balance_after_if_charged": 74, "floor_breached": true}
```

After:

```json
{"initial_balance": 122, "floor": 90, "budget": 100,
 "process_results": [{"who": "b", "result": "sent", "quote": 24, "tasks": 8},
                     {"who": "a", "result": "SpendRefused", "message": "refused before sending: balance floor: balance
                      122 - open reservations 24 - 24 for this job = 74 < floor 90; open reservations on the saved
                      account 'default': b9a3674ab905 (24 credits, reserved 2026-10-06T15:11:05Z)"}],
 "sent_tasks": 8, "reserved_total": 24, "balance_after_if_charged": 98, "floor_breached": false}
```

Only the floor refused process a. Its quote had passed, because the quote ran before process b reserved anything, so
the deciding check is the one under the lock.

**Readings and choices, logged.**
- **A recorded reversal.** Section 14 said: "The Open Quantum balance floor uses the balance read before the lock
  and, as in A3, does not subtract other open reservations." That is retired by this amendment. The floor now
  subtracts them, under the lock.
- **What "the same account" means.** The saved account's local name (`account="default"` by default). Two saved
  names for one organization count as two accounts; the docstring says to reach one organization through one saved
  name. The organization's ID would identify the account exactly, but it is never stored, and a hash of it would be
  derived from it. The ledger holds a hash of the local name, not the name.
- **Reservations from before A6** carry no account. Each Open Quantum one among them is counted against every
  account, which can only refuse too much.
- **One ledger per account.** The floor sees only the reservations in its own ledger. The old advice, "give the run
  its own ledger or job name", now says job name only, because a separate ledger hides its reservations from the
  floor.
- **Waves double count until fetched.** A first wave's charge may show in the balance while its reservation is open,
  so a second wave counts it twice. To avoid refusing a second wave that would fit, fetch the first before sending it.
  This is the direction item 3 accepts.
- **The settlement fixes go beyond the reviewer's finding.** They came from checking every spending check against the
  rule (item 5), and both were in the unsafe direction. They change what `Ledger.reservations` reports for a
  resubmitted job, and nothing else that the earlier tests saw.
- **The bot address in git metadata.** Unchanged: as section 14 noted, the `--git` scan approves the bot in no git
  role. The revised rubric concerns the tracked tree; the git roles were left alone, as the amendment says.
- **"From the archived counts" elsewhere.** The amendment names README line 45 and CONTRIBUTING line 25. The same
  phrase remains in the docstrings of `tests/_reproduce.py`, `tests/test_reproduction.py`, `tests/test_rigetti.py` and
  `src/manacitra/archive.py`, in `examples/02_map_from_archive.py`, and in README line 149, about the ibm_fez example.
  Some of these are true as they stand: the ibm_fez and Kickoff 34b statistics do come from counts. They were left
  for the author's ruling.

**After the amendment:**
- 350 tests pass (340 before; 10 new, 1 changed), and Ruff is clean;
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit (35,
  before this amendment's commit);
- nothing in `data/` changed, and `data/SHA256SUMS` matches every file.

**Not in this amendment, and not done:**
- merging, making the repository public, or turning on signing;
- any provider submission;
- new adapters (IQM, Braket). When they come, they follow the rule above from the start.

The full rubric pass runs once, on the commit to be made public, with network access, so that the three CANNOT CHECK
items can be checked too.

## 17. Amendment A7: Kickoffs 35, 38, 40, 41 and 42 in the dataset (7 October 2026)

**The sources, checked before anything was copied.** Each of the five hand-back archives matches its `.sha256` file and
the SHA-256 the amendment gives, and every file in each archive matches its inner `SHA256SUMS` (24, 32, 219, 105 and
106 files). Each run's file records the archive's SHA-256 and each source file's.

**The Amazon patterns came first** (section 7). Before anything was copied from `hardware-40`, `-41` or `-42`,
`tools/scan_patterns.py` gained six patterns, written with character classes so that the file does not match itself:
Amazon resource names (their prefix, in any case, at a word boundary); S3 bucket addresses; a twelve-digit number
standing alone (an account number); the access-key and secret-key field names; and access-key IDs (the four-letter
prefix and 16 upper-case letters or digits). Region and profile names are not matched. One allowance was needed: a quoted
key of exactly twelve 0s and 1s, a six-pair counts key (Kickoff 32's groups), is not an account number. Any other
twelve-digit string is still a finding. `test_scan.py` gained two tests: each kind caught, and regions, counts keys,
fractions and 11- or 13-digit numbers left alone.

**The scan on the source folders.** All five were scanned with the new patterns before copying. Every finding was in a
file left out:
- the Braket discovery records and runner scripts (resource names, an access-key field name);
- Kickoff 38's provider records, preparations, submission record and run log (UUIDs);
- IBM's usage `details` (a metric UUID, dropped as for the other IBM files);
- the scripts, reports and logs (vocabulary-boundary words).

The compiled programs, the programs as sent and every results file scanned clean, and were copied. After copying, the
tree scan and the `--git` scan are clean.

**What was copied, and what was left out.** As the amendment lists, file by file; `data/README.md` gives the index, the
two new Formats entries and the copying paragraph.
- **Kickoff 35** (`ibm_fez/`): `k35-layout.json`, `k35-day1.json` to `k35-day3.json` and `k35-persistence.json`. Left out:
  the plots, the predictions and report, `compare-k36.json` and its script, the usage records beyond each day's charged
  seconds, and each day's usage `details`.
- **Kickoff 38**: `k38-activity.json`, and `k38-P53i-A-no.qasm` as sent. P27 and P53 are byte-identical to
  `k37-P27-A-no.qasm` and `k37-P53-A-no.qasm`, which `meta` says, with the three hashes. Left out: task IDs, balances,
  quotes, provider records, processed copies, preparations, the self-test, the plot, the predictions and report.
- **Kickoff 40**: the seven `k40-*.json` files, `compiled/k40/` (50 programs, by stage) and `programs/k40/` (50, by
  stage).
- **Kickoff 41**: the three `k41-*.json` files and `compiled/k41/` (30).
- **Kickoff 42**: the five `k42-*.json` files, `compiled/k42/` (36, by day) and `programs/k42/` (18).

For the Braket runs, everything from the submission records was left out (each figures file carries the figures,
placeholder counts and calibration times, copied without ARNs), with the cost records, quotes, discovery records,
predictions, reports and plots. Each results file records `redactions: []`, so the compiled programs in the archives
are as Braket returned them. The unredacted copies were never in the archives and were not seen.

**Labels added beside archived blocks; nothing archived was changed.**
- Kickoff 35's robustness block: "descriptive, outside the verdict; computed after seeing the data".
- Kickoff 38's direction leans: "leans, outside the verdict".
- Kickoff 40's stage 1 lines against Kickoff 37: "descriptive, outside the reading".
- Kickoff 41's same-day lines: "a ceiling a user holding yesterday's map would not have".
- Kickoff 42's line against Kickoff 41: "beside the verdicts".
- Each after-the-fact file: "computed after seeing the data".
- Kickoff 38's file carries the amendment's line on Kickoff 40, and Kickoff 42's day files carry the line on its
  Amendment A1.

**The recomputes, in `archive.py`.** None is a public verdict or a command.
- Kickoff 35: `full_chip_day` and `full_chip_persistence`, which call `verdicts.persistence_analysis`, as the amendment
  says.
- Kickoff 38: `footprint_or_activity` with its rule `activity_rule`, beside `placement_or_drift`; and `p53i_checks`,
  which reads the builder's five checks back from the three programs' texts.
- The Braket route (Kickoffs 40 to 42):
  - `braket_outcomes`: the `measured_qubits` reading;
  - `compiled_record`: the records check on a compiled program;
  - `braket_placement`, `braket_map` (which calls `analyse_map`) and `braket_payoff` (which calls `analyse_payoff`);
  - `braket_figures_check`.
- Kickoff 41: `pinned_map_persistence` with `pinned_map_rule`, beside `placement_or_drift`; and `day_old_payoff`.
- Kickoff 42: `offset_scan`, with `scan_fit`, `scan_day`, `scan_persistence` (V4), `scan_fingerprints` (V5 and the
  switch) and `scan_after_the_fact`. The ideal curve is `scan_ideal`, from the package's own `circuits.unitary`.

**Reproduction, run by run.** Fourteen new acceptance cases compare 18,410 values; the largest difference is
3.0·10⁻¹⁵ (a readout-corrected W in Kickoff 40's stage 3). Every value the amendment states is also checked, at the
precision it states, by `test_k35_as_amendment_a7_states_it` and the four tests beside it.

| case | fields listed | values compared | largest difference | verdict |
|---|---|---|---|---|
| Kickoff 35, ibm_fez | 160 | 6,530 | 4.4·10⁻¹⁶ | HOLDS (original rule; A1 beside it, HOLDS) |
| Kickoff 38 | 162 | 496 | 0 | ACTIVITY |
| Kickoff 40, stage 1, placement | 79 | 301 | 0 | PINNED |
| Kickoff 40, stage 2, the map | 340 | 1,355 | 0 | DIAGNOSTIC |
| Kickoff 40, after the fact | 15 | 15 | 0 | (rule applied: DIAGNOSTIC) |
| Kickoff 40, stage 3, the payoff | 416 | 2,257 | 3.0·10⁻¹⁵ | NOT SETTLED |
| Kickoff 40, figures and ideal values | 344 | 1,133 | 1.0·10⁻¹⁵ | |
| Kickoff 41, Part A | 372 | 1,461 | 0 | HOLDS (today's map DIAGNOSTIC) |
| Kickoff 41, Part B | 213 | 1,138 | 6.1·10⁻¹⁶ | level USEFUL; kept share NOT SETTLED |
| Kickoff 41, figures and programs | 139 | 147 | 0 | |
| Kickoff 42, Day 1 | 417 | 1,483 | 0 | V1 SPREAD, V2 MIXED, V3 DOES NOT |
| Kickoff 42, Day 2 | 515 | 1,820 | 0 | V4 HOLDS (amended), PARTIAL (original); V5 HOLDS; switch MIXED |
| Kickoff 42, after the fact | 37 | 45 | 0 | |
| Kickoff 42, ideal values, figures and programs | 205 | 229 | 0 | |

What each case covers:
- **Every compiled program was read back** (414 Braket tasks over the three runs): every pair ran on its named qubits.
- **Kickoff 35's flagged line**, on 172 edges with each day's reliability recomputed on the subset (0.928, 0.972,
  0.942): corrected r 0.830, 0.428, 0.736, and a worst-decile overlap of 8 of 17. It is now the package's `flagged`
  block.
- **Kickoff 35's other descriptive checks** reproduce exactly, including the seeded shot redraw (seed 35, 2,000 draws).
- **Kickoff 38's five builder checks** are recomputed from the three `.qasm` files in `data/`, and pass.
- **Kickoff 40's ideal values.** The ideal distributions and the 24 unitaries are identical (difference 0.0) to a fresh
  draw with `workload.draw_unitaries(33)` and to `workload/k33-workload.json`: they are Kickoff 33's circuits, as the
  file says.
- **Kickoff 41's programs.** Each file's SHA-256 is recomputed from `programs/k40/`: all 30 match. The task order of
  Kickoff 42 is drawn again with seed 42, and its five programs shared with Kickoff 40 are byte-identical to Kickoff
  40's.
- **Kickoff 42's ideal curve** from the package agrees with `k42-ideal.json` to 0.0 (the amendment asks for 10⁻⁶).

**Cross-checks against the files already in `data/`, all recomputed, none read from an archived analysis.**
- **Kickoff 38 against 37.** T2 against the mean of Kickoff 37's four P27 tasks: r = 0.852 on 27 pairs. T3 against
  the mean of its two P53 tasks: r = 0.880 on 53.
- **Kickoff 40 against 34b and 37.** Stage 2's k_A against Kickoff 34b's, recomputed by `rigetti_map` from its counts:
  r = −0.17 on 20 shared working pairs. Stage 1's levels against Kickoff 37's 27-pair program: −0.18; against its
  53-pair program: 0.24.
- **Kickoff 41 against 40.** Every persistence measure takes Kickoff 40's map from its recompute. Part B's priors are
  Kickoff 40's level and k_A, recomputed.
- **Kickoff 42 against 40 and 41.** V3 takes Kickoff 40's k_A, recomputed. The line beside the verdicts takes Kickoff
  41's W, recomputed: r = −0.47 on 24 pairs, and −0.26 without the two fits at the grid's edge.

**Findings, and how they were resolved.**
- **A Kickoff 35 field did not reproduce at first: the best-decile overlap** (amendment: 12 of 18). `persistence_
  analysis` gave 11 of 18. The cause: on Day 3, three edges tie exactly at k = 1.2710, at ranks 18 to 20, and
  `_decile_overlap` used numpy's default (unstable) sort, so which tied edge counted was arbitrary. The runner's
  cross-check said "52 of 52". It ran Kickoff 36's `k35_analysis.py`, not the package's `verdicts.py`, and that file
  specifies "ties in k broken by edge order". Per the reasoning discipline (no patching around), the work stopped and
  the author was asked. **The author's ruling (7 October): break ties by edge order.** `_decile_overlap` now uses a
  stable sort. That changes no Kickoff 36 number: both simulated sets give the same overlaps as before. It makes 12 of
  18, and `test_decile_ties_are_broken_by_edge_order` plants a tie.
- **A seed I first got wrong.** Kickoff 41's runner sets one seed, 41, for every permutation and bootstrap
  (`k40.SEED = 41`, and "Seed 41" in its sealed predictions). I first wrote 40 into the file's `meta`. The p-values
  then differed by 10⁻⁴ to 5·10⁻³ while everything else matched. With 41, everything matches. The archive was right.
- **Five places where the README text the amendment gives did not match the data.** **The author's ruling (7
  October): correct them to the data.** Each is checked by a test in `test_readme_numbers.py`.
  1. Finding 7 said the four IBM-flagged pairs "carry the most extreme values on the chip". Three do (27-28, 72-73 and
     32-33 are among the six largest |k| on every day). 71-72 ranks 99th, 170th and 171th of 176. It now says "and
     three of them carry the most extreme values on the chip; without all four ...". Section 5.1's "three of the four"
     was already right.
  2. Finding 8 said "SD of k 1.1, against 0.3 on ibm_fez". Kickoff 31's ibm_fez SD of k_A is 0.20 (ibm_kingston
     0.25). It now says "against 0.2 on Kickoff 31's ibm_fez pairs".
  3. Finding 10 said 11-12 and 72-73 "read about 0.3 higher on the same seven programs on both days". 11-12 did (+0.33,
     +0.35). 72-73 read +0.21, then +0.11, which is why the switch is MIXED. The sentence now says so.
  4. Finding 8 gave "15:06 to 16:20 UTC". Kickoff 40's tasks ran from 15:17 (first creation) to 15:50 (last end).
     15:06 is when its runner read its amendment, and its log ends at 15:54. It now says "15:17 to 15:50 UTC".
  5. Finding 10 gave Day 1 at "17:45 UTC". The first task was created at 17:45:43, which is 17:46 under the
     nearest-minute convention. It now says 17:46.
- **A scope word in the amendment, for the record.** For Kickoff 41's Part B it says "mean W 0.945 on 23 pairs". 0.945
  is the mean over all 25 pairs; over the 23 pairs with x it is 0.952. Nothing in the README states it. The test checks
  0.945 over 25.

**Readings and choices, logged.**
- **Rounding.** Kickoff 42's fitted shifts lie on the grid's 0.005 steps, so a two-place figure such as −1.025 rounds
  half away from zero to the amendment's −1.03. The tests of stated numbers allow exactly half a unit in the last
  place.
- **"IBM's figures for them did not move"** (finding 7, the two pairs on qubit 149), kept as the amendment wrote it.
  Their k went from −1.31 and 0.06 to −4.78 and −4.08, then to 2.83 and 0.64. Their x varied by up to 16% (0.054 to
  0.069). The test checks the swing in k against a bound of 20% on x.
- **The "why" sentence for the flagged block.** The amendment gives its sense, not its words ("k is not a kept fraction
  for a pair whose no-offset level is near 0.2"). The four flagged edges read 0.19 to 0.39 without the offset, against
  a chip median of 0.89, and the README says that.
- **`pick --by`.** It already existed, with choices `k` and `x`, undocumented and untested. It now takes `kept-share`
  (the default) and `level`, as the amendment says, and keeps `x`. `k` stays as a name for `kept-share`, so earlier
  invocations work. `pick_pairs` is unchanged. The level is each pair's mean P(A no), as `kept_from_order` returns it.
- **The flagged block** is in `analyse_map` and `persistence_analysis`, empty when nothing is flagged. The vendor's flag
  is read:
  - from IBM's published two-qubit errors, in `archive.map_from_record` and in `manacitra verdict` on an archived file;
  - from the target's figures, in `manacitra map`, written into the counts file's `meta`;
  - from Braket's figures, in `braket_map`.

  `verdict_lines` prints the block only when a pair is flagged. In a Braket run the placeholder pairs have no x, so
  they are already outside the verdict set.
- **Kickoff 42's after-the-fact definitions** (the edge pairs, the shared programs) were not in the runner's script.
  They are taken from its note and checked against the archive, which they reproduce at 0.0.
- **The runner's flagged-edge rule** was a CZ error of at least 0.5; the amendment's is exactly 1.0. On all three days
  they pick the same four edges.

**Tests.** `test_flagged.py` covers:
- the flag and Braket's score, including Kickoff 40's x for every pair;
- a planted flag in a map, with the dead-pair filter, and in persistence;
- Kickoff 35's four edges.

`test_cli.py` tests each `--by` choice against the ranking it should give, that `--by level` changes the pick, and that
`--by x` stops without a score. Five more mutation tests change one field of each new recompute in memory:
- the Kickoff 35 verdict;
- the Kickoff 38 verdict;
- the Braket map verdict;
- Kickoff 41's p_k;
- Kickoff 42's V5.

Each, in four ways, fails the comparison and names the field.

**The inventory.**
- `tests/expected_fields.json` gains 3,414 fields in the 14 cases (4,620 in all).
- `tests/excluded_fields.json` gains 260 entries over 21 files (471 in all), each with its reason. The commonest
  reasons are: inputs (the counts, the tasks with their measured qubits, the pairs, the orders); metadata; notes; the
  provider's figures as read; the runners' design-time synthesis checks; and the placeholder counts for the whole chip,
  which need figures not in this release.
- `test_field_inventory.py` passes.

**The README lines changed:**
- the opening line of the findings;
- finding 2's new sentences;
- finding 6's last sentences;
- findings 7 to 10, with the five corrections above;
- the flagged-pairs paragraph;
- the three "has not shown" bullets;
- the Limits bullet and the new one;
- the Open Quantum guidance, in the README, the adapter's docs and `docs/index.md`;
- the pipeline sentence for `--by level`, and the guidance on choosing the score and the dead-pair filter;
- the kickoffs table: Kickoff 35's row, and four new rows.

`docs/index.md` gains:
- the tie rule and the flagged-pairs paragraph in the persistence rule;
- `--by level`, `published_score_braket` and the dead-pair sentence under choosing pairs;
- a section on the Braket route and its records (no adapter yet);
- the reproduction table's new rows;
- the new dates in section 8.

**The dataset after the addition.**
- `data/` grows from 43 MB to 127 MB, 231 files in `SHA256SUMS`.
- Kickoff 35's three day files are 6.1 MB each, Kickoff 40's map and payoff 9.7 and 12.8 MB, Kickoff 41's map 9.7 MB,
  and Kickoff 42's day files 9.7 MB each.
- The compiled programs and programs as sent add 4.2 and 2.6 MB.
- No file is near GitHub's 100 MB limit.
- **The review archive still carries all of it.** `tools/make_review_archive.sh` zips a fresh single-branch clone, so
  the data are in it twice over, as files and as git objects (compressed). Run on `4ec6ffa`, the commit before this
  report, both scans passed (41 reachable commits) and it wrote a zip of 45.4 MB (45,406,720 bytes) that carries
  Kickoff 35's files.

**Pictures, at the author's request (not part of the amendment).** A subagent drew five candidate images of how the
map works, into an untracked `review-images/` folder. One caption used a word outside the vocabulary boundary (W3),
which was replaced. The author ranked c2, c4 and c5 best and c3 just below, and asked for all three best ones. Each is
now drawn from `data/` by `docs/make_diagrams.py`, as SVG with a PNG; the seven earlier diagrams regenerate byte for
byte. Each has alt text and a caption whose numbers `tests/test_readme_numbers.py` checks.
- **`three-checks.svg`** (c2) is the README's third picture, after the map. It shows Kickoff 31 on ibm_fez as the map
  rule's three checks. The draft left out check 2's p < 0.05 condition; the picture shows it ("p < 1/10000").
- **`whole-chip-days.svg`** (c4) follows the findings list, for finding 7: Kickoff 35's 176 couplers on each day, and
  the published score. The draft gave the score's rank correlation with Day 1's map as "0.08", with its sign flipped;
  the picture gives it as measured, −0.08, "none to speak of".
- **`map-explainer.svg`** (c5) opens `docs/index.md`. It is the whole method in one picture, so it repeats the README's
  first three pictures. Its "carries over" tile now shows the p condition too.

Diagrams 8 and 9 draw thin lines across the whole chip. They use the house blue ramp without its lightest step, which
fails 2:1 contrast against the background; the existing chip map keeps the full ramp.

**CI had been failing since Amendment A4, and nobody had noticed.** Since `983bd8c`, CI on this pull request had
failed in the acceptance tests. Sections 14 to 16 did not report it, and my A6 summary said only that checks were
running. After this amendment's push, I looked. The cause was the seeded resampling fields: their draws come from
numpy's random generators.
- **The shots-resampled intervals** (Kickoff 33, and Kickoff 40's stage 3) differ by 3·10⁻⁶ to 3.2·10⁻⁴ on Linux, even
  with numpy 2.5.3, the runs' version. A multinomial draw can turn on the last bit of a probability, which differs
  between platforms. On this macOS machine they match exactly.
- **Kickoff 42's bootstrap SDs** (binomial draws) match on Linux with numpy 2.5.3, but differ by up to 0.013 with numpy
  2.4.6. That is the newest numpy for Python 3.11, which CI tests; numpy 2.5 needs Python 3.12.
- **Everything else**, every verdict, correlation and fit and all 414 compiled-program records, passed on both CI jobs.

I first proposed pinning numpy 2.5 for development and CI, and the author agreed. That could not work, for both reasons
above, so I went back to the author with the facts. **The author's ruling (7 October): a separate tolerance for these
fields only, recorded as a change to A4's "every field at 10⁻⁶".**
- The shots-resampled intervals are compared at 10⁻³. That is about three times the largest difference seen, and below
  the Monte Carlo error of a 2,000-draw percentile.
- The bootstrap SDs are compared at 10⁻⁶ under numpy 2.5 or later, and named as not compared under an older numpy.
- A missing field, a type change or a value that is not finite is never relaxed. Every other field stays at 10⁻⁶
  everywhere.

The rule is `resampling_rule` in `tests/_reproduce.py` (with `RESAMPLED_SHOTS` and `RESAMPLED_BOOT`), with
`test_the_resampling_rule`. The README, CONTRIBUTING, `docs/index.md`, `expected_fields.json`'s description and the
acceptance table say so. Under numpy 2.4.6, installed apart from the project's environment, `test_reproduction.py`
and `test_field_inventory.py` pass: 120 tests. The mutation tests still fail on a mutated interval: a change to 999,
a removal, None or NaN is far beyond 10⁻³ or not finite.

**After the amendment:**
- 469 tests pass (350 before; 119 new);
- Ruff is clean;
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit;
- `data/SHA256SUMS` matches every file.

**Not in this amendment, and not done:**
- Kickoff 39;
- an Amazon Braket adapter (Kickoff 02);
- merging, making the repository public, or turning on signing;
- any provider submission.

## 18. Amendment A8: fixes from the fourth review (7 October 2026)

**The review.** Codex, in run mode, on the archive at `0f3cf610a1a8`: 47 PASS, 5 FAIL, 0 CANNOT CHECK; one Major and
four Minor findings, no Blockers. Every finding is accepted. The archived statistics reproduced in the reviewer's own
code, and the 469 tests and the CI run on that exact commit passed.

**The standing rule this amendment adopts.** A test that calls the package's reader on both sides of a comparison does
not test the reader. So the expected values in the new tests come from `tests/_independent_readings.py`. That script
uses the standard library and numpy, and does not import `manacitra`. It decodes each record by its reading, as the data
README describes it, and the tests carry its output as literals, with a comment saying so.

**Each finding, the fix, and the test that now covers it.**

| ID | finding | the fix | test |
|---|---|---|---|
| R1 (Major) | `pick`, `verdict` and `report` read every archive with IBM's bit positions. On Kickoff 40's map, `pick --by level` gave 60-61, 13-14, 42-43, …, sharing one pair with the right eight, and `verdict` gave MAP PRESENT, r_split 0.983, r_AB 0.675. Kickoff 41's map and Open Quantum's `main.json` (r_split 0.991, r_AB 0.877) were misread too. Reproduced exactly here before the fix. | **The data.** Every record with counts declares `meta.bit_reading`: `qiskit-adjacent` (the 9 IBM files), `openquantum-reversed` (`main.json`, Kickoffs 37 and 38), `braket-measured-qubits` (the 7 Braket files) or `per-pair` (the 3 simulations). That is 22 records, and the field was inserted as one line at the top of each `meta` block, so nothing else in a file changed (34 lines in all). Where positions or tasks do not all measure the same pairs (Kickoffs 32, 35, 37, 38, and 40's stage 1), `meta.bit_reading_note` says how they are laid out. The two Braket map records name their figures record in `meta.figures_file` and `meta.figures_part`. **The reader.** `archive.p11_table` dispatches on the field, to the one reader per reading that the route-aware recomputes also use (`p11_from_bitstrings`, `p11_classical_index`, `braket_p11`); `rigetti_map` and `braket_map` now call it. A record without the field, or with an unknown value, is refused (`UndeclaredReading`), naming the field. A record whose positions measure different pairs, or whose counts are per task, has no single table and is refused (`NotATable`). **The commands.** They read an archived map through `archive.map_view`, which gives that run's own analysis: `map_from_record` on every pair for IBM; `rigetti_map`'s working pairs for Open Quantum; `braket_map`'s verdict set, with x from the figures record, for Braket. A record that is not a map run is refused (`NotAMap`). `verdict` names the reading and the set it used. With `--no-score` or `--perm-seed`, it runs the rule again on the same pairs. | `test_bit_readings.py`: `verdict` on `main.json` (MAP PRESENT, 0.985 and 0.971 on 22), on `k40-map.json` (DIAGNOSTIC, 0.9737, 0.8115, r_Ax 0.198 on 23, x from `k40-figures.json`) and on `k41-map.json` (DIAGNOSTIC, 0.816, 0.904). `pick --by level` and `--by x` on Kickoff 40, against the independent literals. A missing and an unknown reading refused by all three commands. The dispatch shown to matter: the same counts declared `qiskit-adjacent` give exactly the old wrong eight. Non-maps and non-tables refused. The commands agree with the acceptance cases. `test_data_meta.py`: every record with counts declares one of the four values, and no other record does. The Kickoff 31 pick test is kept. |
| R2 (Minor) | The data index covered the 42 JSON records, not the program files. | The data README says that `meta` blocks belong to the JSON records, and that the program files are data under `data/LICENSE`, indexed by a generated catalogue. `tools/program_catalogue.py` writes `data/PROGRAMS.md`, read from the run records that sent or returned each file: one row per file, with its kind (as sent, or compiled as returned), the run and task, the processor and route, the task's UTC times and shots, and its SHA-256. A file sent more than once has one line per use: Kickoff 40's stage 2 and 3 programs carry Kickoff 41's re-sends, the Kickoff 37 programs carry Kickoff 38's, and `k37-P27-A-no.qasm` also carries Kickoff 34b's main-job use, from the `programs` entry in `main.json`'s meta. `SHA256SUMS` includes the catalogue. | `test_program_catalogue.py`: the catalogue regenerated byte for byte; every program file has a row and every row an existing file, with its SHA-256 checked; the catalogue is in `SHA256SUMS`; `k37-P27-A-no.qasm`'s row lists Kickoff 34b's use, Kickoff 37's four and Kickoff 38's one. |
| R3 (Minor) | "The whole gain is one pair … the two picks otherwise tie" said more than the test measured. | Finding 9 now says: "The gain is dominated by one pair: Rigetti's figures rated 94-95 sixth best of 23, and it was the worst on the workload. The three pairs only the level pick chose and the two only the x pick chose, apart from 94-95, differ in mean fidelity by 0.0001." The kickoffs table's "one pair" became "dominated by one pair". The counterfactual with 94-95 removed from the pool is left out. | `test_finding_9_the_level_only_pairs_against_the_x_only_pairs_apart_from_94_95`: the two sets (0-1, 24-25, 87-88 against 22-23, 65-66) and the difference, 0.00013 to 10⁻⁴. The independent script (`k41_one_pair`) computes W from the raw counts and gives 0.00013, 94-95 sixth by x, and 94-95 the worst. |
| R4 (Minor) | "Neither has been tested on a third chip" (the kept share was tested on ibm_kingston), and "did not move" for x on qubit 149. | The README and `docs/index.md` now say: "the kept share chose better pairs on ibm_fez and was not settled on ibm_kingston; the plain level … chose better pairs on the Rigetti processor, on the same day and a day later, where the kept share did not … On the Rigetti processor both scores were scored against the published figures in the same payoff runs; no run has yet compared the two scores against each other under a rule fixed in advance." Finding 7 now says: "while k fell by 3.5 and 4.1 on Day 2 and came back by 4.7 and 7.6 on Day 3, and x changed by at most 16%." | `test_the_scores_compared_on_each_chip`: ibm_kingston's NOT SETTLED, and both sentences in the README and in `docs/index.md`. In `test_finding_7`: k's falls on Day 2 round to 3.5 and 4.1 and its rises on Day 3 to 4.7 and 7.6, and the largest change in x rounds to 16% (16.2% and 15.4%). |
| R5 (Minor) | The pipeline diagram's footer still said Kickoff 35 was running. | The footer now reads "Persistence (how long a map lasts) is a fifth step: on ibm_fez a whole-chip map held for two days (finding 7); beyond that is open." Regenerated: only `pipeline.svg` and `pipeline.png` changed, and the other eight diagrams (and the chip-map table) are byte for byte. | `RETIRED`, one list of the phrases the README has retired, each with the amendment that retired it. The README is checked against it, and so are `docs/index.md` (by the author's ruling of 7 October) and the text of every SVG in `docs/diagrams/`, extracted from the XML. With the old `pipeline.svg` put back, the test fails on it. |
| R6 (note) | `resampling_rule` chose the relaxed fields by a pattern on their names. | The 28 relaxed fields are marked on the field itself in `tests/expected_fields.json`: `"compare": "resampled-shots"` (9) or `"compare": "resampled-bootstrap"` (19). The rule reads the mark, and `load_inventory` refuses an unknown mark. The patterns are gone. | `test_the_marked_fields_are_exactly_the_intended_ones` lists the 28. `test_the_resampling_rule` checks that an unmarked field with the same name is compared at 10⁻⁶. |

**Readings and choices, logged.**
- **What the commands now refuse.** A record that is not a map run: the isolation runs (Kickoff 32), the payoffs (Kickoffs 33, 40 and 41), the whole-chip days (Kickoff 35), the placement and activity runs (Kickoffs 37, 38 and 40's stage 1) and the scans (Kickoff 42). Before, some of these were decoded silently, wrongly. A counts file written by `manacitra map` is read as before.
- **Where a pick ranks.** `pick` ranks within the set the run's verdict uses, so it never ranks a pair the run excluded: every pair for IBM, the working pairs for Open Quantum, the verdict set for Braket. Kickoff 40's level pick on that set is the eight the amendment gives.
- **71 QASM files, not 70.** The catalogue lists 116 Quil and 71 QASM files: Kickoff 40's 50 programs as sent, Kickoff 42's 18, and the three Open Quantum programs. The review counted 70.
- **Three readings, resolved by the author's rulings of 7 October**, after the first push of this amendment:
  - **Finding 7's moves.** "k swung by 3 to 4" fit only the fall. It now gives the measured moves: "while k fell by 3.5
    and 4.1 on Day 2 and came back by 4.7 and 7.6 on Day 3, and x changed by at most 16%." `test_finding_7` checks all
    four numbers and the 16%.
  - **The two scores.** On the Rigetti processor, the level and the kept share were each scored against the published
    figures in the same payoff runs, not against each other. The README and `docs/index.md` now say: "On the Rigetti
    processor both scores were scored against the published figures in the same payoff runs; no run has yet compared
    the two scores against each other under a rule fixed in advance."
  - **Kickoff 34b's program.** `main.json`'s meta gains a `programs` entry, inserted as one line with nothing else in
    the file changed. It names `k37-P27-A-no.qasm` as the main job's position 1 ("A no", the run's `01-A-no.qasm`),
    with its SHA-256, and says that the other 15 of its 16 programs as sent are not in this release. The catalogue row
    for that file now lists Kickoff 34b's use beside Kickoff 37's four and Kickoff 38's one.
    `test_the_p27_program_lists_every_run_that_sent_it` checks it. Kickoff 34b recorded times per wave, so its line
    gives wave 1's submission and its last completion, and says so.

  The phrases these replace are on the retired list, which is checked against the README, `docs/index.md` and the text
  of every diagram. `docs/index.md` was added to the check by the author's ruling of 7 October; it carries none of
  the phrases. The build report keeps the old phrases on purpose, as the record of them.
- **The figures file is found beside the record.** `map_view` reads `meta.figures_file` from the record's own folder, so a copied map record needs its figures record beside it. The tests copy both.

**After the amendment:**
- 541 tests pass at the amendment's first push (469 before; 72 new, most of them one per data record or per
  diagram), and 543 after the rulings of 7 October (two new: the catalogue's Kickoff 34b line, and `docs/index.md` against the
  retired list);
- Ruff is clean;
- under numpy 2.4.6, installed apart from the project's environment, the reproduction, inventory and reading tests pass (134);
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit;
- `data/SHA256SUMS` matches every file, the catalogue included.

**Not in this amendment, and not done:**
- Kickoff 39;
- an Amazon Braket adapter (Kickoff 02);
- merging, making the repository public, or turning on signing;
- any provider submission.

The rubric is revised beside this amendment, outside the repository (G2's count, C3c's expected picks, A5's scope).

## 19. Amendment A9: the repository's home (7 October 2026)

**What happened.** The author transferred the repository from the author's account to the organisation. Its home is now
`https://github.com/dogma-guru/manacitra`; the old address, `github.com/dogmaguru/manacitra`, redirects. A citation and
a signing identity should name the home, not a redirect, from the first public commit.

**The eight replacements**, `github.com/dogmaguru/manacitra` to `github.com/dogma-guru/manacitra`, and nowhere else:

| file | line | what |
|---|---|---|
| `README.md` | 139 | the `git clone` line |
| `README.md` | 144 | the `pip install "git+https://..."` line |
| `README.md` | 182 | the citation |
| `CITATION.cff` | 11 | `repository-code` |
| `pyproject.toml` | 45 | `Repository` under the project URLs |
| `src/manacitra/archive.py` | 28 | `REPOSITORY`, the address the data-not-found message prints |
| `tests/test_data_location.py` | 34 | the assertion on that message |
| `docs/index.md` | 398 | `--cert-identity` in the documented verify command |

The documented identity named `refs/heads/main`, so only the owner changed. It now reads
`https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/heads/main`.

**The signing workflow needs no change.** `.github/workflows/sign.yml` builds the identity it verifies from the
repository's own name, on line 82 (signing on a push) and on line 113 (signing a release). Both lines read
`verify-cert-identity: https://github.com/${{ github.repository }}/.github/workflows/sign.yml@${{ github.ref }}`, so the
identity follows the repository's home. Signing stays off.

**The build report keeps the old address twice**, in section 6's ruling on the repository URL and in section 8's
description of the documented identity. It is the record of what was true when each section was written, so those
lines are not rewritten.

**The test.** `tests/test_repository_home.py` holds one constant,
`HOME = "https://github.com/dogma-guru/manacitra"`, and three checks:
- `archive.REPOSITORY`, `CITATION.cff`'s `repository-code`, `pyproject.toml`'s `Repository` and the README's citation
  line each equal it, and the README's two install lines and the docs' verify command contain it;
- no file that git tracks, other than `build-report.md`, contains the old owner's path (`github.com/` followed by the
  old owner and a slash). The check walks `git ls-files`, skips binaries by extension and names any offender. With the
  old address put back into `CONTRIBUTING.md`, it failed and named `CONTRIBUTING.md:104`;
- every documented `--cert-identity` in `docs/index.md` starts with `HOME + "/.github/workflows/sign.yml@"`.

**A reading, logged: the scan's allow-list.** The identifier scan allowed W7 inside the repository's address only as
the one exact string ruled on in section 6, so the new address was a finding (`vocabulary-w7`) until the scan allowed
it. `tools/scan_patterns.py` now allows the new address as one more exact string (`repository-home`). It keeps the old
one (`repository-url`), because the build report keeps it, and the new test keeps the old address out of every other
file. The boundary is no wider: the organisation's name outside this repository's address, and the organisation's
address with another repository, are still findings. `tests/test_scan.py` checks the new address as allowed and both
of those as flagged. The amendment's text did not name this change; without it, the replacements would fail the
scan.

**Before going public: the scan over the whole history, and a ruling.** Going public publishes every commit, not only
the tree, so the tree scan was also run on every file version reachable from the repository's refs on GitHub (its
branches and the pull requests' refs: 7 refs, 522 file versions). Personal paths and the local user name are not found
anywhere. It found one thing: two versions of `tests/test_scan.py` from 5 October (commits `a917519` and `a2beea3`,
on `main` through pull request 1) hold W7's two words as a test sample, at line 33. When they were written, W7's
pattern needed both words, so splitting the string kept the line clean. Amendment A1 then widened the pattern to the
first word on its own, which these versions now match. The current file splits the word itself. **The author's ruling
of 7 October:** accept it and go public with the history as it is. It is the organisation's own name, in a test of the
scan, and A4's ruling stands: no history is rewritten. The git identity scan is clean on every reachable commit.

**After the amendment:**
- 549 tests pass (543 before; 6 new: the three above and three scan cases);
- Ruff is clean;
- the identifier scan is clean on the full tree, and the git identity scan is clean on every reachable commit;
- `data/` is unchanged, and `data/SHA256SUMS` matches every file;
- `CHANGELOG.md` gains one line under the first version: the repository's home is `github.com/dogma-guru/manacitra`.
- **The first CI run under the organisation** was on `d1d8250`, this amendment's commit. The `ci` workflow on the push
  is run 37703906284, and on the pull request it is run 37703907727. Each has three jobs, not two: the scan, and the
  tests on Python 3.11 and 3.13. All three passed in both runs, and `dco` (37703907725) and `sign` (37703906278) passed
  too. The organisation's Actions policy blocked nothing: the repository allows all actions and does not require SHA
  pinning, so no setting was changed. Signing stays off: the repository variable `MANACITRA_SIGN` is `false`, and the
  gate signs only on `true`.
- **Correction, after the merge.** This section first said "the workflows pin by SHA anyway". Only the Sigstore action
  in `sign.yml` is pinned by SHA; `actions/checkout@v4` and `actions/setup-python@v5` are pinned by their major-version
  tag in all three workflows. The sentence is corrected above.
- **CI runs once per change, after the merge** (the author's ruling of 7 October). `ci` ran twice on every pushed
  commit of a pull request, once for the push and once for the pull request, and the tests take 14 to 19 minutes a
  run. It now runs on pull requests and on pushes to `main` only. `dco` and `sign` are unchanged.
- **The tests run in parallel, after the merge** (the author's ruling of 7 October). CI runs
  `pytest -q -n auto --dist loadfile` (`pytest-xdist`, added to the `dev` extra; CONTRIBUTING gives the same command).
  `loadfile` keeps each test file on one worker, so a file's shared fixtures, such as the one that recomputes all 31
  acceptance cases, are computed once, not once per worker. Locally (10 cores, 4 workers), all 549 tests pass in 142 s,
  against 300 to 380 s in one process, and 180 s with tests spread across workers one by one.
  On GitHub's runners the gain was smaller. In the first parallel run (on `559bfb9`), the tests took 732 s on Python
  3.11 and 787 s on 3.13, against 1,147 s and 866 s in one process (on `d1d8250`).

**After going public (7 October).**
- **Public.** The author made the repository public after the merge (`5a826cd`) and the follow-up on `main`
  (`00de44c`). The git identity scan was then clean on every reachable commit (59).
- **Signing on.** The author set `MANACITRA_SIGN` to `true`. The signing run for `559bfb9` (run 37710677835) was run
  again, with the gate now open. It signed the 233 targets `tools/sign_targets.py` lists, and verified each against the
  workflow's identity. The bot committed the bundles to `main` as `17ecfaf`.
- **What the first bundle commit broke, and the fix.** These checks had run only without bundles in the tree:
  - The data tests read every `.json` file under `data/` as a run record, so each bundle failed three of them. With the
    index, the field inventory and the README's run dates, that was 704 failures.
  - `archive.fez_or_kingston` in the package read the bundles beside the IBM records too.
  - `tools/sha256sums.py` and the tree scan already skipped bundles.

  The fix:
  - `archive.is_bundle` and `archive.records()` (every run record, without bundles) are now used by those tests and
    by `fez_or_kingston`. `test_the_signing_bundles_are_not_records` checks it.
  - **The bot's identity.** The git identity scan flagged the bundle commit's author and committer, GitHub Actions'
    bot. Amendment A3 approved that exact address for the bundle commits, and the DCO check exempts them. But A4's list
    of identities in git metadata did not name it. It is now approved as author and committer only.
- **Funding.** The author asked for all three links:
  - `FUNDING.yml` (Patreon) in the organisation's `.github` repository, which GitHub uses for every organisation
    repository without its own. A Sponsor button also needs Sponsorships ticked in each repository's settings.
  - `Funding` under `[project.urls]` in `pyproject.toml`.
  - A "Support" section in the README.

  The Patreon address carries W7 as one word, so the scan allows that exact address (`patreon`), by the author's
  ruling of 7 October. The name on its own is still a finding. `tests/test_scan.py` checks the address as allowed and
  the name elsewhere as flagged.
- 552 tests pass, and both scans are clean.

**Not in this amendment, and not done:**
- Kickoff 39;
- an Amazon Braket adapter (Kickoff 02);
- merging, making the repository public, or turning on signing;
- any provider submission;
- the organisation's `.github` repository (its profile README and `FUNDING.yml`), which the author handles.

## 20. Amendment A10: the public posture, Part 1 (7 October 2026)

**The posture, as the author ruled it.** One committer. Anyone may fork, read, cite, run and reuse the code and the
data under their licences. Pull requests from outside the repository are not accepted at this time, and questions and
problems go to Issues. Part 1 is the files, on the branch `feat/public-posture` from `main` at `52fea94`. Part 2 is
the GitHub settings, which are the author's to change, and nothing here touches them. Nothing in `data/` changed.

**Files added:**
- `.github/workflows/outside-pr.yml`: closes a pull request from a fork, with one comment;
- `.github/PULL_REQUEST_TEMPLATE.md`: three lines (the third blank);
- `.github/ISSUE_TEMPLATE/`: `reproduction.yml`, `new-processor.yml`, `other.yml` and `config.yml` (blank issues on,
  no external links);
- `SECURITY.md`: the private route for a security report;
- `.github/CODEOWNERS`: one line naming the author's account as owner of every path, by the author's ruling of 7
  October, until a team exists;
- `tests/test_public_posture.py`: four tests (below).

**Files changed:**
- `CONTRIBUTING.md`: a new first section, "What is accepted", and "Before a pull request" became "Before a change";
- `README.md`: the posture sentence, beside the Patreon line;
- `.github/workflows/sign.yml`: the `build-release` job, and its header;
- `docs/index.md` section 9: the release identity and its verify command;
- `tools/scan_patterns.py` and `tests/test_scan.py`: the `CODEOWNERS` line;
- `.gitignore`: `review-images/`;
- `CHANGELOG.md`.

**Why `pull_request_target` is safe in `outside-pr.yml`.**
- **The risk.** This trigger runs in the repository's own context, with a token that can write to pull requests. That
  is dangerous only when the workflow checks out or runs the fork's code.
- **What this workflow does.** Its one job runs only when the head repository is not this one. Its one step calls
  `gh pr close --comment` with fixed text.
- **What it reads from the event.** Only the pull request's number and the head repository's name. Never the fork's
  title, body, branch or files.
- **What it holds.** No checkout and no `uses:` at all, and the permission `pull-requests: write` only.
- **What it leaves alone.** Pull requests from branches inside the repository (the author's, and Dependabot's, which
  GitHub opens from inside it) are not closed.
- **The test.** `test_an_outside_pull_request_is_closed_without_running_its_code` checks every one of these points,
  including the exact set of event fields read. With a checkout step added, it fails.

**The release path, which had never run.**
- **The problem.** Before this amendment, `sign.yml`'s `sign-release` job (lines 95 to 115 at `52fea94`) downloaded
  the release's assets into `dist/` (line 107) and signed `./dist/*` (line 111). A release made from a tag carries only
  GitHub's automatic source archives. `gh release download` does not fetch those, so the job had nothing to sign, and
  the step could fail on an empty glob.
- **The new job.** `build-release` (lines 99 to 118) runs only on the `release` event. It checks out the tag, installs
  `build`, runs `python -m build` (line 112), writes `dist/SHA256SUMS`, and runs `gh release upload "$TAG" dist/*`
  (line 118).
- **Signing.** `sign-release` (line 120) now `needs: [gate, build-release]` (line 121). It downloads the three assets
  (line 132), signs them (line 136) and attaches the bundles (line 140). It still verifies against the identity
  `sign.yml@${{ github.ref }}`, which on a release is `refs/tags/<tag>`.
- **Documentation.** `docs/index.md` section 9 now says that a release's assets are signed under that identity, while
  the data files stay signed under `@refs/heads/main`, and gives the verify command for the `v0.1.0` wheel.
- **Checked here, not on GitHub.** The build was run from a clean export of this branch in a fresh environment.
  `python -m build` made `manacitra-0.1.0.tar.gz` (184 KB) and `manacitra-0.1.0-py3-none-any.whl` (121 KB), which do not
  carry `data/`, and the identifier scan is clean on their 82 files.
- **The test.** `test_the_release_is_built_before_it_is_signed` reads `sign.yml` job by job. It checks the order, that
  `build-release` runs only on `release`, the `needs`, and the identity. With `needs` set back to `gate`, it fails.
- **Not done.** The tag and the release are the author's (Part 2, step 8). No tag was made.

**Readings, logged.**
- **Where the README sentence goes.** The amendment says "in the last section, beside the Patreon line". The Patreon
  line is in "Support", the section before "Licence", so the sentence sits beside it there.
- **CONTRIBUTING's licence section is kept,** as the amendment says. It still describes contributions "accepted under
  the Apache License 2.0": the terms of any contribution, which today means the author's own branches.
- **The scan.** The new files tripped the scan once: the `CODEOWNERS` line carries W7 as one word. The scan now allows
  that exact line (`codeowners`), and `test_scan.py` checks the line as allowed and the account name elsewhere as
  flagged. `tools/scan_secrets.py` itself is unchanged.
- **No new access token was needed.** Pushes go over SSH, and the pull request is opened with the existing token.

**Hygiene.**
- **The drafts folder.** `review-images/` is ignored.
- **No stray drafts.** No section drafts sit outside `build/`.
- **The latest bot commit is clean.** `17ecfaf`, the first bundle commit, adds 233 files, and every one is a
  `.sigstore.json` bundle.

**After Part 1:**
- 558 tests pass (552 before; 6 new: the four above and two scan cases);
- Ruff is clean;
- the identifier scan is clean on the full tree, the new files among it, and the git identity scan is clean on every
  reachable commit;
- **CI on the branch** (`6090196`, pull request 3): `ci` run 37718304005 passed. Its jobs were the scan, and the tests
  on Python 3.11 and 3.13, which took 734 s and 509 s. `dco` (37718303983) and `sign` (37718284750) passed too. `ci` ran
  once, on the pull request only, as the trigger set after the merge intends.

**Not in Part 1, and not done:**
- any GitHub setting;
- tagging or releasing;
- Kickoff 39;
- the Braket adapter (Kickoff 02);
- any provider submission.

## 21. Amendment A11: fixes from the first public trial (7 October 2026)

**The trial.** Codex, in run mode, worked from the public address alone, at `52fea94`. Its marks were 35 PASS, 14 FAIL
and 4 CANNOT CHECK.

**What passed:**
- the installs, the Python block and the three examples;
- the three independent recomputations: k for 106-107 and 20-21, the payoff at 35.55%, and Kickoff 35 at r 0.8616 and
  9 of 18;
- the manifest and the acceptance table;
- four signatures, the three negative controls and the transparency-log entry;
- the scan over the whole history.

**Where the fourteen FAILs went.** A11 sorts them as follows, and names the IDs given here. The trial's own report,
which would list every FAIL by ID, is not in this repository. A per-item list needs it.

| group | count | IDs named in A11 | disposition |
|---|---|---|---|
| the trial's own mistakes | 5 | — | corrected in the rubric (r1) |
| closed by A10 Part 1, or by settings the author made on 7 October | 4 | — | nothing more here |
| the organisation's and Patreon's pages | 2 | H4a (with R-C) | the author's (A11, "For the author") |
| this amendment | 3 | C5, C2, G3/D2 | fixes 1, 2 and 3 below; the small fixes of item 4 answer A6, A7 and G3 |

**The rulings, as A11 records them.**
- **R-A (the job IDs; the trial's Blocker H1b).** The eleven IBM `meta.job_id` values stay. They are provenance, kept
  on purpose since the first implementation and listed in a column of the data README's table. They are not
  credentials or account identifiers. The Open Quantum task IDs and the Braket task ARNs were left out and stay out.
  No history is rewritten. `data/README.md` now says so under Formats ("Job IDs").
- **R-B (the organisation's contact; Blocker H4c).** The organisation's public contact address is approved. It
  appears nowhere in this repository, and nothing here changed.
- **R-C (the Patreon page; H4a).** It is the author's page, out of scope here.

**Two of the author's rulings, made when A11 arrived:**
- **The merge method.** A11's pull request is merged with a merge commit, not squashed. A11 says the repository is
  squash-only, but it is not: merge commits, squash and rebase are all allowed. A squash with only the pull request's
  title as its message would drop every `Signed-off-by` line from `main`.
- **The title.** `.zenodo.json` carries A11's title, "Manacitra: a map of your qubits". `CITATION.cff` and the
  README's citation line take the same title, so that all three agree.

**1. `report` says what it reports (C5).**
- **Before**, `manacitra report ibm_fez/k31-map.json` printed only the table:

  ```
  | pair | k_A | k_B | published x |
  |---|---|---|---|
  | [106, 107] | 1.061 | 1.014 | 0.0160 |
  ```

- **Now**, it prints what `verdict` prints, byte for byte, then a blank line, then the table:

  ```
  Kickoff 31 (the map)
    processor: ibm_fez
    UTC: 2026-10-05T12:36:54.116023Z
  read as qiskit-adjacent; all 27 pairs
  verdict: DIAGNOSTIC  (map rule (Kickoff 31))
    r_split_A = 0.8677
    r_AB = 0.8213
    p_AB: p < 1/10000 (0 of 10000)
    r_AB_given_x = 0.8162
    r_Ax = -0.1789
    [ ] noise: r_split < 0.3
    [x] r_split >= 0.5
    [x] r_AB >= 0.4 with p < 0.05
    [x] r_AB.x >= 0.3
    [x] |r_Ax| < 0.5
    [ ] redundant trigger

  | pair | k_A | k_B | published x |
  ...
  ```

- **How.** Both commands call one function, `cli.context_and_verdict`: the context from `meta` (kickoff, processor,
  UTC time), the reading and the pair set, then `verdict_lines`. So `verdict` gained the three context lines too, and
  A8's tests that began at "read as" now find that line among the output.
- **Tests.** `test_report_gives_the_verdict_before_its_table` runs on `ibm_fez/k31-map.json` and on
  `rigetti_cepheus_1_108q/k40-map.json`. It checks that `report`'s output begins with `verdict`'s, followed by the
  table, and that the header names the processor and the reading. `docs/index.md` section 4 describes the output.

**2. The simulator is not a dry run (C2).**
- **The first line.** `manacitra map` now prints `local simulation; nothing sent to a provider` first when the backend
  is local. It prints `dry run; nothing sent; add --submit to submit` first on a provider backend without `--submit`.
  The old last line of a dry run ("nothing was sent. Add --submit to send it once.") is gone, since it said the same.
- **`map --help`** and the module docstring carry both sentences.
- **The README's sentence** (in "Install and try it") now reads: "a provider backend is a dry run unless `--submit`
  is given; the simulator runs at once, on your machine, and sends nothing". CONTRIBUTING's rule and `docs/index.md`
  section 6 say the same.
- **Tests.** `test_the_simulator_says_it_is_local`, `test_ibm_is_a_dry_run_without_submit` (its first line) and
  `test_map_help_says_both`.

**3. The payoff recompute, documented (G3, D2).**
- **The data README** now gives the four facts the trial had to infer: the prior map is Kickoff 32's dense condition,
  not `k31-map.json`; each R1 to R8 ran twice and is pooled per pair (16,000 shots); the fidelity is the squared
  Hellinger overlap against `circuits[j].ideal`, on uncorrected counts, state order q0 + 2 q1; and the published pick
  uses the x recorded at submission. It also gives both picks and the two mean errors. Finding 4 in the README says
  the same in one sentence and names `examples/03_pick_pairs.py`.
- **Independent check.** The values come from `tests/_independent_readings.py`'s new `k33_payoff`, which does not
  import the package. It gives the map's pick 106-107, 88-89, 151-152, 94-95, 142-143, 129-130, 13-14, 114-115, and
  the published pick 22-23, 5-6, 85-86, 70-71, 114-115, 123-124, 142-143, 106-107. Pooled shots are 16,000 per circuit
  per pair. The mean errors are 0.002213 and 0.003434, which is 35.55% less.
- **One correction to A11.** These picks are what `examples/03_pick_pairs.py` prints, not "the README's pick": the
  README does not list them.
- **Tests.** `tests/test_payoff_recompute.py` checks that the example (through the package) prints those picks and
  errors, that the record's order implies the pooling, that the archived analysis's picks agree, and that both READMEs
  say it.

**4. Small documentation fixes (G3, A6, A7).**
- **Setup.** The clone block creates and activates a virtual environment before `pip install`. `pip install -e
  ".[dev,aer]"` is named as the install that gives `pytest`, beside the clone block and beside the reproduction
  sentence.
- **The Python block** is labelled "paste this into a Python session". That was the runner's choice: the README's
  three examples are already files.
- **Sealing.** Under picture 6 there is now a four-command example: `seal`, `reveal`, `verify`, and a one-byte change
  that gives NO MATCH with exit status 1, all run here before writing. One sentence says what the record shows: the
  file existed when its hash was posted, and the time comes only from where it was posted, because the record's
  `sealed_utc` is the sealing machine's clock.
- **The transparency log.** `docs/index.md` section 9 says where a bundle's `logIndex` is (under
  `verificationMaterial.tlogEntries`) and gives the search page. It also says that `sigstore verify` needs no account,
  while the Actions job logs need a signed-in GitHub account.
- **`CITATION.cff`'s abstract** names the Rigetti Cepheus-1-108Q runs, through Open Quantum and Amazon Braket, beside
  the IBM and simulated ones.
- **A fixed version.** The citation paragraph says how to cite a commit until `v0.1.0` is tagged. The release
  follow-up removes that sentence.
- **`.github/FUNDING.yml`** gives the Patreon page as `custom:`. `test_the_three_patreon_references_agree` checks it,
  the README's Support section and `pyproject.toml`.
- **`.zenodo.json`** is exactly A11's text. `test_the_zenodo_metadata_matches_the_citation` checks that it parses, and
  that its title and creator are `CITATION.cff`'s. The README has no topics line, so the keyword check is skipped, as
  A11 allows.
- **A slip of mine, fixed.** `docs/index.md` section 4 said "the kept share chose the better pairs on ibm_fez"
  twice in one sentence, a slip from A8. It is fixed.

**5. A bug A10 Part 2's step 5 test found: re-signing a changed file.**
- **What happened.** The step 5 test merged a change to `data/README.md` (pull request 4, merged as `ba0c558`). The
  signing run that followed, 37722980126, failed: the Sigstore action refused to overwrite the file's existing bundle
  ("Refusing to overwrite outputs without --overwrite").
- **What it meant.** No signed file had changed before, so re-signing had never run. Until a fix lands, the bundles of
  `data/README.md` and `data/SHA256SUMS` on `main` cover their earlier contents, and checking those two files against
  their bundles fails.
- **The ruleset is not the cause.** The rules on `main` block deletion and force-pushes, and the run failed before
  it pushed anything.
- **The fix.** `sign.yml`'s `sign-files` job now removes the old bundles of the files it is about to sign, in a step
  just before Sign. This amendment changes both files again, so its merge re-signs them.
- **The test.** `test_a_changed_file_loses_its_old_bundle_before_it_is_signed_again` checks the step and its place.
  With the step removed, it fails.

**After the amendment:**
- **Tests:** 570 pass (558 before; 12 new);
- **Ruff:** clean;
- **The identifier scan:** clean on the full tree, the new files among it. `.zenodo.json` carries "Dogma LLC", which
  the ownership allowance already covers;
- **The git identity scan:** clean on every reachable commit;
- **Data:** only `data/README.md` and its line in `data/SHA256SUMS` changed under `data/`.

**Merge and release (8 October 2026).**
- **The merges.**
  - Pull request 4, A10's step 5 test, was merged as `ba0c558`.
  - Pull request 5, this amendment, was merged as `05de88e`, with a merge commit, by the author's ruling. Its checks
    had passed: `ci` 37723470730, `dco` 37723470966 and `sign` 37723450747.
  - The signing run on `main` after the merge (37724865784) re-signed `data/README.md` and `data/SHA256SUMS`, with the
    stale-bundle fix in place. The bot committed them as `d37d0a2`.
- **Checked before tagging.** All 233 signed files in the tree verified with `sigstore` 4.5.0 against
  `…/sign.yml@refs/heads/main`, and every file in `data/` has a bundle. The git identity scan was clean on 70 commits.
- **The tag.** `v0.1.0` is annotated and unsigned, as the author chose. It is on `d37d0a2`, not on the merge commit, by
  the author's ruling, so that the release and its archive carry bundles that verify. On the merge commit, the two
  files' bundles were still the stale ones.
- **The release.** It was published at <https://github.com/dogma-guru/manacitra/releases/tag/v0.1.0>, with the 0.1.0
  section of `CHANGELOG.md` as its notes.
- **The release's signing run, 37726252431.** `gate`, `build-release` and `sign-release` passed. The release carries
  the sdist, the wheel and `SHA256SUMS`, each with its `.sigstore.json` bundle.
  - **Not in the plan.** The action also signed and attached GitHub's two source archives (`v0.1.0.tar.gz`, `v0.1.0.zip`).
- **The asset, verified from a fresh download:**

  ```
  $ sigstore verify identity manacitra-0.1.0-py3-none-any.whl --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.1.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.1.0-py3-none-any.whl
  ```

  - The sdist and `SHA256SUMS` verify too, and `shasum -a 256 -c SHA256SUMS` passes on both packages.
  - **The negative control.** Against `…@refs/heads/main`, the wheel fails (exit status 1).
- **The DOI.** Zenodo archived the release as "Manacitra: a map of your qubits", v0.1.0. The version DOI is
  `10.5281/zenodo.23228519`, and the concept DOI, for every version, is `10.5281/zenodo.23228518`. The author confirmed
  both from Zenodo's GitHub page. The follow-up branch `chore/v0.1.0-doi` makes these changes:
  - the version DOI goes into `CITATION.cff` and the README's citation;
  - the badge, linking to the concept DOI, goes at the top of the README;
  - the fixed-commit sentence is removed;
  - `CITATION.cff`'s `date-released` (2026-10-05 before) and the CHANGELOG heading ("unreleased" before) are set to
    the release date, 8 October 2026.

  `test_the_release_doi_is_cited_everywhere` checks all of this.

## 22. The README restructured (8 October 2026)

**Why.** The author asked for a README that is easy to follow, with links within it and with sections broken out
where that is the standard way. A survey of thirteen research projects and guides found them all under about 1,150 words:
- quantum and physics research software: Mitiq, qiskit-experiments, qiskit-device-benchmarking, Cirq, ReCirq,
  PennyLane and QuTiP;
- reproducible-research guidance: Papers with Code's research-code guide, rOpenSci, the Turing Way, the AEA
  replication template, Standard Readme and Make a README;
- two scientific Python libraries: scikit-learn and astropy.

Manacitra's README had 6,100 words. The common order is what it is, install, a minimal example, links to the
documentation, citation, and the licence last. Papers with Code's guide keeps a table of results in the README, each tied
to a command. A subagent made the survey, from the projects' own pages; its counts are approximate, and the author did
not take it as a ruling.

**What moved, unchanged.** The text was cut from the README at exact line ranges, into four pages in `docs/`:
- `docs/findings.md`: the reproduction note, the ten findings (each with an anchor, `#finding-1` to `#finding-10`), the
  whole-chip picture, the flagged-pairs note, and what has not been shown;
- `docs/method.md`: the six pictures and the sealing example;
- `docs/kickoffs.md`: how the results were made, with the kickoffs table;
- `docs/install.md`: the plain-package install, the extras and the provider backends, and the checks made before
  anything is sent.

Every line of the old README is on one of the five pages word for word, except six lines, all deliberate: "in the
README" became "in the README and on this page"; two bold labels became headings; "Every result above" became a link to
the findings; the "long version" pointer moved into the documentation list; and the plain-package paragraph was split
under a heading. Image and file paths were rewritten for the `docs/` folder.

**The README now** has 125 lines and about 1,900 words. It carries:
- the name, the DOI badge and a one-line contents list;
- "What it does", with the chip map (picture 2, with its explanation) under it, and `pick --by level` named beside
  the kept share (both from the author's review of the first draft: the chip map is what explains the project at a
  glance, and the table's rows 8 and 9 rely on the plain level);
- a table of the ten findings: the number links to the full finding, then the finding's own bold headline word for
  word, the processor, the kickoff and date, and the verdict as the kickoffs table gives it;
- what would discredit the map, and the Limits, unchanged;
- one picture, the pipeline, with a link to the method;
- install and a quickstart;
- three commands to reproduce the numbers;
- a documentation index;
- citation, support and licence, the licence last.

**One correction while building the table.** Finding 10's verdict cell first showed only "the per-program pattern HOLDS
a day later", which left out the kickoff's other verdicts. It now reads as the kickoffs table does: "SPREAD, MIXED, DOES
NOT; the per-program pattern HOLDS a day later".

**The tests.**
- `tests/test_readme_numbers.py` reads the README and its four pages together as one text, so every number it checked
  is still checked wherever it now sits, and a retired phrase cannot come back on any of them. Three checks of image
  paths now read the page and path each image moved to.
- New: `test_the_findings_table_matches_the_findings` checks that each row's headline is the finding's own sentence,
  that its kickoffs are the ones the finding names, and that every capitalised verdict word is in that kickoff's row of
  the kickoffs table. Changing one headline word makes it fail.
- New: `test_every_link_resolves` checks every relative link and in-page anchor on all five pages. A broken anchor
  makes it fail.
- `docs/index.md` points to the new pages, and says the README's checks cover them.

**After the change:** 578 tests pass (571 before; 7 new: the table check, a link check per page, and the front page's
pictures and `--by level` sentence); Ruff is clean;
both scans are clean. Nothing in `data/` or `src/` changed, and no number changed.

## 23. Release v0.1.1 (8 October 2026)

**What it carries.** The README restructured (section 22). No behaviour, data or published number changed since
`v0.1.0`. The version is 0.1.1 in `pyproject.toml`, the package, `CITATION.cff` and the README's citation, and
`test_the_version_is_the_same_everywhere` keeps them together, with a dated changelog entry.

**The citation's DOI, by the author's ruling of 8 October.** Zenodo mints a version's DOI only after the release, but
it archives the repository as tagged. So from this version on, the citation uses the concept DOI,
`10.5281/zenodo.23228518`, which always resolves to the latest version. The archived snapshot is then correct as
tagged, and a release needs no DOI follow-up. The README names v0.1.0's own DOI, `10.5281/zenodo.23228519`, for an
exact citation. `test_the_citation_uses_the_concept_doi` checks both.

**The release path is unchanged:** the merge, then signing on `main` (a bundle commit only if a signed file changed),
the annotated tag, the release with the changelog's 0.1.1 entry as its notes, and `gate`, `build-release` and
`sign-release`.

**The release (8 October 2026).**
- **The merge.** Pull request 8 was merged as `0b2ba5a`, with a merge commit, on the author's go-ahead, after its
  checks passed: `ci` 37779998272, `dco` 37779998282 and `sign` 37779992593.
- **After the merge.** Signing (37781657492) and CI (37781657441) on `main` passed. No signed file changed, so there
  was no bundle commit, and the tag is on the merge commit itself.
- **Checked before tagging.** All 233 signed files in the tree verified against `…/sign.yml@refs/heads/main`. Every
  file in `data/` has a bundle, and the git identity scan was clean on 78 commits.
- **The tag and the release.** `v0.1.1` is annotated and unsigned, on `0b2ba5a`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.1.1>, with the changelog's 0.1.1 entry as its notes.
- **The release's signing run, 37784027125.** `gate`, `build-release` and `sign-release` passed. The release carries
  the sdist, the wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0:**

  ```
  $ sigstore verify identity manacitra-0.1.1-py3-none-any.whl manacitra-0.1.1.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.1.1 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.1.1-py3-none-any.whl
  OK: manacitra-0.1.1.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages. The negative control: against `…@refs/tags/v0.1.0`, the
  wheel fails (exit status 1).
- **Zenodo.** It archived the release as v0.1.1, with its own DOI, `10.5281/zenodo.23239929`, under the concept DOI
  `10.5281/zenodo.23228518`. The concept DOI now resolves to the v0.1.1 record, so the citation and the badge point to
  the latest version with no follow-up.

**The version DOI in the README, by the author's ruling of 8 October.** The citation paragraph's example of a version's
own DOI was still v0.1.0's beside "version 0.1.1" in the citation line. It now names v0.1.1's DOI. Each release updates
that one line once Zenodo has minted the DOI, and adds the version to `VERSION_DOIS` in
`tests/test_repository_home.py`. The test checks that the README names the latest published version's DOI. The author
preferred this to wording that names no version, which would hide a number a reader might want. The repository has no
release checklist file. This step is written down here and in the test.

## 24. Amendment A12: three sentences back on the README (8 October 2026)

**The second trial.** Codex, in run mode, worked from the public address alone, at `0b2ba5a` (v0.1.1). Its marks were
41 PASS, 7 FAIL and 4 CANNOT CHECK, with no Blocker. Everything that runs, reproduces or verifies passed again:
- both installs, the Python block and the three examples;
- `report`, now byte-identical to `verdict` before its table;
- the three independent recomputations, the manifest and the acceptance table;
- four signatures, three negative controls and the transparency log entry;
- the release assets, and the scan over the whole history (78 commits, 839 blobs, nothing unapproved).

**Where the seven FAILs went**, as A12 sorts them:

| group | count | disposition |
|---|---|---|
| the organisation's and Patreon's pages | 2 | the author's; A11's text stands |
| the repository's topics, empty in the About box | 1 | the author's |
| a rubric mismatch | 1 | corrected in the rubric (r3) |
| this amendment | 3 | C2, F and B2, below |

**1. Three sentences back on the README (C2, F, B2).** The restructure of 8 October left each of them only on a
linked page. Each is now on the README itself, and the full text stays on the docs pages:
- **Under "Install and try it", beside the plain-package paragraph**, how to point an install at a clone's data:
  "Point an install at a clone's data with `manacitra --data /path/to/manacitra/data verdict ibm_fez/k31-map.json` or
  `MANACITRA_DATA`; `--data` goes before the subcommand."
- **In the same section:** "A provider backend sends nothing unless `--submit` is given; the simulator runs at once,
  on your machine, and sends nothing."
- **Under "The idea", after the sentence naming `docs/method.md`:** "The published runs predate this release, so their
  sealed predictions rest on the author's dated records; from the first public release on, new commitments can be
  checked by anyone with `manacitra seal` and the signing log."

`test_the_readme_itself_says_how_to_point_at_the_data_and_what_is_sent` checks all three on the README alone, not on
the joined pages.

**2. The release steps carry the DOI line.**
- **Where the steps live now.** A12 says to add the line "to the release steps in `docs/index.md` section 9 (or
  wherever the release steps live)". No release steps were written down anywhere, so section 9 gains a short
  "Releasing" list: the four steps v0.1.0 and v0.1.1 took.
  1. a release pull request that sets the version everywhere, with `CITATION.cff` keeping the concept DOI;
  2. the merge and signing on `main`, then the annotated tag, on the bot's bundle commit if a signed file changed;
  3. the release and its verification against `@refs/tags/vX.Y.Z`;
  4. once Zenodo has minted it, the version's own DOI in the README's citation parenthetical and in `VERSION_DOIS`.
- **The test.** `test_the_release_steps_carry_the_doi_line` keeps step 4 there.

**After the amendment:**
- **Tests:** 581 pass (579 before; 2 new);
- **Ruff:** clean;
- **The identifier scan:** clean on the full tree;
- **The git identity scan:** clean on every reachable commit;
- **Data:** nothing in `data/` changed.

**The merge method.** A12 says "squash on merge". The author's ruling of 8 October is a normal merge commit, as for
every pull request since pull request 3, so that every commit keeps its `Signed-off-by` line on `main`.

**One test assertion removed.** `test_the_citation_uses_the_concept_doi` also required that the changelog's top entry
not be "Unreleased", which held for the v0.1.1 release pull request. This amendment rightly adds an "Unreleased" entry,
so the assertion goes. What it protected, a dated entry for the current version, is still checked by
`test_the_version_is_the_same_everywhere`.

## 25. Amendment A13: placement on Open Quantum is a reading, not a measurement (8 October 2026)

**The reviewer's point.** A source review of the public repository on 8 October named one crossover:
- **The finding.** Finding 6 said Kickoff 40 "found that neither of Kickoff 37's programs had run its pairs on the
  named qubits".
- **The data README.** It says Open Quantum's placement was not recorded.
- **What was measured.** The Open Quantum programs' levels do not match the pinned levels of the same named pairs
  (r = −0.18 and 0.24).
- **What was inferred.** That the compiler placed the pairs elsewhere. It is the reading that fits, and the Kickoff 38
  scorecard called it a reading; between the scorecard and the README it became a finding.

The claim keeps its weight, and its kind changes: from a measurement to an inference stated as one, with the
alternative named. No number changed, and nothing in `data/` changed.

**The sentences, before and after:**
- **`docs/findings.md`, finding 6.**
  - *Before:* "Kickoff 40 then ran named pairs on the same processor through Amazon Braket, where the compiled program
    returned with each task shows where each pair ran, and found that neither of Kickoff 37's programs had run its pairs
    on the named qubits (r = −0.18 and 0.24 against the pinned levels). The levels depended on the program because the
    program's gates decided where the pairs went."
  - *After:* A13's text exactly. The levels of the two programs do not match the pinned levels (r = −0.18 and 0.24).
    Open Quantum records no placement, so where its pairs ran is not measured. The reading that fits is that the
    compiler placed them by the program's gate graph, as Kickoff 38's result also points to. The alternative is named:
    the same physical pairs may respond differently to differently compiled programs. The next sentence becomes "The
    levels depended on the program; on the reading above, because the program's gates decided where the pairs went."
- **`docs/findings.md`, finding 2.** "The pair names in this job are labels, not locations" becomes "The pair names in
  this job cannot be read as locations, since the route records none and the pinned run's levels do not match them".
- **`docs/index.md` (line 226) and `docs/install.md` (line 21).** "ran on other qubits than Open Quantum's programs had
  used" becomes "gave levels that do not match the Open Quantum programs' levels for the same named pairs; the reading
  is that the Open Quantum compiler placed them elsewhere, and that route records no placement".
- **`src/manacitra/backends/openquantum.py`, the module docstring.** It carried the same sentence, and A13 does not
  list it. It is public text in the package, not data, so it takes the same change.
- **Unchanged.** `docs/kickoffs.md`'s Kickoff 40 row and the README's findings table, rows 6 and 8, carry verdict words
  only: PLACEMENT, ACTIVITY, PINNED, DIAGNOSTIC and NOT SETTLED. They need no change, as A13 expected.

**The tests.**
- **The retired-phrase list** gains "had run its pairs on the named qubits", "ran on other qubits than" and "labels,
  not locations". It is checked against the README, its four pages, `docs/index.md` and every diagram.
- **`test_finding_6_kickoffs_38_and_40`** checked the old sentence around r = −0.18 and 0.24. It now checks the new one:
  the mismatch with the pinned levels, that placement on Open Quantum is not measured, and that the alternative is not
  excluded. The two correlations are recomputed as before.

**Two places, not changed:**
- **The data.** `data/rigetti_cepheus_1_108q/k38-activity.json` carries, in `meta`, the note "Kickoff 40 then showed
  directly that programs sent through this route did not run their pairs on the named qubits". It is the same overclaim,
  in an archived record. A13 says nothing in `data/` changes, so it stands, and it is reported here.
- **A clause before the reworded one.** The sentence in `docs/index.md`, `docs/install.md` and the module docstring
  still opens "On Open Quantum, a pair named in a program is not the physical pair:". A13 rewords only the clause after
  it. That opening still states as fact what A13 makes a reading. It awaits the author's ruling; one wording would follow
  finding 2's: "cannot be read as the physical pair".

**A ruling recorded here, made at A12's merge.** By the author's ruling of 8 October, a build report section for an
ordinary pull request no longer records its CI run ID. The ID exists only after a push. Recording it takes a commit
and a CI round, and then describes the commit before the one that merges. The pull request already links its checks,
and GitHub deletes Actions logs after a retention period. Run IDs are kept for releases: the signing runs and the
verification of release assets, which are tied to a tag that never changes.

**After the amendment:** 581 tests pass; Ruff is clean; both scans are clean; nothing in `data/` changed.

## 26. Amendment A14: what Kickoff 33 also scored (8 October 2026)

**The reviewer's two points.** A second source review, made on 8 October with the numbers recomputed from the raw
counts, raised two points about finding 4:
1. `docs/findings.md` said that on ibm_fez "the level was not tested as a chooser". It was.
2. The same job measured a same-day map, `k_now`, whose pick did no better than the published figures on ibm_fez. The
   documentation did not mention it.

The reviewer assumed both figures were computed after the fact. A14 says they were not: both were reference lines in
section 4 of Kickoff 33's brief, fixed before the run, beside the verdict. **The brief is not in this repository, so
it is not quoted here.** By A14's account, the rule scored the top 8 by `L_prior` and by `k_now` "for reference only",
and says "the test of a harness is the prior map, the way a user would use it". The sealed verdict is about the prior
map, so USEFUL stands.

**The archive fields**, from `archived.analysis` of each chip's `k33-payoff.json`. The field inventory already lists
all of them, so the strict comparison recomputes them at 10⁻⁶:

| field | ibm_fez | ibm_kingston |
|---|---|---|
| `gains/k_prior/G` (the verdict's) | +0.00122 | +0.00045 |
| `gains/L_prior/G` (reference) | +0.00041 | +0.00011 |
| `gains/k_now/G` (reference, the same-day map) | −0.00029 | +0.00039 |
| `gains/k_now/ci90` | −0.00095 to +0.00030 | +0.00010 to +0.00067 |
| `level_beats_k` | false | false |
| r between `k_prior` and `k_now` | 0.80 | 0.66 |
| pairs the `k_prior` and `k_now` picks share | 4 of 8 | 5 of 8 |

**Every figure in A14's new sentence was recomputed from these fields, and all of them match:**
- +0.0004 and +0.0001, against +0.0012 and +0.0004;
- −0.0003, with the interval −0.00095 to +0.00030, which rounds to "−0.0010 to +0.0003";
- +0.0004 on ibm_kingston;
- r = 0.80, and "did not pick the same eight": the picks share 4.

Nothing needed replacing.

**The sentences, before and after:**
- **`docs/findings.md`, finding 4.** A14's sentence on the reference lines follows the ibm_kingston sentence, word for
  word.
- **`docs/findings.md`, "What it has not shown", third bullet.**
  - *Before:* "On ibm_fez the kept share did and the level was not tested as a chooser."
  - *After:* "On both IBM chips the level was scored as a chooser for reference and gained less than the kept share
    did; no run has yet compared the two scores against each other under a rule naming either as the primary test."
- **The README, findings table, row 4.** The verdict cell is now "USEFUL on ibm_fez (G = +0.0012 in fidelity); NOT
  SETTLED on ibm_kingston", so the percentage does not stand alone. The table test compares capitalised verdict words
  only, so it needed no change.
- **`docs/method.md`, "Which to rank by".**
  - *Before:* "On the Rigetti processor both scores were scored against the published figures in the same payoff
    runs".
  - *After:* "On every payoff run both scores were scored against the published figures: on IBM the kept share was the
    primary test and the level a reference line; on Rigetti the reverse".
  - `docs/index.md` section 4 carried the same sentence across a line break, so it takes the same change. A8's test
    requires the two pages to agree.

**What the archive says about Rigetti, beside A14's sentence.** The author ruled on 8 October to keep A14's wording,
"on Rigetti the reverse", word for word, with the archive's record here:
- **Kickoff 40.** Its `meta.verdict_rule` is the kept share's: "USEFUL if the partial r(W, k_prior | x) >= 0.3 with p <
  0.05 …". The level was the reference beside it (`level_beats_k` is true there). So on Kickoff 40 the kept share was
  the primary test, as on IBM.
- **Kickoff 41.** Its rule scores "each prior score in turn (the level L_prior and the kept share k_prior)", each with
  its own verdict: the level USEFUL, the kept share NOT SETTLED.

So the archive does not support "the reverse" for Kickoff 40, and Kickoff 41 named neither score as primary.

**The tests:**
- **`test_finding_4_reference_lines`** reads each figure from the archive and compares it at the text's rounding: the
  four gains, the same-day map's interval, `level_beats_k`, r = 0.80, and that the two picks differ. It also checks
  that the findings and the table carry them.
- **`test_the_scores_compared_on_each_chip`** checks the new "every payoff run" sentence on both pages.
- **The retired-phrase list** gains "the level was not tested as a chooser".

**After the amendment:** 582 tests pass (581 before; 1 new); Ruff is clean; both scans are clean; nothing in `data/`
changed.

## 27. Release v0.1.2 (8 October 2026)

**What it carries.** Amendments A12 to A14:
- three sentences back on the README, and the release steps in `docs/index.md` section 9 (A12);
- placement on Open Quantum stated as a reading, not a measurement (A13);
- Kickoff 33's reference lines in finding 4 (A14).

No behaviour, data or archived number changed. The version is 0.1.2 in `pyproject.toml`, the package, `CITATION.cff`
and the README's citation, and the changelog has a dated entry.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`, which will
resolve to v0.1.2 once Zenodo archives it. The README's version-DOI parenthetical names v0.1.1's DOI until Zenodo has
minted v0.1.2's. That is step 4 of the release steps in `docs/index.md` section 9: one line in the README, and the
version's line in `VERSION_DOIS`.

**The release path** follows the release steps in `docs/index.md` section 9: the merge on the author's go-ahead, then
signing on `main`, the annotated tag, the release, and verifying its assets against `@refs/tags/v0.1.2`. The release's
signing run, the verification and the DOI are recorded with step 4's follow-up.

**The release (8 October 2026).**
- **The merge.** Pull request 13 was merged as `8b5e2ff`, with a merge commit, on the author's go-ahead, after its
  checks passed.
- **After the merge.** Signing and CI on `main` passed. No signed file changed, so there was no bundle commit, and the
  tag is on the merge commit.
- **Checked before tagging.** All 233 signed files in the tree verified against `…/sign.yml@refs/heads/main`, and the
  git identity scan was clean on 88 commits.
- **The tag and the release.** `v0.1.2` is annotated and unsigned, on `8b5e2ff`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.1.2>, with the changelog's 0.1.2 entry as its notes.
- **The release's signing run, 37840172347.** `gate`, `build-release` and `sign-release` passed. The release carries
  the sdist, the wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0:**

  ```
  $ sigstore verify identity manacitra-0.1.2-py3-none-any.whl manacitra-0.1.2.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.1.2 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.1.2-py3-none-any.whl
  OK: manacitra-0.1.2.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages. The negative control: against `…@refs/tags/v0.1.1`, the
  wheel fails (exit status 1).
- **Zenodo.** It archived v0.1.2 with its own DOI, `10.5281/zenodo.23248147`, under the concept DOI
  `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.1.2's DOI, and `VERSION_DOIS` gains its line.

## 28. Amendment A15: `pick` ranks the kept share by its distance from the ideal (10 October 2026)

**Why.**
- **Where it went wrong.** `manacitra pick` ranked pairs by the kept share, highest first, which treats k as "more is
  better". It is not: k = 1 is a pair that kept exactly the gap of 0.037765, and a pair whose k is far above 1 is not
  keeping more; its two circuits are being pulled apart by an error.
- **The archive shows it.** In Kickoff 35's whole-chip maps of ibm_fez, read from `k35-day2.json` and `k35-day3.json`,
  the usable pair (plain level at least 0.5) with the highest k on both days is 33-34. Its k is 4.52 and 4.66, at a
  plain level of 0.507 and 0.520.
- **Where it hardly mattered.** In the published IBM runs the kept shares stay near 1: the largest k is 1.06 in
  Kickoff 31's map and 1.07 in the Kickoff 33 prior map. There the change is small (below).

**The change:**
- **`layout.py`.** It gains `pick_by_kept_share(k, n, level=None)`: it drops pairs below the dead-pair floor when
  levels are given, then takes the n smallest |1 − k|, ties to the lower index. It also gains `usable_pairs` and
  `kept_share_outliers`. `pick_pairs` is unchanged, and `--by level` and `--by x` still use it.
- **`cli.py`.** `--by kept-share`, the default, uses the new ranking. `--by kept-share-highest` gives the rule as run in
  Kickoff 33, highest k first, so the archived pick can be reproduced from the command line. After the ranked list, a
  blank line, then how many usable pairs have k above 1.2 or below 0, and the three furthest from 1 with their k and
  plain level.
- **Unchanged.** `verdicts.top_n` is unchanged except for one docstring line ("As run in Kickoff 33 (highest k); `pick`
  now ranks by |1 − k|, Amendment A15."). It still reproduces Kickoff 33's archived analysis, and every reproduction
  test passes unchanged.
- **`examples/03_pick_pairs.py`.** The archived reproduction and its 35.6% line are kept exactly. After them it prints
  the pick under |1 − k| and which pairs change.

**The default pick on the Kickoff 33 prior map, Kickoff 32's dense condition.** A15 asks for this to be reported, not
asserted. Highest first gives the archived pick: 106-107, 88-89, 151-152, 94-95, 142-143, 129-130, 13-14 and 114-115.
Under |1 − k| it is 151-152, 94-95, 142-143, 129-130, 13-14, 88-89, 114-115 and 22-23. **One pair changes**:
- 106-107 (k 1.067, |1 − k| = 0.067) leaves, and 22-23 (k 0.937, |1 − k| = 0.063) joins.
- Their distances from 1 differ by 0.003, against a shot noise in each k of about 0.05.

So the published pick is unaffected within shot noise, as A15 expected, but it is not identical.

**Readings, logged.** Each is a place where the code or the files differ from A15's text:
- **`pick` refuses both test files.** `manacitra pick` refuses `k35-day3.json` and `k32-isolation.json`: they are not
  map runs (Amendment A8). So A15's tests "under `--by kept-share-highest` …" cannot run from the command line. They test
  the same rankings, `pick_pairs` and `pick_by_kept_share`, on the kept shares and levels those files carry.
- **33-34 is first only among usable pairs.** On Day 3, highest first over all pairs puts 27-28 first (k 4.79, at a plain
  level of 0.227, a dead pair), then 33-34. A15's reason, "the highest k among pairs that pass the dead-pair filter",
  holds; the test asserts it over the usable pairs.
- **Two corrections to A15's numbers.** A15 said the Kickoff 33 map's "largest k 1.06". That is Kickoff 31's map; the
  prior map Kickoff 33 picked from has 1.07. A15 also said the published pick is "unaffected". It changes by one pair,
  within shot noise. `docs/method.md` gives both as recomputed.
- **The option name.** A15 calls the published-score ranking `--by published`. The option is `--by x`.
- **Where the README line went.** The README's "What it does" said `pick` ranks "highest kept share first", which is
  now wrong, so the sentence changes there. That serves as A15's one README line, and no second line is added under
  "Install and try it".
- **The pipeline diagram.** It said Pick returns "the n pairs that kept the most". It now says "the n pairs closest to
  k = 1", and so do its alt texts in the README and `docs/method.md`. Only `pipeline.svg` and `pipeline.png` were
  regenerated; the other eight diagrams are byte for byte.

**The tests:**
- **`tests/test_layout.py`, three new tests.**
  - A synthetic map: the k 4.6 pair is not picked, the k 1.0 pair comes first, and a dead pair is left out.
  - Kickoff 35, Day 3, read from the file: 33-34 is first among usable pairs highest first, and not in the default top
    8.
  - The Kickoff 33 prior map highest first gives the independent literal `INDEPENDENT["pick_by_map"]`.
- **`test_pick_by`** now covers `kept-share-highest`, and checks the default against |1 − k|.
- **`test_the_distance_from_the_ideal_paragraph`** recomputes the paragraph's numbers. It caught one slip in my first
  draft: "0.004" for what is 0.0033 (rounded to 0.003).
- **The retired-phrase list** gains "highest kept share first" and "the n pairs that kept the most".
- **The two `pick` output helpers** in the tests read the ranked lines before the blank line.

**After the amendment:** 587 tests pass (582 before; 5 new); Ruff is clean; both scans are clean; nothing in `data/`
changed, and every archived number reproduces.

## 29. Release v0.2.0 (10 October 2026)

**What it carries.** Amendment A15 only (pull request 15, merged as `e2b61a5`; section 28): `manacitra pick` ranks
the kept share by its distance from the ideal, |1 − k|, after the dead-pair filter, and reports pairs with k above 1.2
or below 0; `--by kept-share-highest` gives the rule as run in Kickoff 33.

**Why 0.2.0, not 0.1.3, by the author's ruling.** The default of `manacitra pick` changed, so a script that calls it
gets different pairs. The minor number marks that, and the changelog entry says so: to get 0.1.x's ranking, use
`--by kept-share-highest`. On the Kickoff 33 map the new default swaps one pair (106-107 for 22-23), whose distances
from 1 differ by 0.003 against shot noise of 0.05. `verdicts.top_n` and every archived reproduction are unchanged.

**The version** is 0.2.0 in `pyproject.toml`, the package, `CITATION.cff` (with `date-released: 2026-10-10`) and the
README's citation, with a dated changelog entry. `test_the_version_is_the_same_everywhere` keeps them together.
`test_the_citation_uses_the_concept_doi` pinned `date-released` to 2026-10-08. It now checks that the date is the one
in the current version's changelog entry, so that a release no longer needs that test edited.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The
README's version-DOI parenthetical names v0.1.2's DOI until Zenodo has minted v0.2.0's (release step 4).

**The release path** is the release steps in `docs/index.md` section 9: the merge, signing on `main`, the annotated
tag, the release, and verifying its assets against `@refs/tags/v0.2.0`. The merge, the tag, the release and its
verification, and the DOI are recorded with step 4's follow-up.

**The release (10 October 2026), by the author's go given in chat on 10 October.**
- **The merge.** Pull request 16 was merged as `bcc3cff`, with a merge commit, after its checks passed.
- **After the merge.** Signing and CI on `main` passed. No signed file changed, so there was no bundle commit, and the
  tag is on the merge commit.
- **Checked before tagging.** All 233 signed files in the tree verified against `…/sign.yml@refs/heads/main`, and the
  git identity scan was clean on 94 commits.
- **The tag and the release.** `v0.2.0` is annotated and unsigned, on `bcc3cff`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.2.0>, with the changelog's 0.2.0 entry as its notes.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0:**

  ```
  $ sigstore verify identity manacitra-0.2.0-py3-none-any.whl manacitra-0.2.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.2.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.2.0-py3-none-any.whl
  OK: manacitra-0.2.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages. The negative control: against `…@refs/tags/v0.1.2`, the
  wheel fails (exit status 1).
- **Zenodo.** It archived v0.2.0 with its own DOI, `10.5281/zenodo.23281215`, under the concept DOI
  `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.2.0's DOI, and `VERSION_DOIS` gains its line.

## 30. Amendment A17: findings 11 to 13, the reuse runs of Kickoffs 43 to 47 (10 October 2026)

**Why.** The author ruled on 10 October 2026, in chat, that the work stays open, with no patent filing, and that the
findings of Kickoffs 43 to 47 go public in this repository, then on the site, draft first. This section records the
draft. The merge and the 0.3.0 release wait for the author's go, given after he has read the findings rendered on the
branch.

**Order.** A17 starts after A16 was complete. Pull request 17 (v0.2.0's DOI) merged as `c348ea6` at 12:01:57 UTC, and
the branch `findings/reuse-k43-k47` starts there. Before that, the work was read-only: the sources were read, the
citations checked, and the recompute tried on copies outside the repository.

**Sources.** The five hand-backs (code, inputs, records, reports and checksums), the five scorecards, Kickoff 43's
Amendment A1 and the five kickoff texts. Nothing whose name contains "SEALED" was read. Every file in each hand-back
matched its checksum list, and each archive matched its published SHA-256. Each data file names its sources by file name
and SHA-256 and gives its archive's SHA-256 (`meta.sources`, `meta.source_archive_sha256`).

**The data: six files in `data/ibm_fez/`.**
- **The files:**
  - `k43-map.json` (6.4 MB): Kickoff 43's Job 1, in the format of a Kickoff 35 day.
  - `k43-reuse.json` (1.5 MB): Job 2's 80 circuits, the circuits' sources and structure, and the placements.
  - `k44-reset.json` (37.3 MB): 48 circuits of 180-bit keys, the largest file in `data/`.
  - `k45-collapse.json` (16.6 MB), `k46-middle.json` and `k47-wait.json` (0.1 MB each).
- **Kept:** the counts as IBM returned them, each run's own analysis under `archived`, the published figures the
  analyses read, the chains, the refocusing record (the sequence, its spacing, the pulses on each qubit, the idle
  windows before and after), the calibration stamps in UTC, and the job IDs.
- **Dropped:** the instance's name and every account and plan detail; every dollar amount, cap and estimate; the gate
  and usage records beyond the charged seconds; IBM's `details` list; the reports, logs and predictions; and folder names
  and paths (file names stay, `path` became `file`, and a key naming a source folder now names the kickoff).
- **Changed form:** NaN, written by the source for the map rule's unmeasured inputs, became null.
- **Checked:** the converter, a scratch tool outside the repository, refused any output containing the instance's
  name, a dollar sign, a home path or a source folder's name. The identifier scan then passed on every new file.
- **Two record changes before the recompute:** Kickoff 47's refocusing record keeps the pulses and windows in one place
  (`refocusing`), not twice. Kickoff 46's file keeps the figures published under the 05:52:36 UTC stamp, which its check
  read at 06:19 UTC (`published_at_check`).

**The circuits' licence.** QR-Map names RevLib and QASMBench as the sources of its circuits. The files used are:
- **XOR_5, BV_10 and Sym_9:** from the CaQR repository at commit `0b935d96…`, which carries no licence file (GitHub's
  API, 10 October 2026). RevLib's site states no terms for its files.
- **Mul_13:** from QASMBench at commit `357b9423…`, whose BSD-style licence allows redistribution. QASMBench credits the
  multiply circuit to a repository that carries no licence.

The licences are therefore unclear for all four, and by A17's rule only their hashes are archived, with a script.
`tools/fetch_reuse_circuits.py` downloads each file at its commit into an empty folder, refuses it if its SHA-256
differs, and recomputes its exact ideal output with Qiskit's statevector. Against the archive the largest total
variation was 2.3·10⁻¹⁵, fetched on 10 October. The script does not rebuild the compiled reuse circuits: they came from a
reimplementation of QR-Map's Tapering, written for the study and not in this repository. Whether to publish it is the
author's ruling (the review packet says why).

**The recompute.** `tests/_reuse_runs.py` is a test helper, not part of the package, and no command was added.
- **What it ports:** each run's analysis, reading the data files: F, G and the bootstrap of Kickoff 43, its chain
  search under all three scores, and the probes and verdicts of Kickoffs 44 to 47.
- **Reuse:** the map of Job 1 is computed by the package's own Kickoff 35 functions (`full_chip_day`,
  `persistence_day`, `full_chip_levels`, `map_verdict`).
- **Bootstraps:** each keeps its run's seed and order of random draws.
- **Under numpy 2.5.3, the runs' version:** every archived number reproduces, intervals included. The largest
  difference is 2.2·10⁻¹⁶, in the map's correlations. The chain search finds every archived chain, score and count.
- **The cases:** `tests/_reproduce.py` gains six (the map, the run, and Kickoffs 44 to 47), with their required verdicts.
- **Relaxed fields:** 330, the intervals and what is computed from their widths, each marked "resampled-shots" (10⁻³),
  as Kickoff 33's are, and enumerated in `test_the_marked_fields_are_exactly_the_intended_ones`.
- **Excluded, with reasons:** labels; four rounded copies of numbers compared in their own files; an integer computed
  from an interval's width; and the fits' poorly constrained decay times, whose last digits move with the solver's
  tolerance. 143's fitted offset and its error, which the text gives, move by about 10⁻⁹ and are compared.

**The text.**
- **`docs/findings.md`:** findings 11 to 13 under A17's headlines, and six bullets under "What it has not shown".
- **`README.md`:** rows 11 to 13, "Thirteen findings, from runs on 5 to 10 October 2026", and the new limit line.
- **`docs/kickoffs.md`:** rows 43 to 47.
- **`data/README.md`:** the six files, their formats, the recompute, and what was left out.
- **`docs/index.md`:** three rows in the table of where each number comes from, and two date and count lines.
- **The figure:** `docs/diagrams/reuse-wait.svg`, drawn by `docs/make_diagrams.py`. The other nine diagrams rebuild byte
  for byte.

**Readings, logged.** Each is a place where the text departs from a hand-back report or from A17's wording; the review
packet lists them with reasons.
- **Three roundings, corrected by the tests:** chain J in Kickoff 46 is F 0.074, not 0.075; the healthy chain in Kickoff
  45 is 0.829, not 0.830; the low end of H_repeat's interval is −0.021, not −0.022. Each report had rounded twice.
- **Where 143 sat:** 143 is on a never-retired line in XOR_5's and BV_10's calibration chains, the two largest gains. In
  Sym_9 its line was retired once, and in Mul_13 four times, so the text names the circuits rather than "the circuits
  that collapsed".
- **The 05:52:36 stamp** is dated by Kickoff 46's check record (06:19 UTC). Under all three stamps, the region's published
  readout, T1 and T2 figures were the same; the text says so beside "a later calibration".
- **144's wait loss:** the text names the two measures it compares, Kickoff 46's P(1) after 3.37 µs and Kickoff 47's
  rise over 3.4 µs.
- **The "Three processors, three days" limit** now says "of findings 1 to 10", beside A17's new line.

**The tests:**
- **The counts:** 634 pass, against 587 on `main` (47 new).
- **`tests/test_readme_numbers.py`:** `test_finding_11`, its circuits test, `test_finding_12`, `test_finding_13` and
  `test_the_reuse_wait_picture` check every number in the new text against the recompute.
- **The existing tests updated:** the dates, the table's thirteen rows, the new kickoff rows, and three retired phrases,
  among them the corrected "collapses on every chain tried that contains 143".
- **`tests/test_reuse_circuits.py`:** checks the fetch script without the network.
- **`tests/test_data_meta.py`:** allows 10 October.
- **`tests/test_field_inventory.py`:** mutates one field each of Kickoff 43 and Kickoff 47.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, with the vocabulary list.
- **The DCO check and the git identity scan:** clean on the branch.
- **`data/SHA256SUMS`:** gains the six files. The signing workflow signs them on `main` after the merge.

**Ruling R1 (the author, 10 October 2026, 13:10 UTC), on the review packet's three questions:**
- **The build step stays out.** No Tapering reimplementation, no Tapering results and no compiled reuse circuits enter
  the repository (logged in the author's deferred register as D-02). `data/README.md` says what a reader needs to rerun
  the circuits.
- **The six data files stay plain JSON, without Git LFS.** GitHub's source archive, which Zenodo keeps, would carry
  only pointers, and the packages do not include `data/`.
- **The continuation paragraphs stay.**
- **One wording fix.** Finding 13 and `k47-wait.json`'s description now say that the pulses went into every idle window
  long enough to hold the sequence, as the refocusing record shows: four pulses in each such window, none in the
  windows of 6 dt. `test_finding_13` checks it.
- **CI on Linux, after R1.** The pull request's tests failed on both Python versions, though they passed on the runs'
  platform. On the CI runners the bootstraps' random draws diverge from the runs', as A7 found for Kickoff 33. The
  intervals still agree within 10⁻³, but three kinds of field move by more:
  - the ratios of two interval widths, by up to 0.06;
  - Kickoff 46's per-pair d and i intervals, by up to 0.0015 over 200 other seeds;
  - Kickoff 47's combination intervals, by up to 0.00125 over 30.

  Rerunning every bootstrap under independent seeds located them. None of the 47 is in the text, and no verdict
  changes. They move from the compared list to `tests/excluded_fields.json`, each with its measured movement, and the
  283 that stay are compared at 10⁻³. The README-number tests now read the quoted interval ends from the archived
  analysis, as `test_finding_4_reference_lines` does. One, H_repeat's low end at −0.021494, rounds to −0.022 on another
  stream.
- **Ties.** The next CI run found a second kind of field that differs by platform. Kickoff 44's three split-half rank
  correlations and two of Kickoff 45's reported ranks (124 and 138 on r_3) rank tied values. Their ranks break ties by
  the order of NumPy's default sort, which differs between platforms. A stable sort or average ranks moves the
  correlations by up to 0.001. None of the five is in the text or used by a rule, and they are excluded with that
  reason.

## 31. Release v0.3.0 (10 October 2026)

**What it carries.** Amendment A17 and its ruling R1 only (pull request 18, merged as `c2ed5aa`; section 30):
findings 11 to 13, from Kickoffs 43 to 47 on ibm_fez on 10 October 2026, with their six data files in `data/ibm_fez/`,
their recompute in `tests/_reuse_runs.py`, the figure `reuse-wait.svg` and `tools/fetch_reuse_circuits.py`.

**The version, by the author's ruling (A17, ruling R1)**, is 0.3.0:
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (with `date-released: 2026-10-10`) and the
  README's citation, with a dated changelog entry. A17 fixed the entry's lead sentence: "Findings 11 to 13, from reuse
  circuits on ibm_fez on 10 October 2026, with their data. No behaviour of the package changed."
- **What keeps them together.** `test_the_version_is_the_same_everywhere`. `test_the_citation_uses_the_concept_doi`
  reads the release date from the changelog, so no test needed editing beyond the version docstring.
- **The package.** Its behaviour is unchanged: since 0.2.0, the only change under `src/` is the version line.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The
README's version-DOI parenthetical names v0.2.0's DOI until Zenodo has minted v0.3.0's (release step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. The six new data files, the edited `data/README.md`
and `data/SHA256SUMS` were signed on `main` after pull request 18's merge (the bundle commit `d0a83ae`). This release
pull request changes no signed file.

**The release path** is the release steps in `docs/index.md` section 9:
1. the merge, then signing on `main`;
2. the annotated tag, on the bundle commit if there is one, otherwise on the merge commit;
3. the release, with its assets verified against `@refs/tags/v0.3.0` and the negative control against
   `@refs/tags/v0.2.0`.

The merge, the tag, the release and its verification, and the DOI are recorded with step 4's follow-up.

**The release (10 October 2026), by the author's go given in chat on 10 October ("yes, merge when green and release
0.3.0", after ruling R1).**
- **The merges.** Pull request 18 (A17) was merged as `c2ed5aa` with a merge commit, after its checks passed. Signing on
  `main` committed the bundles of the six new data files, `data/README.md` and `data/SHA256SUMS` as `d0a83ae`. Pull
  request 19 (this release) was merged as `d31c986`, also with a merge commit, after its checks passed.
- **After the release merge.** Signing and CI on `main` passed. No signed file changed, so there was no bundle commit,
  and the tag is on the merge commit.
- **Checked before tagging.** All 239 signed files in the tree verified against `…/sign.yml@refs/heads/main`, and the
  git identity scan was clean on 106 commits.
- **The tag and the release.** `v0.3.0` is annotated and unsigned, on `d31c986`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.3.0>, with the changelog's 0.3.0 entry as its notes.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0:**

  ```
  $ sigstore verify identity manacitra-0.3.0-py3-none-any.whl manacitra-0.3.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.3.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.3.0-py3-none-any.whl
  OK: manacitra-0.3.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages. The negative control: against `…@refs/tags/v0.2.0`, the
  wheel fails (exit status 1).
- **Zenodo.** It archived v0.3.0 with its own DOI, `10.5281/zenodo.23284875`, under the concept DOI
  `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.3.0's DOI, and `VERSION_DOIS` gains its line.

## 32. Amendment A18: rerunning the wait, with code the repository owns (10 October 2026)

**Why.** Finding 13's Part B could be recomputed from the archived counts, but not rebuilt: the repository held no code
that makes its circuits, and no way to run the wait on a chain a user chooses. A18 adds that code, within the boundary
that A17's ruling R1 kept (D-02). This section records the draft. The merge, a release and any hardware run each wait
for the author's go.

**Order.** A18 starts after ruling R1 was complete: v0.3.0 released, and its DOI pull request merged as `21a93a1`. The
branch `feat/a18-wait-test` starts there. No hardware, no provider job and no contact with anyone.

**The boundary (D-02).**
- **What is not here.** No reuse compiler, no port of a published reuse-compilation method, no restore-and-route step,
  and no algorithm that chooses where to measure and reset. The wait test's measures and resets are written by hand in
  `wait_test_logical`, the same for every chain. The user names the chain; `build_wait_test` refuses one whose two
  couplers lack a CZ.
- **Sources.** Nothing was read from CaQR, QASMBench, RevLib or the R-01 study's files. Nothing whose name contains
  "SEALED" was read.
- **How it was checked.** The diff against `main` was searched, case-insensitively, for taper, qrmap, CaQR, QASMBench,
  RevLib, R-01, restore, route and routing, Sabre, reuse compil(ation), qubit reuse and dynamic circuit. The only matches
  are the two lines of `wait.py`'s docstring that state the boundary. The reconstruction file, the builder's text
  included, matches none. Every added import is from the standard library, NumPy, SciPy, Qiskit, Qiskit Aer, qiskit-ibm-runtime or the
  package itself.
- **Translation.** `to_backend` translates with Qiskit's preset pass manager at optimization level 0, with the chain as
  the layout, as Kickoff 47 translated Part B. That pass manager's routing stage runs `SabreSwap` only if `CheckMap`
  finds a two-qubit gate off the coupling map. Every CZ of the wait test is on a coupler, so nothing is routed: on both
  chains of the dry runs, the circuit as built has no swap, the same 5 CZ, and only the chain's qubits. Since ruling R1,
  `check_translation` refuses any translation that routed (a swap, a moved qubit, a qubit not named, or a changed
  two-qubit gate count; a swap translated to CZ shows in the count).

**Part B, rebuilt (`manacitra.wait.part_b`).**
- **The circuits.** Ramsey: H; a wait τ; H; measure. Echo: H; τ/2; X; τ/2; H; measure. Waits are in dt, rounded to
  twice the backend's granularity so that τ/2 is whole, defaulting to Kickoff 47's 0, 250, 500, 850, 1,000 and 2,000 dt.
  The groups run in parallel, and every circuit runs twice, the second copy in reverse order.
- **The archive did not carry enough to check them.** It recorded each circuit's operation counts and checks, not its
  instructions, and the hand-back holds the run's script, `hw_47.py` (SHA-256 `39fcc651c1c2…`, as its checksum list
  gives), but not the circuits as sent.
  - **What was added.** A file of its own, `data/ibm_fez/k47-wait-part-b-reconstruction.json` (ruling R1; the first
    draft had put the same circuits into the released `k47-wait.json`, which is now as released). It holds the 24
    circuits, instruction by instruction, made on 10 October 2026 by running the script's own Part B builder with
    Qiskit 2.5.2 onto qiskit-ibm-runtime 0.50.0's offline ibm_fez snapshot, labelled as a reconstruction, not the
    circuits as sent.
  - **Its records.** The released archive's SHA-256 (`affe9c5c832e…`); the environment; the script's SHA-256; the
    circuits' own (`circuits_sha256`, `ae2578437697…`); and the builder's Part B text, verbatim (lines 37 to 38, 128 to
    165 and 221 to 224 of the script: `GROUPS`, `TAUS_US`, `tau_dt`, `build_B` and `b_list`), which passed the
    identifier scan before it was added and holds nothing of Part A.
  - **How it was checked.** The text, run alone, rebuilds the same 24 circuits, and its order is the run's. Every
    circuit's operation counts equal those recorded from the circuits as sent. Whether the circuits are identical,
    instruction by instruction, to the ones submitted cannot be checked, because those were not saved.
- **The match.** Built for Kickoff 47's groups and waits, all 48 of `part_b`'s circuits, both copies, equal the
  reconstruction's entry for their label instruction by instruction: gates, delays in dt, qubits, classical bits and
  order. The labels follow the run's order.
- **The analysis.** `part_b_losses` is A17's Part B analysis, moved from `tests/_reuse_runs.py` into the package, not
  copied: the recompute now calls it. It draws its random numbers in the same order, so Kickoff 47's reproduction is
  unchanged. Kickoff 47's rule is `wait_loss_kind`; the floor (0.10) and the factors (3, and 3 and 2) are parameters.
  Its verdicts on the archived counts equal the archive on all six qubits.

**The wait test (`build_wait_test(chain, refocus=False)`).**
- **The circuit.** A three-line circuit on L1-M-L3, written here. M is put in superposition, and five logical qubits
  take turns on the end lines (L1, L3, L1, L3, L1), each joined to M by one CZ. The first three are retired: each is
  measured and its line reset while M waits, and the line then takes the next logical qubit on it. The last two are
  measured at the end, then M. That is 5 CZ, 6 measures and 3 resets, with no feed-forward.
- **The exact ideal.** M's result is the parity of the five end-line results, so the exact output is uniform over 32 of
  the 64 outcomes. `exact_distribution`, a branching simulator written here, computes it and agrees with Qiskit's
  statevector on a circuit without mid-circuit measurement.
- **Sensitivity.** F = cos²(φ/2) for a total phase φ gained by M, however it is split. RZ(π/2) in each wait, or in only
  one, gives F = 0.5, drops of 0.5 against the brief's 0.4 and 0.1.
- **On the snapshot.** F = 1 for both variants on both chains. M's three waits are each an end line's measure plus reset
  from the target (786 dt). XY4 inserts 40 X pulses, all on the chain.
- **What it cannot see.** A phase of a whole number of turns leaves F at 1. With the snapshot's durations, that is an
  offset of about 105 kHz. An offset whose sign switches per shot gives the same F as a steady one. `docs/method.md`
  says so, and Part B's curves, in the same job, read the loss wait by wait.
- **A correction made in the draft.** The first design had four rounds, and its third reset was followed by no new use
  of the line: two reuses, not the three the brief requires. `test_the_wait_test_is_written_out_within_its_limits`
  caught it. A fifth round makes each of the three resets followed by a new logical qubit that meets M by CZ.

**The offline tests (`tests/test_wait.py`).** These run on Qiskit Aer, with a noise pass written here: every delay on M
becomes the delay and an RZ of 2π f t. The circuits are built for a synthetic three-qubit target with round durations
(dt 4 ns; one-qubit gates 8 dt, CZ 20 dt, measure 400 dt, reset 400 dt). No vendor noise model and no device data are
used. The brief's thresholds, all met:

| test | the brief's threshold | result |
|---|---|---|
| no offset | Part B NOT REPRODUCED; \|F_refocus − F_no\| < 0.05 | NOT REPRODUCED on all three qubits; F 0.9996 and 0.9996 |
| steady 47 kHz on M | Ramsey loss at 3.4 µs within 0.03 of 0.229; echo loss < 0.02; REFOCUSABLE | 0.2263; 0.0000; REFOCUSABLE |
| | F_refocus > 0.9; F_no at least 0.3 below | 0.9994; 0.0187 |
| ±47 kHz, the sign drawn per shot | REFOCUSABLE | REFOCUSABLE (Ramsey loss 0.2276) |
| Kickoff 47's archived counts | the archived kind of loss | equal on all six qubits |

- **The arithmetic.** At 47 kHz, (1 − cos 2π f τ)/2 at 3.4 µs is 0.232. The brief's 0.229 is the value at 46.7 kHz,
  finding 13's fit, and both lie within the window.
- **A control beside the four.** White dephasing on M (T_phi 6.66 µs), which no refocusing removes, reads NOT
  REFOCUSABLE. The Ramsey loss is 0.193 and the echo loss 0.196, and the gain from refocusing is +0.003. These are tests
  of the code and the rule, not findings.

**Running it (`examples/04_wait_test.py`, `IBMCircuitsBackend`).**
- **The dry run.** By default the example builds the job for a named backend and chain. On the snapshot, with the
  defaults, that is 58 circuits and 292,000 shots, with the repository's estimate of 92.6 s. It prints the circuits and
  sends nothing.
- **IBM's estimate.** IBM gives its own estimate only for a job that exists (Qiskit Runtime's `usage_estimation`), so
  the example prints it after a submission.
- **Sending.** `--submit` needs `--cap-s` and sends through the same submit-once guard as a map. `CircuitJob` hashes the
  circuits' instructions, labels and shots, so a second send of the same circuits is refused. `IBMCircuitsBackend` turns
  the sampler's dynamical decoupling and twirling off, so each circuit runs with its own pulses.
- **After a run.** `--fetch` writes the counts and analyses them, and `--analyse` analyses saved counts.

**Docs.**
- **New:** `docs/reproduce.md`, on rerunning finding 13's Part B and the wait test, why a rerun is a new measurement
  with its own brief, and the offline tests.
- **Changed:** a line in the README's "Install and try it" and one in its Documentation list; a paragraph in
  `docs/method.md`; a row and a sentence for the reconstruction in `data/README.md`; and the changelog's Unreleased
  bullets.
- **Checked:** `test_the_wait_test_pages` checks the new pages' numbers against the code, the snapshot and the archive.
- **No new finding.**

**Signing.** The new reconstruction file, `data/README.md` and `data/SHA256SUMS` are signed on `main` after the merge.
`k47-wait.json` is as released, and it verifies against its existing bundle.

**Ruling R1 (10 October 2026): the review's fixes, before the merge.** An independent review of pull request 21 found no
blocker in the circuit mathematics or the submission guards, and recommended changes in six of nine categories. The
author took them all, with four items of Mantri's.
- **The archive comparison skipped the second copies.** It now compares all 48 built circuits, each against the
  reconstruction's entry for its label, and keeps the order and key-set checks. Six controls must fail, and do: an extra
  X or a changed delay in a circuit of either copy, a missing circuit, and none at all.
- **`wait_loss_kind` accepted invalid intervals.** NaN intervals read MIXED, and a reversed interval NOT REPRODUCED. It
  now refuses any interval that is not two finite bounds with the lower first, and a floor that is not finite. Tests
  record the strict comparisons: an upper bound equal to the floor is not below it, and a lower bound of 0 is not above
  0.
- **The offline controls were weaker than they looked.**
  - **No offset.** The test passed with both wait-test F's forced to 0. It now requires F above 0.99 for both
    variants, and a control with every wait-test shot moved to the wrong parity fails it.
  - **Switching.** The switching test passed with the switching turned off, as it must, since Part B and the wait test
    see M's phase only through its cosine. It is kept, renamed as the limitation it records. The harness is tested
    apart: each shot's sign is recorded, both signs are used in about equal numbers, and on a circuit that tells +f
    from −f (Ramsey with a quarter-turn readout, P(1) 0.92 against 0.08) each sign's shots read as their own offset and
    the whole as the mixture, 0.5. With the switching off, that test fails.
- **Identifiers could reach the ledger, the console or the logs.** The review saw a provider's error text stored
  verbatim in the ledger and raised again, and the IBM client log "Invalid instance" with the instance (on a
  fabricated object and a made-up identifier; no account was touched).
  - **The sanitizer.** `manacitra.backends.redact` replaces instance names, CRNs, account and hub/group/project
    identifiers, tokens, email addresses and home folders with `[redacted]`, and replaces first the active account's
    own instance and token, read from the client object when it is created.
  - **Where it runs.** The submit-once guard cleans provider text before every ledger write and raises only a clean
    copy, with nothing chained. Every IBM and Open Quantum method that calls its client does the same. The clients'
    log records are cleaned as they are made, and so is logging's error report when a handler fails on one.
  - **Its tests.** `tests/test_redact.py` uses made-up markers shaped like a CRN, an instance name, a token, an account
    ID, a hub/group/project and an email address, in exceptions and in log records. It asserts that none reaches the
    ledger, stdout, stderr or a log handler: through the guard on any backend, IBM's client failing to start (and
    `manacitra map --backend ibm`), the client's own discovery warning, `examples/04_wait_test.py`, and an Open Quantum
    fetch.
  - **One earlier test changed.** Open Quantum's balance-floor refusal named the saved account's local name, and an A6
    test asserted it. It now names the account by its ledger scope, the hash the ledger already used, and the test
    asserts that.
- **Unmapped circuits could still be routed.** `check_translation` now refuses any translation that routed, and a
  circuit with a CZ off the coupling map is refused in a test.
- **The documentation overstated the archive match.** `docs/reproduce.md` now says that the circuits match a dated
  reconstruction and the operation counts recorded from the circuits as sent, that identity with the circuits submitted
  cannot be checked, and links the provenance record.
- **A released, signed data file had been edited.** `k47-wait.json` is restored to its released bytes (SHA-256
  `affe9c5c832e…`) and verifies against its bundle. The reconstruction is its own file.
- **Mantri's items.**
  - The dephasing control stays.
  - `docs/reproduce.md` is in the README's Documentation list.
  - `docs/reproduce.md` says that `--cap-s` is checked against the repository's estimate and a shared ledger, and that
    the hard stop is the provider's own limit.
- **A known item, not changed here.** qiskit-ibm-runtime 0.50.0 deprecates `SamplerV2`, which `IBMBackend` and
  `IBMCircuitsBackend` use. Its successor is `qiskit_ibm_runtime.executor_sampler.Sampler`, and the old class stays at
  least three months after that release. This pull request does not migrate.

**Ruling R2 (10 October 2026), with its addendum: the log cleanup's scope confirmed, the second review's new item,
then the merge.** The cleanup was already scoped at `7a5d6fb`: it changes only the records of the loggers in one list
in `backends/redact.py` (`CLIENT_LOGGERS`: the IBM client and the IBM libraries it uses, the Open Quantum SDK's two
packages, `requests` and `urllib3`) and their children, chosen by the record's name, and passes every other record
untouched. R2's addendum corrected R2's reading of "process-wide" as "every logger"; the list is unchanged. Tests
added: an unrelated logger's record passes unchanged; a child of each listed logger is cleaned; installing twice does
not wrap twice. `docs/reproduce.md` says what the cleanup covers and that an ordinary word may be replaced. From the
addendum (a second independent review, of `ec1ae18`):
- **IBM's usage estimate.** `examples/04_wait_test.py` printed `usage_estimation` whole after a submission, and hid a
  failure to read it. It now prints only the number the client documents (`quantum_seconds`), checked to be finite,
  through `redact.scrub`, and on any failure one fixed line.
- **Two more controls.** The archive comparison must fail, and does, on a changed measurement target in a second-copy
  circuit and on two circuits swapped in order; `wait_loss_kind` refuses an interval of three bounds as well as one.

## 33. Release v0.4.0 (10 October 2026)

**What it carries.** Amendment A18, with its rulings R1 and R2 and R2's addendum (pull request 21, merged as `6b881a7`;
section 32): `manacitra.wait` (Kickoff 47's Part B for any qubits and waits, and the wait test), `examples/04_wait_test.py`,
`backends/redact.py` (provider text cleaned of account identifiers on every backend), `docs/reproduce.md`, and a new
data file, `k47-wait-part-b-reconstruction.json`. No finding changed.

**The version, by the author's go given in chat on 10 October ("release 0.4.0")**, is 0.4.0: A18 adds a module, so it is
a minor version (ruling R2).
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (with `date-released: 2026-10-10`) and the
  README's citation, with a dated changelog entry. Its lead sentence, written for this release: "Code to rerun the wait
  on hardware: Kickoff 47's Part B and the wait test, built by the package for a backend and a chain you name, with a
  dated reconstruction of Part B's circuits; and provider text cleaned of account identifiers on every backend. No
  finding changed."
- **What keeps them together.** `test_the_version_is_the_same_everywhere`.
- **The package.** Since 0.3.0, `src/` gains `wait.py` and `backends/redact.py`, and `backends/base.py`, `ibm.py` and
  `openquantum.py` change (A18), besides the version line. The packages build as `manacitra-0.4.0`; neither the wheel
  nor the sdist contains `data/`, and the wheel carries both new modules.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical names v0.3.0's DOI until Zenodo has minted v0.4.0's (release step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. A18's new data file, `data/README.md` and
`data/SHA256SUMS` were signed on `main` after pull request 21's merge (the bundle commit `9690e67`). This release pull
request changes no signed file.

**The release path** is the release steps in `docs/index.md` section 9:
1. the merge, then signing on `main`;
2. the annotated tag, on the bundle commit if there is one, otherwise on the merge commit;
3. the release, with its assets verified against `@refs/tags/v0.4.0` and the negative control against
   `@refs/tags/v0.3.0`.

The merge, the tag, the release and its verification, and the DOI are recorded with step 4's follow-up.

**The release (10 October 2026), by the author's go given in chat on 10 October ("release 0.4.0").**
- **The merge.** Pull request 22 (this release) was merged as `a152461` with a merge commit, at 23:40:49 UTC, after
  every required check had passed on its head, `69f1784`, itself.
- **After the release merge.** Signing on `main` passed. No signed file changed, so there was no bundle commit, and the
  tag is on the merge commit.
- **Checked before tagging.** All 240 signed files in the tree verified against `…/sign.yml@refs/heads/main` (A17's 239
  and A18's reconstruction file), and the git identity scan was clean on 115 commits.
- **The tag and the release.** `v0.4.0` is annotated and unsigned, on `a152461`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.4.0>, published at 23:43:31 UTC, with the changelog's 0.4.0
  entry as its notes (its wrapped lines joined, the words unchanged).
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0:**

  ```
  $ sigstore verify identity --offline manacitra-0.4.0-py3-none-any.whl manacitra-0.4.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.4.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.4.0-py3-none-any.whl
  OK: manacitra-0.4.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages, and both source archives verify. The negative control: against
  `…@refs/tags/v0.3.0`, the wheel fails (exit status 1). The wheel carries version 0.4.0, `wait.py` and
  `backends/redact.py`; neither package contains `data/`.
- **Zenodo.** It archived v0.4.0 with its own DOI, `10.5281/zenodo.23289535` (record created 23:43:45 UTC, linked to the
  `v0.4.0` tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.4.0's DOI, and `VERSION_DOIS` gains its line.

## 34. Amendment A19: finding 14, the wait test on hardware (11 October 2026)

**Why.** The author ruled on 11 October 2026, in chat, that Kickoff 48's result goes into the repository as finding 14:
draft first, the author reviews, then publish. This section records the draft. The merge and the 0.5.0 release wait for
the author's go, given in chat after he has read the rendered finding.

**Order.** The branch `findings/k48-wait-test` starts at `f28642a`, the merge of pull request 23 (v0.4.0's DOI). No
hardware, no provider job and no contact with anyone.

**Sources.** Kickoff 48's hand-back (`hardware-48/`: the counts, the job record, the check and dry-run records, the
inputs, the results, the code and its checksums), the report, Mantri's scorecard and the kickoff text. Nothing whose
name contains "SEALED" was read. Every file in the hand-back matched its checksum list, and the archive matched its
published SHA-256. The package the run installed is this repository at `f28642a`: its `wait.py`, `workload.py` and
`__init__.py` have the SHA-256 of those files at that commit.

**The data: `data/ibm_fez/k48-wait-test.json` (0.2 MB).**
- **Kept:** the counts as IBM returned them; the run's analysis under `archived`; the live build's record of every
  circuit (counts, checks, exact noiseless F, the refocusing pulses on each qubit); M's wait T_M as scheduled on the
  live backend; the dry run's build on the offline snapshot (`offline_build`); the published figures at build; the
  sampler's options as IBM recorded them; the calibration stamps in UTC; and the job ID. `meta` names every source by
  file name and SHA-256, the archive's SHA-256, the package commit and `wait.py`'s SHA-256, and gives the chains,
  groups, waits, T_M and seeds.
- **Dropped:** the instance's name and every account and plan detail; every dollar amount, cap and estimate; the gate's
  reads and the usage records beyond the charged seconds; IBM's `details` list; the run log, the report, the scorecard
  and the predictions; the installed copy of the package; and folder names and paths. Of the results file, only the
  analysis was kept; its run, usage, T_M and field-list blocks were not (the same facts are kept from the job and counts
  records, without the dollar amounts).
- **Checked:** the converter, a scratch tool outside the repository, refused to write the file if the check record and
  the submission record carried different builds, or if the output contained the instance's name, a dollar sign, a
  home path, a source folder's name, "usd" or an email address. The identifier scan passed on the file.

**The circuits.** They were built by `manacitra.wait` at `f28642a`, unedited, so nothing outside the repository is
needed to rebuild them. `tests/test_wait.py` (`test_kickoff_48s_circuits_are_rebuilt_by_the_package`) builds every
circuit again for the offline ibm_fez snapshot (qiskit-ibm-runtime 0.50.0; the dry run used 0.49.0) and finds the dry
run's record exactly: the operation counts, the pulses on each qubit, exact F = 1, the chain as the layout, and T_M,
2,481 dt on the snapshot. Against the live record, it finds the unrefocused cells' counts and checks, the 12 pulses on M
in each refocused cell, and Part B's labels, order and counts for the live waits. The live durations are not in the
snapshot, so the live T_M (2,611 dt) is checked as recorded: M's windows of 836 and 6 dt and five CZs of equal length.

**The recompute.** `tests/_reuse_runs.py` gains `k48_wait_test`, and `tests/_reproduce.py` the case "Kickoff 48, the
wait test on hardware", required to give AGREE.
- **The package where it covers the quantity:** F by `manacitra.wait.analyse_wait_run`, chain by chain; Part B by
  `part_b_losses`. The Part A intervals and the joint bootstrap of the prediction are ported from the run's analysis,
  with its seeds (4848043, 4848 and 48) and its order of draws.
- **Under numpy 2.5.3:** every archived number reproduces, intervals included. The largest difference is 2.2·10⁻¹⁶.
- **Other random streams.** Following A17's lesson, every bootstrap was rerun under 200 other seeds. Four families of
  interval move by 10⁻³ or more: the combination intervals beside the kinds of loss (up to 0.00275), the Ramsey loss at
  T_M's (0.0015), d_M's (0.00115) and the Ramsey P(1) intervals (just over 0.001, on one of its 48 fields). Their 70 fields
  are excluded with that reason; the text quotes d_M's intervals from the archive. The other 75 intervals move by at most
  0.00075 and are compared at 10⁻³ ("resampled-shots"). No verdict, flag or label changed under any seed.
- **Fits.** With the solver's tolerances varied, 143's fitted offset and its error move by about 10⁻⁹ and are compared;
  its decay time moves by 3.7·10⁻⁵ and is excluded at 10⁻⁶, and the text's 11.5 µs is checked from the recompute. The
  other qubits' fits and every echo fit are excluded, as for Kickoff 47.
- **The inventory:** 262 fields compared, 75 of them at 10⁻³, and 58 exclusions, each with its reason.
  `test_field_inventory.py` mutates the verdict and lists the 75 marked fields one by one.

**The text.**
- **`docs/findings.md`:** finding 14 under the fixed headline; the dates and counts of the opening paragraph; three
  bullets of "What it has not shown" edited (the offset's persistence, dated with the new evidence; the placement
  question; other chips).
- **`README.md`:** row 14, "Fourteen findings, from runs on 5 to 11 October 2026", and a limit line for finding 14.
  The line on findings 1 to 10 is unchanged.
- **`docs/kickoffs.md`:** row 48. **`docs/reproduce.md`** and **`docs/method.md`:** a sentence each pointing to finding
  14. **`docs/index.md`:** the table row, the eleven diagrams, and 10 and 11 October.
- **`data/README.md`:** the file, its format, its recompute, what was left out, and eighteen IBM job IDs.
- **The figure:** `docs/diagrams/wait-test-hardware.svg` and its PNG, drawn by `docs/make_diagrams.py` from the data:
  the five chains' F without and with refocusing, with the predicted value marked, and the Ramsey curves of 143, 142,
  124 and 144, with guides at 3.4 µs and at T_M. The colours are the house's two categorical slots and the reference
  palette's third, checked for colour-vision separation on the figure's surface, with every curve labelled. The other
  ten diagrams rebuild byte for byte.

**Readings, logged.** Each place where the text departs from the amendment's wording, the report or the scorecard is
listed, with its reason, in the review packet (`A19-review-packet.md`). Among them:
- **Two roundings, corrected by the tests:** 143's d_M is +0.003, not +0.004 (0.00347), and the low end of 142's d_M
  interval is +0.041, not +0.042 (0.04147). The values agree with the report's to 2.2·10⁻¹⁶; the report rounded twice.
- **Exact half cases:** some quantities are exact multiples of 1/4000 that end in a 5. Where rounding half up and
  Python's rounding of the stored number disagree (142's and 124's Ramsey losses at 3.4 µs, 0.0555 and 0.0705, which the
  report rounded in opposite directions; the low ends of 124's and 131's Ramsey loss intervals at T_M, 0.3515 and
  0.0445), the text gives the quantity at a precision where both agree, or not at all. Four others are quoted at three
  places, where both give the same digits: 0.579 (0.5785), 0.350 (0.3495), 0.376 (0.3755) and 0.452 (0.4515).
- **The run's time:** 02:13 to 02:14 UTC, the house's rounding to the nearest minute (it ran from 02:12:32).
- **143 across the stamps:** the offset was fitted under two stamps, about 15 hours apart; under the earlier two, what
  was seen was the collapse of the circuit with 143 waiting in it. The text keeps the two apart, and says "every
  calibration stamp these runs ran under", not "every published stamp".

**The tests:**
- **The counts:** 743 pass, against 729 on `main` (14 new).
- **`tests/test_readme_numbers.py`:** `test_finding_14`, `test_finding_14_beside_the_findings` and
  `test_the_wait_test_hardware_picture` check every number in the new text against the recompute or the archive; the
  dates, the table's fourteen rows and the kickoff row are updated, and three retired phrases are added.
- **`tests/test_data_meta.py`:** allows 11 October.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the file. The signing workflow signs it, `data/README.md` and `data/SHA256SUMS` on
  `main` after the merge.

**Ruling R1 (11 October 2026), on the review packet's five questions.** Prepared with Mantri; it takes effect with
the author's go in chat, given after he has read the rendered finding.
- **The two roundings (D2, D3): accepted.** The text keeps +0.003 and +0.041. The stop rule covers a disagreement in
  value; a rounding slip in a report's prose is logged as a departure, as in A17.
- **143 across the stamps (D6, D7): accepted as written.** Kickoffs 43 to 45 ran under 03:16, Kickoff 46 under 06:12,
  Kickoff 47 under 09:56 and Kickoff 48 under 01:35. Kickoff 43's start to Kickoff 48's finish is 21 h 57 min, and
  Kickoff 47 to Kickoff 48 is 15 h 18 min. The collapse and the fits stay apart.
- **The disconfirmer (D11): adopted, edited.** Its first clause named a condition this job had already answered: the
  echo loss of 0.03 at 10.45 µs is part of what the reading was drawn from, and cannot test it. The sentence now says
  so, names a later run that would set the reading down, and says what Ramsey curves taken in blocks minutes apart
  would narrow.
- **The placement bullets (D8) and the Ramsey P(1) intervals (D16): accepted.** The MERA-style bullet stays.
- **One further edit.** Finding 14's item on why the prediction should work now reads "an established finding about the
  circuit, on which the rule rests", not "not tested here": the run did not test the identity on its own, but the
  AGREE verdict tests the prediction built on it.
- **Everything else in the packet: accepted.**

Both edits are checked by `test_finding_14`, and the two replaced phrases are on the retired list.

## 35. Release v0.5.0 (11 October 2026)

**What it carries.** Amendment A19 and its ruling R1 only (pull request 24, merged as `da2d997`; section 34): finding
14, from Kickoff 48's wait test on ibm_fez on 11 October 2026, with its data file `data/ibm_fez/k48-wait-test.json`, its
recompute in `tests/_reuse_runs.py`, the test that rebuilds its circuits, and the figure `wait-test-hardware.svg`. No
behaviour of the package changed.

**The version, by the author's go given in chat on 11 October ("go", on ruling R1)**, is 0.5.0, as R1 names it.
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (with `date-released: 2026-10-11`) and the
  README's citation, with a dated changelog entry. Its lead sentence is the author's, fixed in A19: "Finding 14, from the
  wait test on ibm_fez on 11 October 2026, with its data. No behaviour of the package changed."
- **What keeps them together.** `test_the_version_is_the_same_everywhere`.
- **The package.** Since 0.4.0, nothing in `src/` changes but the version line. The packages build as
  `manacitra-0.5.0`; neither the wheel nor the sdist contains `data/`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical names v0.4.0's DOI until Zenodo has minted v0.5.0's (release step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. A19's new data file, `data/README.md` and
`data/SHA256SUMS` were signed on `main` after pull request 24's merge (the bundle commit `bb1413c`). This release pull
request changes no signed file.

**The release path** is the release steps in `docs/index.md` section 9:
1. the merge, then signing on `main`;
2. the annotated tag, on the bundle commit if there is one, otherwise on the merge commit;
3. the release, with its assets verified against `@refs/tags/v0.5.0` and the negative control against
   `@refs/tags/v0.4.0`.

The merge, the tag, the release and its verification, and the DOI are recorded with step 4's follow-up.

**The release (11 October 2026), by the author's go given in chat on 11 October.**
- **The merge.** Pull request 25 (this release) was merged as `a55354d` with a merge commit, at 15:12:55 UTC, after
  every required check had passed on its head, `81f68f8`, itself.
- **After the release merge.** No signed file changed (`tools/sign_targets.py` lists none between `bb1413c` and
  `a55354d`), so there was no bundle commit, and the tag is on the merge commit.
- **Not checked before tagging, unlike 0.4.0:** the tree's signed files against `…/sign.yml@refs/heads/main`. The
  author approved the verification environment for the release assets only. Signing on `main` after pull request 24,
  which wrote the three new bundles, passed.
- **The tag and the release.** `v0.5.0` is annotated and unsigned, as every earlier tag (tag object `cf86a3a`; `git tag
  -v` finds no signature), on `a55354d`. The release is at <https://github.com/dogma-guru/manacitra/releases/tag/v0.5.0>,
  published at 15:13:31 UTC, with the changelog's 0.5.0 entry as its notes (its wrapped lines joined, the words
  unchanged).
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Verified from a fresh download, with `sigstore` 4.5.0,** installed by the author's leave into a throwaway
  environment outside the repository and deleted afterwards; nothing was added to the project's dependencies or CI:

  ```
  $ sigstore verify identity --offline manacitra-0.5.0-py3-none-any.whl manacitra-0.5.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.5.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.5.0-py3-none-any.whl
  OK: manacitra-0.5.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages, and both source archives verify. The negative control: against
  `…@refs/tags/v0.4.0`, the wheel fails (exit status 1). The wheel carries version 0.5.0; neither package contains
  `data/`.
- **Zenodo.** It archived v0.5.0 with its own DOI, `10.5281/zenodo.23300255` (record created 15:13:45 UTC, linked to the
  `v0.5.0` tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.5.0's DOI, and `VERSION_DOIS` gains its line.

## 36. The v0.5.0 tree check, run after the release (11 October 2026)

**Why.** Section 35 records that the tree's signed files were not verified against `…/sign.yml@refs/heads/main` before
`v0.5.0` was tagged: the author's leave for `sigstore` covered the release assets only. Amendment A20 (the author's
ruling C1, given in chat on 11 October) gave leave to run the check after the release, offline, on the same terms.

**The commit.** `563c040`, the merge of pull request 26 (v0.5.0's DOI). No signed file changed between the tag's
commit, `a55354d`, and `563c040`: `python tools/sign_targets.py --before a55354d --after 563c040` lists none, and nothing
in `data/` differs between the two. So the signed files checked here are the ones the tag names.

**The tool.** `sigstore` 4.5.0 (wheel SHA-256 `f045b207f2e12605cf775ec38e89c5eda625d71ffa7830477db65e47ec2bc8b2`), with
Python 3.14.8 and pip 26.2.1 on macOS 26.6.2 (arm64). By the author's leave, it was installed as exactly
`sigstore==4.5.0` into a throwaway virtual environment outside the repository: its 31 wheels were downloaded first, then
installed from that folder alone, and `pip check` found no broken requirements. No credentials were used. Nothing was
added to the project's dependencies, lockfile or CI, and the environment was deleted afterwards.

**The check,** at 00:39 UTC on 12 October 2026 (20:39 on 11 October, New York time).
- **The bundles.** 241 files in the tree have a `.sigstore.json` bundle beside them, all in `data/`; the tree holds no
  `*.commit.json` file.
- **The result.** All 241 verified offline against the default-branch identity, one `OK:` line for each file and no
  failure. In offline mode `sigstore` warned that it would not update its trust root.

  ```
  $ sigstore verify identity --offline <the 241 files> --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/heads/main --cert-oidc-issuer https://token.actions.githubusercontent.com
  ```

- **The negative control.** Against `…/sign.yml@refs/tags/v0.5.0`, `data/ibm_fez/k48-wait-test.json` fails (exit status
  1): its certificate names `…/sign.yml@refs/heads/main`.

This closes the omission recorded in section 35: every signed file in the tree at the v0.5.0 release verifies against
`…/sign.yml@refs/heads/main`. Section 35 is left as written.

## 37. Amendment A20: what was known before findings 13 and 14, and when and how to release (11 and 12 October 2026)

**Why.** By the author's rulings of 11 October (C1 to C4, in chat), A20 closes the v0.5.0 tree check (section 36),
brings the release steps up to date, says when a version is released (C3, option A: at stopping points), and says what
was known before findings 13 and 14. Draft first: pull request 27, for the author's review. Nothing is merged, and
under C3 no release follows A20.

**The five documentation changes.**
1. `docs/findings.md`, a new section before "What it has not shown": what was known before findings 13 and 14. The
   Ramsey wait against the Hahn echo, dynamical decoupling, ADAPT's choice of which idle qubits to refocus, and Niu and
   Todri-Sanial's study of how to insert refocusing, each cited and not tested here. Then what findings 13 and 14 add,
   and that whether the check chooses better than ADAPT, or than refocusing every idle qubit, has not been tested.
2. `docs/findings.md`, the placement bullet of "What it has not shown": it adds refocusing every idle qubit and ADAPT's
   choice of qubits to refocus to the comparisons not yet run.
3. `README.md`, the Documentation line for `docs/findings.md`: it names what was known before the findings.
4. `docs/index.md` section 9: a paragraph on when to release; the lead of the release steps, which names section 36;
   and the tree check in step 2, with the terms of the tool's install (C2).
5. `CHANGELOG.md`: an `## Unreleased` entry for these changes.

**The citations.** Each was checked before it was written: its DOI or arXiv identifier resolves, its record matches, and
its source says what the sentence attributes to it. For Ramsey and Hahn the abstracts were read, as their full texts are
paywalled; for ADAPT, the abstract; for Viola, Knill and Lloyd and for Niu and Todri-Sanial, the full text. The draft
dropped Niu and Todri-Sanial: the kickoff had listed it under "Choosing which idle qubits to refocus", a question the
paper says it does not study. Ruling R1 restored it under its own lead-in.

**The tests.**
- `test_what_was_known_before_findings_13_and_14` checks that the section is present, directly before "What it has not
  shown", with each citation's identifiers, the restored sentence and the scope sentence in full, and "has not been
  tested"; and the new bullet and README line.
- `test_the_release_steps_carry_the_tree_check` checks step 2's two tree-check sentences, that the lead of the steps
  names section 36, and the paragraph on when to release. It names no version.
- The retired-phrase list gains the five replaced phrases.

**Ruling R1 (12 October 2026, the author's go given in chat).** It answers the five questions of the review packet.
- **Q1, Niu and Todri-Sanial.** Restored, under its own lead-in, with "to explain why".
- **Q2, its place.** Its own sentence after ADAPT's, not a second item in a list under ADAPT's lead-in, where the
  lead-in would again govern it.
- **Q3, the scope sentence.** Replaced: "on one processor on one day" described finding 14 only. The sentence now gives
  finding 13's part (10 October) and finding 14's (11 October).
- **Q4, the lead of the release steps.** "The steps every release from v0.1.0 to v0.5.0 took" was false once step 2
  named the tree check, since v0.5.0 ran it after tagging, and its version range would go stale at each release. It
  now reads "The steps a release takes, in order", says every release from v0.1.0 on has followed them, and points to
  section 36. The test checks its form only.
- **Q5.** This section. Section 36 stays the record of the tree check.

**Checks.** On the branch, after R1, these pass: the full suite, ruff, `tools/scan_secrets.py` (tree, `--staged`,
`--git`), `tools/check_dco.py` and `tools/sha256sums.py --check`. No data file changed, and `tools/sign_targets.py`
lists none. CI runs on pull request 27 and must pass before any merge.

## 38. Amendment A21: a reset-heavy experiment on ibm_fez, cited as context (13 October 2026)

**Why.** A large experiment with mid-circuit resets has run on ibm_fez, the processor of findings 11 to 14 (Pokharel,
Pan and others, Nature Physics, 2026, doi 10.1038/s41567-026-03470-6). By the author's ruling of 13 October (in chat),
`docs/findings.md` cites it in what was known before findings 13 and 14, as context, neither evidence for nor against
the findings. Draft first: a draft pull request, for the author's review. Under C3 no release follows A21.

**The change.** One paragraph in `docs/findings.md`, after the one on Niu and Todri-Sanial and before "These are
established findings, cited and not tested here.", which now covers this citation too. `CHANGELOG.md` has a line under
`## Unreleased`. The README is unchanged.

**The source.** Each fact in the paragraph was checked against the article and its Supplementary Information, read in
full from the author's copies. Neither they nor any figure or table from them is in the repository. Three clauses of
the kickoff's text did not hold and were dropped, with no source substituted:
- "two-qubit gates", in "up to nearly 5,000 two-qubit gates and 5,000 measurement-and-reset operations". The abstract
  gives that pair, but Supplementary Section II and Supplementary Fig. 2 put the most two-qubit gates at about 8,000
  (p = 0.2, L = 100). Nearly 5,000 resets holds.
- "the published", before "T1, T2, readout and gate errors". The Methods say the qubits were chosen by the device
  parameters and do not say where the figures came from. In this repository "published" means the provider's
  calibration figures.
- "and averaged over many random circuits". The paper's fluctuation quantities are a variance and a distribution over
  its 50 circuits per setting, and one panel shows a single circuit.

That neither the article nor the supplement describes refocusing during idle time, or lists the qubits of each chain,
was confirmed by reading both.

**The test.** `test_what_was_known_before_findings_13_and_14` also checks the paper's DOI and the sentence "not as
evidence for or against findings 13 and 14".

**Checks.** On the branch these pass: the full suite, ruff, `tools/scan_secrets.py` (tree, `--staged`, `--git`),
`tools/scan_patterns.py`, `tools/check_dco.py` and `tools/sha256sums.py --check`. No data file changed, and
`tools/sign_targets.py` lists none. CI must pass before any merge.

**Ruling R1 (13 October 2026, the author's go given in chat).** The three dropped clauses stay dropped. "Their circuits
lasted up to about 2 ms" now reads "were estimated to last", as Supplementary Fig. 2's caption has it. The sentence "The
quantities they report are read in the computational basis." is deleted: beside the closing sentence it invited a
reading the paragraph keeps out. This section stays. The tests and checks are unchanged.

## 39. Amendment A22: findings 15 to 19, and the active-neighbour check as the default (13 October 2026)

**Why.** By the author's rulings of 13 October 2026, in chat: Kickoffs 49 to 53 go into the repository as findings 15
to 19, and the active-neighbour Ramsey becomes the check's default instrument, the idle-neighbour Ramsey staying
available as the 0.5.0 behaviour. A draft pull request only: the merge, the release and the DOI wait for a second day
on this branch's head commit, under its own posted rule, and for the author's go after it.

**Order.** The branch `findings/k49-k53-active-neighbour-check` starts at `4c37e73`, the merge of pull request 28
(Amendment A21), which was merged on the author's go before this branch was made. No hardware, no provider job and no
contact with anyone.

**Sources.** Kickoffs 49 to 53's hand-backs (`hardware-49/` to `hardware-53/`), the reports, Mantri's scorecards, the
six rule files and the kickoff. Nothing whose name contains "SEALED" was read. Every file in each hand-back matched its
checksum list, and each archive matched its published SHA-256. The six rule files hash to the values posted publicly
in issues 29 to 33 of this repository, none of them edited, each posted before its job was submitted (Kickoff 53's
with Kickoff 52's, before Kickoff 52 ran).

**The data: five files in `data/ibm_fez/` (1.1 MB in all) and the six rules.**
- `k49-wait-test.json`, Kickoff 48's layout field for field; `k50-neighbour-test.json`, `k51-known-offset.json`,
  `k52-phase-sweep.json` and `k53-revised-check.json`, the same layout for their designs, with `circuits` (the live
  build's record), `offline_build`, `fixed_before_the_data`, Kickoff 50's `timing`, Kickoff 51's `after_data_fits`
  (labelled as a reading after the data) and Kickoff 53's `chain_draw`.
- **Each run's code**, in `source_code`: verbatim line ranges of its builder and analysis as run, named by their
  SHA-256, with the ranges kept. Builders from their first import to the line before `def estimate(`, without the module
  docstring (it names the instance) and the four lines that set the instance, the rule's folder path, the cap and the
  charge rate; analyses from line 1 to the line before `def main(`. Nothing inside a kept line is edited.
- **Dropped:** the instance's name and every account and plan detail; every dollar amount, cap, estimate and rate; the
  usage records and everything that counts charge, the charged seconds included; the gate's reads, the run logs, the
  reports, the scorecards and the predictions; the installed copies of the package; folder names and paths.
- **Checked:** the converter, a scratch tool outside the repository, refused to write a file if the check and
  submission records carried different builds, or if a record or its kept code carried the instance's name, a dollar
  sign, a path or an email address. The identifier scan passed on every file. The rules are copied byte for byte and
  checked against the posted hashes after copying.

**The code (`manacitra.wait`).** The package had no single entry point for finding 14's prediction (its recipe lived
in the Kickoff 48 recompute), so A22's smallest form was taken: `build_wait_ramsey(chain, backend, neighbours="active",
phase=0.0)`, which builds M's Ramsey over the wait test's own wait with the neighbours active (Kickoffs 50 to 53's R1:
the wait test as scheduled, every two-qubit gate on M replaced by a delay of its length) or idle (0.5.0's instrument,
Part B's Ramsey on M alone at T_M made even); `predicted_fidelity(f_ref, p1_wait, p1_zero)`; and `NEIGHBOURS`.
`build_wait_test` gains `phase` (default 0, which inserts nothing), so that every circuit of Kickoffs 51 to 53, and of
a second day, is built by the package. Part B (`part_b`, `wait_run`) is unchanged.

**The tests of the code (`tests/test_wait.py`).**
- **Timing:** on Kickoff 53's four chains and on 143-144-145 and 144-143-142, for the offline snapshot, every neighbour
  measure and reset of the active-neighbour Ramsey starts and lasts as in the wait test as scheduled, by a timeline
  written in the test.
- **M's operations** between its two H gates are delays and the inserted RZ only, barriers aside.
- **Exact values:** M's P(1) 0, 0.5, 0.5 and 1 at phases of 0, +90, −90 and 180 degrees, in both Ramseys; the wait
  test's F cos²(φ/2).
- **Equivalence:** for the six chains, the active-neighbour Ramsey equals, instruction for instruction and in time,
  Kickoff 50's R1 as `hw_50.py` builds it and Kickoff 51's R1(±90°) as `hw_51.py` builds it, both run from the data
  records' copies. At a phase of 0, Kickoffs 51 to 53 inserted an explicit RZ(0); the package inserts nothing, and the
  circuits otherwise agree.
- **The default and 0.5.0:** the default is active; `neighbours="idle"`, and `build_wait_test` at its default phase,
  reproduce 0.5.0's circuits exactly, against `tests/fixtures/wait-0.5.0-fakefez.json`, built from a git archive of
  `a55354d`.
- **The prediction** reproduces Kickoff 48's F_pred and Kickoff 53's F_pred1 and F_pred0; each run's kept code has its
  recorded SHA-256 and line count, compiles, and carries no instance, money, usage block or path.

**The recompute.** `tests/_reuse_runs.py` gains `k49_wait_test` (Kickoff 48's recompute, unchanged, with the lines
beside the verdict against `k48-wait-test.json`), `k50_neighbour`, `k51_known_offset`, `k52_phase_sweep` and
`k53_revised_check`, ports of the runs' analyses with their seeds and orders of random draws; `tests/_reproduce.py`
gains five cases, required to give DISAGREE, NOT SUPPORTED, SUPPORTED, DIFFERENT on both qubits and AGREE.
- **Under numpy 2.5.3:** every archived number of the five files reproduces, intervals included: 1,868 leaves, the
  largest difference 0.
- **Other random streams.** Every bootstrap was rerun under 200 other seeds. No verdict, flag or label changed. The
  fitted angles' intervals move by up to 0.095° and are excluded; so are the intervals that move by 8·10⁻⁴ or more, a
  margin below the 10⁻³ they would be compared at, after A17's lesson that Linux CI's stream differs. Every other
  interval, moved or not, is compared at 10⁻³.
- **Fits:** as for Kickoff 48, Kickoff 49's 143 Ramsey fit is compared but for its decay time and its error, and the
  other qubits' fits and the echo fits are excluded; the kHz restatement beside the verdict is excluded, its last digits
  moving by 1.8·10⁻⁶ with the solver's tolerances. Kickoffs 51 and 52's fits are closed forms and are compared.
- **The inventory:** 1,232 fields compared, 336 of them at 10⁻³, and the rest excluded with reasons;
  `test_field_inventory.py` mutates each verdict and lists the 336 marked fields.

**The text.**
- **`docs/findings.md`:** findings 15 to 19; the dates of the opening sentence; four bullets added to what has not been
  shown, and the placement bullet's heading gains "or the active-neighbour check".
- **`README.md`:** rows 15 to 19, "Nineteen findings, from runs on 5 to 13 October 2026", a limit line for findings 15
  to 19, and one sentence on the check's new default. **`docs/kickoffs.md`:** rows 49 to 53. **`docs/method.md`:** a
  subsection on the active-neighbour Ramsey. **`docs/reproduce.md`:** a pointer for each run, naming `a55354d`.
  **`docs/index.md`:** the table row, the twelve diagrams, and 13 October. **`data/README.md`:** the files, their
  formats, their recompute, what was left out, and twenty-three IBM job IDs. **`CHANGELOG.md`:** the Unreleased entry,
  led by the sentence the kickoff fixed. No version change.
- **The figure:** `docs/diagrams/phase-sweep.svg` and its PNG, drawn from the data by `docs/make_diagrams.py`: Kickoff
  52's sweep on 144, the wait test and both Ramseys with their fits, each fitted curve peaking at φ = −θ. The other
  eleven diagrams rebuild byte for byte.

**Readings, logged.** Every departure from the kickoff's wording, the reports or the scorecards is in the review
packet (`A22-review-packet.md`), with its reason. Among them: the report's θ_W of −16.2° on 144 is −16.1° (−16.148);
three exact half cases are quoted at a coarser precision or as an interval; finding 19 says the original check was the
closer of the two on three of the four chains without the added phase (on 121 it was not); and the lean bullet says 27
of 28 cells, since one residual of Kickoff 52 is −0.002.

**The tests:** 826 pass, against 745 on `main` (81 new): the code's tests in `tests/test_wait.py`, five reproduction
cases and their verdicts, the inventory's mutations and marks, and `test_finding_15` to `test_finding_19`,
`test_findings_15_to_19_beside_the_findings`, `test_the_phase_sweep_picture` and
`test_the_posted_rules_are_published_unchanged`, which check every number of the new text against the recompute or the
archive. Four retired phrases are added.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the eleven files. The signing workflow signs them, `data/README.md` and
  `data/SHA256SUMS` on `main` after a merge.
- **CI:** runs on the draft pull request. It must pass before any merge, and no merge is part of this amendment.

**Ruling R1 (13 October 2026, the author's go given in chat).** Prepared with Mantri; it answers the packet's six
questions.
- **Kept as drafted:**
  - the runs' code in each record's `source_code` (Q1);
  - `phase` on `build_wait_test` (Q2);
  - finding 19's wording at φ = 0 (Q4);
  - the README's limit line (Q5);
  - the inventory's margin (Q6).
- **Q3, applied:** the bullet on how long the offset persists gains "Finding 15 saw it again on 13 October 2026,
  REFOCUSABLE at 3.4 µs, about 2.6 days after finding 14's calibration stamp." The stamps are 01:35:00 UTC on 11
  October and 16:08:33 UTC on 13 October, 225,213 s or 2.61 days apart; `test_finding_15_in_the_persistence_bullet`
  checks the sentence.
- **A1, applied:** `test_the_unplaced_wait_test_takes_its_phase_right_after_ms_first_h`. Built without a backend, the
  wait test with a phase carries one RZ on M directly after M's first H, the circuit's first instruction, and its exact
  F is cos²(φ/2) at 0, +90, −90 and 180 degrees. The insertion was already right, and no code changed.
- **Q7, added by the author's ruling, applied:** a short section at the top of the README, "New on this branch: the
  check runs with the neighbours active", after the opening description and before what it does, the findings table
  and installation. It says what the branch changes in terms that hold before a second day, with a line per finding 15
  to 19 carrying its own headline; `test_the_readme_opens_with_the_new_default` checks each number against the data.
  One phrase of the proposed text was changed: the neighbours "do what they do in the circuit, at the same times", not
  "exactly", since R1 leaves out M's CZs with them (finding 18).
- **The head moved twice.** Q3 and A1 were applied on the author's first go, as `9d07fef`. Q7 came with the ruled
  version and is one more signed-off commit. The second day pins to that head, not to `6b06e6f` or `9d07fef`.

## 40. Amendment A23: findings 20 and 21, and the calibration history (15 October 2026)

**Why.** By the author's rulings of 13, 14 and 15 October 2026, in chat: Kickoff 54 (Day 2 on ibm_fez, on the head of
pull request 34) returned AGREE, so 0.6.0 carries the active-neighbour Ramsey as the check's default, on Kickoffs 53
and 54; Kickoff 55 (ibm_kingston) goes in beside it. Finding numbers follow the order findings reach `main`: Kickoff 55
is finding 20 and Kickoff 54 finding 21. The calibration wording of findings 15 to 19 is corrected from calibration
history 01, as ruled on 14 October. The merge and the release each wait for their own go after the author's review.

**Order.** A new signed-off commit on `findings/k49-k53-active-neighbour-check` (pull request 34), on top of
`e45f15d`, the commit Kickoff 54 ran; no rebase, and nothing pushed before the author's go. `src/` is unchanged. No hardware, no provider job and no contact with anyone.

**Sources.** Kickoffs 54 and 55's hand-backs (`hardware-54/`, `hardware-55/`), their reports, Mantri's scorecards, the
rule files, calibration history 01 and the rulings. Nothing whose name contains "SEALED" was read. Both hand-backs
match their checksum lists and their archives' published SHA-256; Kickoff 55's 48-hour snapshots stay out of its
hand-back copy, as its report says, and none is needed. The two rule files hash to the values posted in issues 35 and
36 of this repository (14 October 2026, 16:51 and 22:25 UTC), neither edited, each posted before its job's first
submission.

**The data: three files and two rules (1.7 MB in all).**
- `ibm_fez/k54-revised-check-day-2.json` and `ibm_kingston/k55-revised-check.json`, in Kickoff 53's layout, with
  `meta.shots_by_part`; Kickoff 54's adds `first_submission` (the job cancelled in the queue on 14 October, its build
  and the cancellation), `calibration_record` (every stamp read, what changed at each, the walk over the job's time,
  and the published values of the chains' qubits at the build's stamp) and `maintenance` (the record between the two
  submissions); Kickoff 55's adds `chain_draw`, `window` (the rule's 'When' window with the 48-hour stamp table) and
  `calibration_record`.
- `ibm_fez/calibration-history-01.json`: every distinct stamp of ibm_fez from 9 to 14 October 2026 and what changed at
  each, by value, as calibration history 01 tabulated it, without the snapshots' file names.
- `ibm_fez/k54-rule.md` and `ibm_kingston/k55-rule.md`, byte for byte.
- **Each run's code**, in `source_code`, as for Kickoffs 49 to 53; Kickoff 55's builder also without the two functions
  that read the account.
- **Dropped:** as for Kickoffs 49 to 53, and also the instance's name in Kickoff 55's window record and Kickoff 54's
  cancellation record, the cancellation's usage block and its seconds used and remaining, the snapshots and the walks'
  call logs. The converter, a scratch tool outside the repository, refused to write a file if a check record and its
  submission record carried different builds, or if a record or its kept code carried the instance's name, a dollar
  sign, a path or an email address. The identifier scan passed on every file.

**The recompute.** `tests/_reuse_runs.py` gains `k54_day_two` and `k55_kingston`. Both reuse Kickoff 53's analysis,
which their runs reused unchanged: it moves into `_revised_check`, shared with `k53_revised_check`, whose output is
unchanged. The quantities beside the verdict come from each run's own bootstrap (`meta.seeds.bootstrap_beside`).
`tests/_reproduce.py` gains two cases, required to give AGREE and DISAGREE.
- **Under numpy 2.5.3:** every archived number of the two files reproduces, intervals included: 1,118 leaves (763 and
  355), the largest difference 0.
- **Other random streams.** Both bootstraps were rerun under 200 other seeds. No verdict, flag or label changed. The
  fitted angles' intervals move by up to 0.64° and are excluded, and so are the intervals that move by 8·10⁻⁴ or more;
  the other 147 intervals are compared at 10⁻³.
- **The inventory:** 830 fields compared, 147 of them at 10⁻³; the rest excluded with reasons, and calibration history
  01's three blocks excluded as a record, not a statistic.

**The text.**
- **`docs/findings.md`:** findings 20 and 21; the opening's dates; the calibration sentences of findings 16, 18 and 19,
  from the history; in what has not been shown, the bullet on one processor replaced by the margin's record, and the
  lean bullet extended with ibm_kingston's lean.
- **`README.md`:** the opening section retitled "Latest findings", with the second day's result, lines for findings 20
  and 21 and the "Why the default changed" spotlight; rows 20 and 21; "Twenty-one findings, from runs on 5 to 15
  October 2026"; the calibration limit line rewritten and one limit line added for the two processors.
- **Elsewhere:** `docs/method.md`, a paragraph on the margin's record; `docs/reproduce.md`, a pointer for each run,
  naming `e45f15d`; `docs/kickoffs.md`, rows 54 and 55; `docs/index.md`, the reproduction row and the run dates;
  `data/README.md`, the files, their formats, their recompute, what was left out, and twenty-five IBM job IDs;
  `CHANGELOG.md`, the heading `## 0.6.0 (unreleased)`, its lead and the A23 entry.

**Readings, logged.** Every departure from the kickoff's wording is in the review packet (`A23-review-packet.md`),
with its reason. Among them: on ibm_fez the active-neighbour Ramsey was not the closer of the two on every informative
cell (two of five in finding 19, six of seven in finding 21), so the spotlight and the changelog's lead say what the
data carry instead: on each of the eight cells where the original check missed, it was the closer; the changelog's
lead counts six runs on ibm_fez, not seven; 143's joint shift on the second day is −40.5° (−40.48), not −41°; 103's
largest R1 fit residual is the second largest, after 143's; and of the stamps findings 15 to 19 cite, four changed no
published value, not five.

**The tests:** 857 pass, against 829 at `e45f15d` (28 new). New: `test_finding_20`, `test_finding_21`, `test_findings_20_and_21_beside_the_findings`,
the two reproduction cases and their verdict mutations, the inventory's marks, the kept code of both runs, and
`test_kickoffs_54_and_55_are_rebuilt_by_the_package`, which rebuilds both runs' circuits for the snapshots their dry
runs used. Changed: the calibration checks of findings 16, 18 and 19, now against the history; the dates and the
README's table; the posted rules; and `test_the_readme_opens_with_the_new_default`, renamed
`test_the_readme_opens_with_the_latest_findings`. Seven superseded phrases join the retired list.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the five files. The signing workflow signs them, `data/README.md` and `data/SHA256SUMS`
  on `main` after a merge.
- **CI:** runs on the draft pull request after a push, which waits for the author's go.

**Ruling R1 (15 October 2026, the author's go given in chat: "I agree with the recommendations").** Prepared with
Mantri; it answers the packet's eight questions.
- **Accepted as drafted:** the closer instrument, on the eight cells where the original check missed (Q1); six runs on
  ibm_fez (Q2); "To be released as 0.6.0." and `## 0.6.0 (unreleased)`, which the release pull request dates (Q3); the
  "not shown" bullet's leftover offset (Q4); the limit line for two processors (Q5); the pull request's title, applied
  with the push (Q7); and every correction of the packet's section 2a. The word the author could have added at review
  stays out, and the README test's list of withheld words is unchanged (Q8).
- **Q4, a standing wording rule:** "the Ramsey's offset" is the fitted offset of the Ramsey itself, and "the leftover"
  is the difference between the wait test's offset and the Ramsey's; "offset" alone is not used where either could be
  read.
- **Q6, applied:** finding 19 closes "It is the instrument that held in the cases tested; a second day on this code
  followed (finding 21).", and `docs/method.md` says "…, on six waiting qubits of one processor (through finding 19;
  findings 20 and 21 below)." Their tests follow them. One more signed-off commit; then the push.

## 41. Release v0.6.0 (15 October 2026)

**What it carries.** Amendments A20 to A23 (pull requests 27, 28 and 34): the active-neighbour Ramsey as the check's
default instrument (`manacitra.wait.build_wait_ramsey`, with `neighbours="idle"` for 0.5.0's instrument), and findings
15 to 21 with their data; what was known before findings 13 and 14; and when and how to release (sections 37 to 40).
Pull request 34 was merged as `63508fc`, and its new data files, `data/README.md` and `data/SHA256SUMS` were signed on
`main` in the bundle commit `0479083`.

**The version, by the author's rulings** (13 October: "Yes it's 0.6.0 if K53 comes back as agree. I want the new code to
be the standard."; 15 October, the release plan restored as 0.6.0 and 0.7.0; and the go for this step, given in chat on
15 October), is 0.6.0. The release condition, Kickoffs 53 and 54 AGREE on ibm_fez, is met (findings 19 and 21).
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (with `date-released: 2026-10-15`) and the
  README's citation; the changelog heading `## 0.6.0 (unreleased)` becomes `## 0.6.0 (15 October 2026)`, and the
  README's "To be released as 0.6.0." becomes "Released as 0.6.0 on 15 October 2026.", as ruling R1 (Q3) of A23 asked.
  The changelog's lead is the one ruled in A23 R1.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`;
  the README's sentence and the changelog heading are checked by `test_the_readme_opens_with_the_latest_findings` and
  `test_findings_20_and_21_beside_the_findings`, and "To be released as 0.6.0" joins the retired phrases.
- **The package.** Since 0.5.0, `src/` changes in `manacitra.wait` (A22's `build_wait_ramsey`, `predicted_fidelity`,
  `NEIGHBOURS` and the `phase` argument) and in the version line. The packages build as `manacitra-0.6.0`; neither the
  wheel nor the sdist contains `data/`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical names v0.5.0's DOI until Zenodo has minted v0.6.0's (release step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file.

**The release path** is the release steps in `docs/index.md` section 9, each on the author's go:
1. the merge of this pull request with a merge commit, then signing on `main`;
2. the tree check against `…/sign.yml@refs/heads/main` and the git identity scan, then the annotated tag, on the bundle
   commit if there is one, otherwise on the merge commit;
3. the release, with its assets' signatures checked from a fresh download against `@refs/tags/v0.6.0`, and the
   negative control against `@refs/tags/v0.5.0`;
4. the version DOI, once Zenodo has minted it.

The merge, the tag, the release and its verification, and the DOI are recorded here as each step is taken.

**The release (15 October 2026), each step by the author's go given in chat on 15 October.**
- **The merge of the amendment.** Pull request 34 (A22 and A23) was marked ready and merged as `63508fc` with a merge
  commit, at 17:44:01 UTC, after every check had passed on its head, `7b8308e`. Signing on `main` wrote the bundles of
  its sixteen new data files, `data/README.md` and `data/SHA256SUMS` in `0479083`.
- **The merge of the release.** Pull request 45 (this release) was merged as `a6e75fc` with a merge commit, at
  18:18:26 UTC, after every check had passed on its head, `f8f642b`, whose tree `a6e75fc` carries unchanged. No signed
  file changed (`tools/sign_targets.py` lists none between `0479083` and `a6e75fc`), the signing run on `a6e75fc`
  committed nothing, and the tag is on the merge commit.
- **The tree check, before tagging,** at 18:27:37 UTC, on `a6e75fc`: all 257 files in the tree with a `.sigstore.json`
  bundle, every one in `data/`, gave `OK:` offline against `…/sign.yml@refs/heads/main`, one line each and no
  failure; the tree holds no `*.commit.json` file and no data file without a bundle. The negative control:
  `data/ibm_fez/k54-revised-check-day-2.json` against `…/sign.yml@refs/tags/v0.5.0` fails (exit status 1), its
  certificate naming `…/sign.yml@refs/heads/main`. The tool was `sigstore` 4.5.0 (wheel SHA-256
  `f045b207f2e12605cf775ec38e89c5eda625d71ffa7830477db65e47ec2bc8b2`), with Python 3.14.8 and pip 26.2.1 on macOS 26.6.2
  (arm64), installed by the author's standing leave (A20, C2) into a throwaway environment outside the repository: its
  31 wheels downloaded first, then installed from that folder alone, `pip check` clean, no credentials, and the
  environment deleted afterwards. The git identity scan was clean (141 reachable commits).
- **The tag and the release.** `v0.6.0` is annotated and unsigned, as every earlier tag (tag object `9f60d54`, message
  "Manacitra 0.6.0"), on `a6e75fc`. The release is at <https://github.com/dogma-guru/manacitra/releases/tag/v0.6.0>,
  published at 18:33:46 UTC, with the changelog's 0.6.0 entry as its notes (its wrapped lines joined, the words
  unchanged).
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 18:36 UTC, with `sigstore` 4.5.0 in a second throwaway environment set up
  the same way and deleted afterwards, with the downloads:

  ```
  $ sigstore verify identity --offline manacitra-0.6.0-py3-none-any.whl manacitra-0.6.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.6.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.6.0-py3-none-any.whl
  OK: manacitra-0.6.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages, and both source archives give `OK:` against the same identity.
  The negative control: against `…@refs/tags/v0.5.0`, the wheel fails (exit status 1). The wheel carries version 0.6.0;
  neither package contains `data/`.
- **Zenodo.** It archived v0.6.0 with its own DOI, `10.5281/zenodo.23403048` (record created 18:34:00 UTC, linked to
  the `v0.6.0` tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it.
- **Step 4.** The README's version-DOI parenthetical names v0.6.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line. Release
  step 4 in `docs/index.md` section 9 now names `CITATION.cff`'s identifiers among the lines each release updates.

## 42. Amendment A24: findings 22 to 27, and the check at the peak phase (15 October 2026)

**Why.** By the author's rulings of 14 and 15 October 2026, in chat: two releases, each with its own claim and its own
DOI (the reversal of 15 October). 0.6.0 is the instrument; 0.7.0 is the placement, the check read at the
active-neighbour Ramsey's loss maximum, on the condition of the ibm_fez leg of the peak check (Kickoff 62), reviewed by
the author. Finding numbers follow the order findings reach `main` (A23, ruling R1); "the Ramsey's offset" and "the
leftover" are kept apart; and the README's table of findings has one row per thread, the full table moving to
`docs/findings.md` (14 October). The merge and each release step wait for their own go after the author's review.

**Order.** A new branch, `findings/k56-k62-peak-placement`, from `a6e75fc` (the merge of the 0.6.0 release pull
request), worked in a git worktree of its own outside the shared checkout, after the 0.6.0 DOI pull request was
started in that checkout (the two collided once; nothing was lost, and nothing of either reached the other's branch).
`main`, with the 0.6.0 DOI pull request merged, is merged into the branch before its review. No hardware, no provider
job and no contact with anyone.

**Sources.** Kickoffs 56 to 62's hand-backs (`hardware-56/` to `hardware-62/`), their reports (Kickoff 60's a stop
report), the eight rule files and the rulings. Nothing whose name contains "SEALED" was read, and no scorecard is in the
repository. The eight rule files hash to the values posted in issues 37 to 44 of this repository (14 and 15 October
2026), none edited, each posted before its job (Kickoff 60's before its draw); issue 42, version 1 of Kickoff 61's rule,
was closed with a comment naming version 2 before anything was built.

**The data: seven records and eight rules (5.9 MB in all).**
- `ibm_kingston/k56-phase-sweep.json` to `k59-peak-check-day-2.json`, `ibm_fez/k61-readout-check.json` and
  `k62-peak-check.json`, in Kickoffs 53 to 55's layout. Where a run had several jobs, one counts list holds them all and
  every label names its job (`meta.job_ids`, `meta.shots_by_job_and_block`, per-job `run`, `timestamps`, `limits`,
  `sampler_options` and `circuits`). Beside the counts: `chain_draw` or `chains_fixed`, `peaks` (recorded before each
  job 2 was built, named by its SHA-256), Kickoff 62's `survey` (recorded before its draw), the windows and cycles,
  the calibration records, and IBM's published values where the findings compare with them (`published_at_the_stamp`,
  `published_at_three_stamps`).
- `ibm_fez/k60-draw-stopped.json`: Kickoff 60's draw, which left no chain, with the published values it screened on, the
  published readout over the previous 48 hours, its timing record and its stamp; no counts.
- The eight rule files, byte for byte, in their processors' folders.
- **Each run's code**, in `source_code`, as for Kickoffs 49 to 55, the builders also without the functions that read the
  account. From Kickoff 56 on, each builder's table of reused files names the hand-back scanner `scan_handback.py` by its
  SHA-256; that line is kept as run, and the code check allows that file name while refusing the folder's.
- **Dropped:** as for Kickoffs 54 and 55; and the snapshot paths in Kickoff 62's archived analysis. The converter, a
  scratch tool outside the repository, refused to write a file if a check record and its submission record carried
  different builds, if a run's per-job counts file differed from its combined one, or if a record or its kept code
  carried an instance's name, a dollar sign, a path or an email address.

**The code.** `manacitra.wait` gains `phase_sweep`, `sweep_fit`, `peak_phase`, `leftover` and `peak_check` (the check at
the peak phase, in two jobs, its job 2 built from job 1's counts with the peak to record before it runs), and
`readout_survey` and `readout_errors` (the survey of every qubit, any screen's threshold the caller's). Nothing
existing changes: `build_wait_test`, `build_wait_ramsey` and `predicted_fidelity` keep their signatures and defaults.
`peak_check` builds M's zero-wait baseline on M alone (Part B's Ramsey at no wait), where the runs built it on the
chain's three lines; M's instructions are the same.

**The recompute.** `tests/_reuse_runs.py` gains `k56_phase_sweep`, `k57_peak_check`, `k58_placement`,
`k59_peak_check_day_two`, `k61_readout` and `k62_peak_check_fez`. Kickoffs 57, 59 and 62 share Kickoff 57's analysis,
which ran Kickoff 53's unchanged on the cells at the peak phase: `_revised_check` takes the phase list as an argument
(Kickoffs 53 to 55's output unchanged, leaf for leaf), and Kickoff 53's rule is a function of its own. The peaks,
Kickoff 62's survey and the fits' offsets come from the package, and the peaks must equal those each run recorded.
`tests/_reproduce.py` gains six cases, each required to give its run's verdict.
- **Under numpy 2.5.3:** every archived number of the six files with counts reproduces, intervals included: 3,284
  leaves, the largest difference 0.
- **Other random streams.** Each bootstrap was rerun under 200 other seeds. No verdict, flag or label changed. The
  fitted angles' intervals move by up to 0.13° and are excluded, and so are the intervals that move by 8·10⁻⁴ or more;
  the other 385 intervals are compared at 10⁻³.
- **The inventory:** 2,278 fields compared, 385 of them at 10⁻³, and 114 of the analyses' fields excluded with their movement; the rest excluded with reasons, Kickoff 60's blocks
  as records, not statistics.

**The text.**
- **`docs/findings.md`:** findings 22 to 27, with one figure (finding 22's sweep on qubit 7); the table of all
  twenty-seven findings, moved from the README; in what has not been shown, the margin's bullet replaced by the margin at
  the peak phase, the lean bullet extended with the peak-phase values, and three bullets added (what the placement buys,
  the published readout table, a static shift per neighbour pair).
- **`README.md`:** the opening section, "Latest findings: the check at the peak phase", in five sentences; the table of
  findings with one row per thread; "Twenty-seven findings"; a limit line for the check at the peak phase; one sentence
  on the new functions.
- **Elsewhere:** `docs/method.md`, a subsection on the check at the peak phase, the survey and the draw;
  `docs/reproduce.md`, a pointer for the seven runs, naming `e45f15d`; `docs/kickoffs.md`, rows 56 to 62;
  `docs/index.md`, the reproduction row and the run dates; `data/README.md`, the files, their formats, their recompute
  and the job IDs; `CHANGELOG.md`, the heading `## 0.7.0 (unreleased)`, the lead the kickoff fixed and the A24 entry.

**Readings, logged.** Every departure from the kickoff's wording is in the review packet (`A24-review-packet.md`), with
its reason. Among them: finding 23's d1 on 89 is +0.043 (the kickoff's +0.034 transposes it); qubit 1's zero-wait P(1)
is exactly 0.3025, a half case, quoted as 0.30; Kickoffs 57 and 58 ran on 15 October UTC; in finding 26 each qubit read
alike alone and together within 0.004, not 0.001; in finding 27 the measured readout exceeded the published on four
qubits, by more than 0.01 on one (72); the check at +90° landed cells that were not informative in findings 24, 25 and
27, not 23; and the +90° miss on 7 was measured at +90° in findings 20 and 24, and at 60° and 120° in finding 22.

**The tests:** 945 pass, against 857 at `a6e75fc` (88 new). New: the tests of findings 22 to 27 and of
the text beside them, the README's opening section and its table by thread, the findings page's full table, the A24
rules and their posts, the leftover picture; the fit at stated offsets and with draw noise, the peak's rounding, the
survey and the readout errors; the equivalence test, which runs Kickoffs 57, 59 and 62's own builders from their
records on the offline snapshots and finds the package's sweep, check and survey identical to theirs; the six
reproduction cases with their verdict mutations; and the inventory's marks. Changed: the dates, the job IDs, the README
table's test (now the findings page's), and the A23 tests whose text A24 rewrote. Five superseded phrases join the
retired list.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the fifteen files. The signing workflow signs them, `data/README.md` and
  `data/SHA256SUMS` on `main` after a merge.
- **CI:** runs on the draft pull request after a push, which waits for the author's go.

**Ruling R1 (15 October 2026, the author's go given in chat: "I accept the recommendations in the A24 review packet as drafted").** It answers the packet's ten questions, every one as drafted: the README's eight rows, finding 26 with finding 5 (Q1); the +90° check's cells that were not informative, in findings 24, 25 and 27 (Q2); the record on residual size, finding by finding (Q3); alone and together within 0.004 (Q4); the qubit that missed in all three runs on its chain (Q5); `peak_check`'s zero-wait baseline on M alone (Q6); the limit line and the sentence on the new functions (Q7); both bullets on the neighbour shift (Q8); the method's dated sentence left as written (Q9); and the pull request's title, "Findings 22 to 27, and the check at the peak phase", applied with the push (Q10). Every correction of the packet's section 3a stands. Nothing else changed on the branch; then the push.

**CI on the first push.** One test failed on Linux, on both Python versions: `test_the_leftover_picture` read 7's leftover interval from the recompute, whose bootstrap draws differ there, so its upper end rounded to −34.3° against the archive's −34.2° (A17's lesson). The figure and the finding's text quote the archived interval; the test now reads it from the archive too, and the other A24 text tests were checked under another random stream. 944 of the 945 tests passed there.

## 43. Release v0.7.0 (15 October 2026)

**What it carries.** Amendment A24 (pull request 47): the check at the peak phase (`manacitra.wait.phase_sweep`,
`sweep_fit`, `peak_phase`, `leftover` and `peak_check`) and the readout survey (`readout_survey`, `readout_errors`), with
findings 22 to 27 and their data, and Kickoff 60's record (section 42). Pull request 47 was merged as `a07acad` with a
merge commit, on the author's go after every check had passed on its head, `8063610`, and its fifteen new data files,
`data/README.md` and `data/SHA256SUMS` were signed on `main` in the bundle commit `fcd4126`.

**The version, by the author's rulings** (15 October: two releases, 0.6.0 the instrument and 0.7.0 the placement, on
the condition of the ibm_fez leg of the peak check reviewed by the author; A24's ruling R1, the review; and the go for
this step, given in chat on 15 October), is 0.7.0. The release condition is met: Kickoff 62 returned AGREE (finding
27), and the author reviewed it in A24's packet.
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (its `date-released`, 2026-10-15, is already
  the day) and the README's citation; the changelog heading `## 0.7.0 (unreleased)` becomes `## 0.7.0 (15 October
  2026)`, and the README's "To be released as 0.7.0." becomes "Released as 0.7.0 on 15 October 2026.". The changelog's
  lead is the one the kickoff fixed.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`;
  the README's sentence and the changelog heading are checked by `test_the_readme_opens_with_the_latest_findings` and
  `test_findings_22_to_27_beside_the_findings`, and "To be released as 0.7.0" joins the retired phrases.
- **The package.** Since 0.6.0, `src/` changes in `manacitra.wait` (A24's seven public functions, two private helpers
  and two constants, and its module docstring) and in the version line; nothing existing in the package changes. The packages build as
  `manacitra-0.7.0`; neither the wheel nor the sdist contains `data/`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.6.0's DOI until Zenodo has minted v0.7.0's (release
step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file.

**The release path** is the release steps in `docs/index.md` section 9, each on the author's go:
1. the merge of this pull request with a merge commit, then signing on `main`;
2. the tree check against `…/sign.yml@refs/heads/main` and the git identity scan, then the annotated tag, on the bundle
   commit if there is one, otherwise on the merge commit;
3. the release, with its assets' signatures checked from a fresh download against `@refs/tags/v0.7.0`, and the
   negative control against `@refs/tags/v0.6.0`;
4. the version DOI, once Zenodo has minted it.

The merge, the tag, the release and its verification, and the DOI are recorded here as each step is taken.

**The release (15 October 2026), each step by the author's go given in chat on 15 October.**
- **The merge of the amendment.** Pull request 47 (A24) was marked ready and merged as `a07acad` with a merge commit,
  at 21:07:54 UTC, after every check had passed on its head, `8063610`. Signing on `main` wrote the bundles of its
  fifteen new data files, `data/README.md` and `data/SHA256SUMS` in `fcd4126`.
- **The merge of the release.** Pull request 48 (this release) was merged as `b782d00` with a merge commit, at
  22:33:09 UTC, after every check had passed on its head, `fc2df32`, whose tree `b782d00` carries unchanged. No signed
  file changed (`tools/sign_targets.py` lists none between `fcd4126` and `b782d00`), the signing run on `b782d00`
  committed nothing, and the tag is on the merge commit.
- **The tree check, before tagging,** at 22:50:31 UTC, on `b782d00`: all 272 files in the tree with a `.sigstore.json`
  bundle, every one in `data/`, gave `OK:` offline against `…/sign.yml@refs/heads/main`, one line each and no
  failure; the tree holds no `*.commit.json` file and no data file without a bundle. The negative control:
  `data/ibm_fez/k62-peak-check.json` against `…/sign.yml@refs/tags/v0.6.0` fails (exit status 1), its certificate
  naming `…/sign.yml@refs/heads/main`. The tool was `sigstore` 4.5.0, with Python 3.14.8 and pip 26.2.1 on macOS
  26.6.2 (arm64), installed by the author's standing leave (A20, C2) into a throwaway environment outside the
  repository, as for v0.6.0 (section 41): its 31 wheels downloaded first, then installed from that folder alone, `pip
  check` clean, no credentials, and the environment deleted afterwards. The git identity scan was clean (152 reachable
  commits).
- **The tag and the release.** `v0.7.0` is annotated and unsigned, as every earlier tag (tag object `bd0a013`, message
  "Manacitra 0.7.0"), on `b782d00`. The release is at <https://github.com/dogma-guru/manacitra/releases/tag/v0.7.0>,
  published at 22:57:02 UTC, with the changelog's 0.7.0 entry as its notes (its wrapped lines joined, the words
  unchanged).
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 23:00:38 UTC, with `sigstore` 4.5.0 in a second throwaway environment set
  up the same way and deleted afterwards (the paths below shortened to the file names):

  ```
  $ sigstore verify identity --offline manacitra-0.7.0-py3-none-any.whl manacitra-0.7.0.tar.gz SHA256SUMS --cert-identity https://github.com/dogma-guru/manacitra/.github/workflows/sign.yml@refs/tags/v0.7.0 --cert-oidc-issuer https://token.actions.githubusercontent.com
  OK: manacitra-0.7.0-py3-none-any.whl
  OK: manacitra-0.7.0.tar.gz
  OK: SHA256SUMS
  ```

  `shasum -a 256 -c SHA256SUMS` passes on both packages. The negative control: against `…@refs/tags/v0.6.0`, the
  wheel, the sdist and `SHA256SUMS` each fail (exit status 1), each certificate naming `…@refs/tags/v0.7.0`. The wheel
  carries version 0.7.0; neither package contains `data/`. GitHub's two source archives were not checked this time.
- **Zenodo.** GitHub's release events to Zenodo failed at publication: the delivery of `published` timed out at 22:57:13
  UTC, without an answer from Zenodo, and `released` and `created` were answered with HTTP 502. Zenodo had no v0.7.0
  record at 23:46 UTC. On the author's request in chat, the `published` delivery was sent again through GitHub's API at
  03:34:56 and 03:40:29 UTC on 16 October; both timed out (HTTP 504). A further redelivery at 08:47:55 UTC was accepted
  (HTTP 202), and Zenodo archived v0.7.0 with its own DOI, `10.5281/zenodo.23408345` (record created 08:48:08 UTC on 16
  October, its publication date 2026-10-16, linked to the `v0.7.0` tree), under the concept DOI
  `10.5281/zenodo.23228518`, which now resolves to it. It is the only v0.7.0 record under the concept DOI.
- **Step 4.** The README's version-DOI parenthetical names v0.7.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.

## 44. Amendment A25: finding 28, two frequencies on qubit 143 (16 October 2026)

**Why.** By the author's rulings of 16 October 2026, in chat: ruling R5 of the desk power check ("Let's go with your
recommendations"), the rule for test 7, the two-quadrature Ramsey on ibm_fez's qubit 143 ("Rule looks good, let's do
it"), its SHA-256 posted publicly, and the go for one job on ibm_fez. The job ran and the rule returned TWO FIXED
FREQUENCIES. The kickoff, reviewed by the author ("Looks good"), publishes the desk power check beside the rule as the
record of how the rule was reached, a choice the author may reverse before the pull request leaves draft. The merge
and each release step of 0.8.0 wait for their own go after the author's review.

**Order.** A new branch, `findings/t7-two-frequencies`, from `ee82e86` (the merge of pull request 49, the 0.7.0 DOI),
worked in a git worktree of its own outside the shared checkout. No hardware, no provider job and no contact with
anyone.

**Sources.** Test 7's hand-back, the desk power check's (version 5.1), the pre-test's script, the rule with its
`.sha256`, the version 5.1 kickoff and ruling R5, all from the author's working folders, which are not named here.
Nothing whose name contains "SEALED" was read, and no scorecard is in the repository. Every copied file was checked
against its hand-back's `SHA256SUMS` before it was copied, but the version 5.1 kickoff, which no `SHA256SUMS` lists; its
SHA-256 as read is in the power check's README. The rule hashes to the value posted in issue 50 of this repository at
21:00:21 UTC on 16 October 2026, 23 minutes before the job was submitted; the issue was not edited after it was opened.

**The data.**
- `ibm_fez/t7-ramsey-xy.json` (1.9 MB), in Kickoffs 53 to 62's layout: the counts with their labels, the job ID and
  times, the options as IBM recorded them, the window, the calibration record and the estimate before submission that
  the rule asks for (its one machine-time figure, with the allowance and IBM's formula beside it); under `archived`,
  the run's analysis, its bootstrap with every draw, and its readings after the data, whole.
- `ibm_fez/t7-rule.md`, byte for byte.
- `desk/t7-power-check/` and `desk/t7/`: the desk power check before the rule, with its README (the files and their
  SHA-256 values, the release asset's, and how to rerun it). Every file is as handed back but two scripts, whose
  docstrings' first lines named the author's working folder. The grid's results (21,973,170 bytes) go to the 0.8.0
  release as an asset, not into the tree.
- **The code**, in `source_code`: the builder as Kickoff 53's, also without the two per-shot rates and the functions
  that read the account; the analysis from line 1 to the line before `def main(`, without four lines that name paths in
  the author's working folders, the function that locates them and its call; the readings whole. The copy of the
  builder handed back differs from the script as run in three lines, none kept, so the record names the script as run.
- **Dropped:** the instance's name, the lines that read the account, the per-shot rates, the snapshots' file names, the
  hand-back's report, and the source folders' names and paths. The converter, a scratch tool outside the repository,
  refused to write the record if it or its kept code carried an instance's name, a dollar sign, a path, an email address
  or the source folder's name.

**The code.** `manacitra.wait` gains `ramsey_xy` (the X and Y circuits on one qubit at the waits the caller names, the
readout circuits as an optional third series), `ramsey_xy_band`, `ramsey_xy_fit` (the one-line and two-line fits
jointly over both quadratures on the caller's fitted waits, the held-out error on the others, P's lines held inside the
fitted waits' band, and the bootstrap; any rule's thresholds are the caller's, and the package names no verdict) and
`copies_check`. `manacitra.archive.records` leaves out `data/desk/`, whose files are not run records. Nothing else
changes: `build_wait_test`, `build_wait_ramsey`, `predicted_fidelity`, the sweep, the peak, the survey and `ramsey_fit`
keep their signatures and defaults. The telegraph model stays out of the package.

**The recompute.** `tests/_reuse_runs.py` gains `t7_ramsey_xy` and `t7_readings`: the rule's fits, held-out errors,
bootstrap and verdict through `ramsey_xy_fit`, the copies through `copies_check`, and the items beside the verdict and
the readings as the run's scripts computed them. `tests/_reproduce.py` gains the case, required to give TWO FIXED
FREQUENCIES.
- **Under numpy 2.5.3:** every archived number reproduces, the bootstrap's 2,000 draws of all three models included:
  3,215 fields, the largest difference 1.1·10⁻¹³.
- **Other random streams.** The recompute was rerun under 200 other seeds of every stream it draws. The verdict and its
  clauses did not change. δ's interval ends move by up to 0.0097 kHz and b's by 0.0024, and are excluded. The telegraph
  fit, whose bounds reach past the fitted waits' band, lands from some other random starts on a fit outside the band
  with a lower chi-square; its fields are excluded, and finding 28 says so.
- **The inventory:** 3,077 fields compared, 32 of them at 10⁻³, and 105 of the archived fields excluded with their
  movement; the bootstrap's record and the rest excluded with reasons.

**The power check, rerun.** Its fit-check stage, rerun from a copy of `data/desk/` with a clone at `9b260fb` and numpy
2.5.3, reproduced every one of the 4,176 leaves of `fitcheck-t7v51.json` but five: its time, the two scripts' SHA-256
(the published copies'), numpy's version and its wall time. The timing and the grid (3.8 hours on ten cores) were not
rerun.

**The text.**
- **`docs/findings.md`:** finding 28, with one figure (the two quadratures with both fits, and the envelope with P's
  nodes); its row in the table of all twenty-eight; in what has not been shown, three bullets (no cause named, the
  intervals a job average, one qubit, one job, one day).
- **`README.md`:** the opening section, "Latest finding: two frequencies on one qubit", in five sentences; a ninth row in
  the table of findings; "Twenty-eight findings"; a limit line for finding 28.
- **Elsewhere:** `docs/method.md`, a subsection on the two-quadrature Ramsey, the two-model fit and the desk power
  check; `docs/reproduce.md`, a pointer naming `b782d00` and the two reproduction lines; `docs/kickoffs.md`, the test 7
  row; `docs/index.md`, the reproduction row, the run dates and fourteen diagrams; `data/README.md`, the files, their
  formats, their recompute and the job IDs; `CHANGELOG.md`, the heading `## 0.8.0 (unreleased)`, the lead the kickoff
  fixed and the A25 entry.

**Readings, logged.** Every departure from the kickoff's wording is in the review packet (`A25-review-packet.md`), with
its reason.

**The tests:** 972 pass, against 945 at `ee82e86` (27 new). New: the tests of finding 28 and of the text beside it, the
README's opening section (A24's, replaced), the rule and its post, the power check's folder and the figure; the
two-quadrature circuits on the offline snapshot, and their equivalence with the run's own builder, run from its record;
the fit at stated lines, on one line at the run's shot counts (100 draws) and on the Nyquist alias; the copies check on
stated copies and on the run's counts; the telegraph fit inside and outside the band; the unchanged signatures; the desk
folder kept out of the run records; the reproduction case with its verdict mutation; and the inventory's marks. Changed:
the dates, the job IDs, the diagrams' count, the findings tables' tests (finding 28 is named as test 7, not a kickoff),
the code test (a script kept whole), and the A24 tests whose text A25 changed. The suite runs as CI runs it (`pytest -n
auto --dist loadfile`) in about six minutes here; the one-line check, in a file of its own, takes about three on one
worker. The text's tests were also run with every random generator of the recompute and of the package's fit drawing
from other seeds, and pass (A17).

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the fourteen new files (thirteen at first; the grid's run record by ruling R1). The
  signing workflow signs them, `data/README.md` and `data/SHA256SUMS` on `main` after a merge.
- **CI:** runs on the draft pull request.

**CI on the first push.** One test failed on Linux under Python 3.13, and passed under 3.11:
`test_the_telegraph_fit_inside_and_outside_the_band` counted 20 of the 40 other start draws reaching the telegraph
model's fit outside the band, where this machine (macOS, numpy 2.5.3) and the 3.11 job counted 19. Every other part of
the check held there: inside the band the same fit from all 40 draws, and outside it the same alias. How many of the
40 land outside the band follows the optimiser's path, which a platform's floating point can move (A17's lesson), so
finding 28 now says "about half of those 40 draws", and the test accepts 16 to 24.

**Ruling R1 (16 October 2026, the author's go given in chat: "Go with your recommendations").** It answers the
packet's fifteen questions: the source folder's name removed from the two scripts' first lines (Q1); the telegraph
check kept in finding 28 with its test (Q2); the scoped sentence on published rates (Q3); the range "findings 13 to 18
and 21" in the changelog's lead and in the not-shown bullet (Q4); the question set beside findings 14 and 15's fits
(Q5); no literature sentence in 0.8.0 (Q6); the power check's layout, `archive.records()` leaving out `data/desk/`
(Q7); the grid's run record, `grid-run-t7v51.json`, published in `data/desk/t7-power-check/` after its SHA-256 was
checked against the hand-back's `SHA256SUMS`, with what does not rerun from the repository alone as the README says
(Q8); the version 5.1 kickoff's name kept, with the README's line that "DRAFT" is the author's working label (Q9); the
power check kept beside the rule (Q10); the API names (Q11); the title (Q12); the README's limit line (Q13); the
note on the kickoffs page's test 7 row that no predictions were sealed for this run (Q14); and the position of the
rz(−90°) as the run's checks fixed it (Q15). The nine corrections of the packet's section 3a stand as written, and
the bullet on the physical origin of 143's offset gains one sentence on what finding 28 separates. The folder's
README also says to take the grid's run record out of a copy before rerunning the grid, which reads it as its own.

## 45. Release v0.8.0 (17 October 2026)

**What it carries.** Amendment A25 (pull request 51): the two-quadrature Ramsey and its fit (`manacitra.wait.ramsey_xy`,
`ramsey_xy_band`, `ramsey_xy_fit` and `copies_check`), with finding 28, its data and the desk power check that preceded
its rule (section 44). Pull request 51 was merged as `302a66c` with a merge commit, on the author's go after every check
had passed on its head, `b7313bb`, and its fourteen new data files, `data/README.md` and `data/SHA256SUMS` were signed
on `main` in the bundle commit `9e768fc`.

**The version, by the author's rulings** (16 October: the kickoff of A25, reviewed by the author; A25's ruling R1, the
review, with its addendum; and the goes for steps 6.1 and 6.2, given in chat), is 0.8.0.
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2026-10-17)
  and the README's citation; the changelog heading `## 0.8.0 (unreleased)` becomes `## 0.8.0 (17 October 2026)`, and
  the README's "To be released as 0.8.0." becomes "Released as 0.8.0 on 17 October 2026.". The date is the UTC date,
  as every date of a run and a record here is: the release pull request was made after 02:00 UTC on 17 October, the
  evening of 16 October in Rochester. The changelog's lead is the one the kickoff fixed, with ruling R1's range.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`;
  the README's sentence and the changelog heading are checked by `test_the_readme_opens_with_the_latest_findings` and
  `test_finding_28_beside_the_finding`, and "To be released as 0.8.0" joins the retired phrases.
- **The package.** Since 0.7.0, `src/` changes in `manacitra.wait` (A25's four public functions, four private helpers
  and nine constants) and in `manacitra.archive` (the `DESK` constant, and `records()` leaving out `data/desk/`), and in
  the version line; nothing else in the package changes. The packages build as `manacitra-0.8.0`; neither the wheel
  nor the sdist contains `data/`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.7.0's DOI until Zenodo has minted v0.8.0's (release
step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file.

**One test fixed.** `test_the_power_check_folder` compared the files of `data/desk/` with the folder README's table;
once the sign run on `main` had put a bundle beside each file, the comparison counted the bundles too and failed on
`main`'s head, `9e768fc` (pull request 51's checks had run before the bundles existed). It now leaves out the signing
workflow's bundles, as `manacitra.archive.is_bundle` names them, and passes with and without them.

**The release asset.** The desk power check's grid results, `results-t7v51.jsonl` (21,973,170 bytes, SHA-256
`27c29bc2c242312ff9b2ab3b22c987263aa2900ebdcf966c24e0fcc1369b1a48`, as `data/desk/t7-power-check/README.md` gives it),
are attached to the release at step 3 and checked from a fresh download against that SHA-256. The workflow's
`build-release` job signs the packages it builds and their `SHA256SUMS`; it does not build this file.

**The release path** is the release steps in `docs/index.md` section 9, each on the author's go:
1. the merge of this pull request with a merge commit, then signing on `main`;
2. the tree check against `…/sign.yml@refs/heads/main` and the git identity scan, then the annotated tag, on the bundle
   commit if there is one, otherwise on the merge commit;
3. the release, with its assets' signatures checked from a fresh download against `@refs/tags/v0.8.0`, and the
   negative control against `@refs/tags/v0.7.0`, and the power check's asset checked against its SHA-256;
4. the version DOI, once Zenodo has minted it.

The merge, the tag, the release and its verification, and the DOI are recorded here as each step is taken.

**The release (17 October 2026), each step by the author's go given in chat on 17 October (UTC).**
- **The merge of the amendment.** Pull request 51 (A25) was marked ready and merged as `302a66c` with a merge commit, at
  02:07:51 UTC, after every check had passed on its head, `b7313bb`. Signing on `main` wrote the bundles of its new data
  files, `data/README.md` and `data/SHA256SUMS` in `9e768fc`.
- **The merge of the release.** Pull request 52 (this release) was merged as `0248f12` with a merge commit, at 03:13:10
  UTC, after every check had passed on its head, `68377d1`. No signed file changed, and the signing run on `0248f12`
  committed nothing.
- **The first tree check,** at 03:23:09 to 03:24:03 UTC, on `0248f12`: all 286 files in `data/` have a bundle, and all
  286 gave OK offline against `…/sign.yml@refs/heads/main`. The negative control: `data/ibm_fez/t7-ramsey-xy.json`
  against `…/sign.yml@refs/tags/v0.7.0` fails (exit status 1), its certificate naming `…/sign.yml@refs/heads/main`. The
  git identity scan was clean (161 reachable commits).
- **The tag held.** `main`'s CI on `0248f12` passed, but before the tag the A26 kickoff arrived, which changes finding
  28's text (section 46). The author chose to hold the tag and to bring A26 into 0.8.0 on a branch of its own from
  `main`. Pull request 56 (A26) was merged as `3afb86b` with a merge commit, at 17:03:37 UTC, after every check had
  passed on its head, `94f464a`. Signing on `main` wrote the bundles of its two new data files, `data/README.md` and
  `data/SHA256SUMS` in `09bdebd`, and the tag is on that bundle commit.
- **The tree check, before tagging,** at 17:38:01 to 17:38:56 UTC, on `09bdebd`: all 288 files in `data/` have a bundle,
  and all 288 gave OK offline against `…/sign.yml@refs/heads/main`. The negative control: `data/ibm_fez/spans-t7.json`
  against `…/sign.yml@refs/tags/v0.7.0` fails (exit status 1). The git identity scan was clean (165 reachable commits).
  The DCO check over pull request 56's own commits, the range CI checks, passes; over `0248f12..09bdebd` it names
  GitHub's merge commit `3afb86b`, which has no Signed-off-by line, as 37 of the 38 merge commits on `main` have none,
  and it exempts the bundle commit.
- **The tool.** `sigstore` 4.5.0 (wheel `f045b207…`), with Python 3.14.8 and pip 26.2.1 on macOS 26.6.2 (arm64),
  installed by the author's standing leave (A20, C2) into a throwaway environment outside the repository: its 31 wheels
  downloaded first, then installed from that folder alone, `pip check` clean, no credentials. The same environment
  served both tree checks and the release's verification, and was deleted afterwards.
- **The tag and the release.** `v0.8.0` is annotated and unsigned, as every earlier tag (tag object `a6e75fd`, message
  "Manacitra 0.8.0"), on `09bdebd`, at 18:02:24 UTC, so the release keeps the date 17 October 2026. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.8.0>, published at 18:05:46 UTC, with the changelog's 0.8.0
  entry as its notes (its wrapped lines joined, the words unchanged) and the desk power check's `results-t7v51.jsonl`
  attached. Before it was attached, its SHA-256 was checked against the hand-back's `SHA256SUMS` and the folder README,
  and the identifier scan was clean on it.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, GitHub's two source archives and `results-t7v51.jsonl`, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 18:07:45 UTC: the wheel (144,225 bytes), the sdist (293,827 bytes),
  `SHA256SUMS` and `results-t7v51.jsonl` each gave exit status 0 offline against `…/sign.yml@refs/tags/v0.8.0`. `shasum
  -a 256 -c SHA256SUMS` passes on both packages, and the jsonl's SHA-256 is the folder README's. The negative control:
  against `…@refs/tags/v0.7.0`, all four fail (exit status 1), each certificate naming `…@refs/tags/v0.8.0`. The wheel
  carries version 0.8.0; neither package contains `data/`. GitHub's two source archives were not checked.
- **Zenodo.** GitHub's release events reached Zenodo at publication: `created` and `released` were answered with HTTP
  202, and `published` with HTTP 409. Zenodo archived v0.8.0 with its own DOI, `10.5281/zenodo.23440342` (record created
  18:06:00 UTC on 17 October, its publication date 2026-10-17, linked to the `v0.8.0` tree), under the concept DOI
  `10.5281/zenodo.23228518`, which now resolves to it. It is the only v0.8.0 record under the concept DOI.
- **Step 4.** The README's version-DOI parenthetical names v0.8.0's DOI, `CITATION.cff` lists it among its `identifiers`
  beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.

## 46. Amendment A26: finding 28 and the execution spans (17 October 2026)

**Why.** By the author's go of 17 October 2026, in chat ("We can do the finding 28 amendment now"), on the provider's
execution record of test 7's job, read after the data. Finding 28, as merged under A25, read the upper line's weight in
the order the circuits were submitted and placed its step in time "if the positions ran in order at an even pace". The
provider's record says the job ran as three execution spans, and the step lies at the first span's boundary. The
release of 0.8.0 waits for this amendment, because it changes finding 28's text: pull request 51 and the release pull
request 52 were merged, and the tree check passed, before the A26 kickoff arrived; the author chose to hold the tag
and to bring A26 into 0.8.0 on a branch of its own from `main`, with its changelog line under the dated heading.

**Order.** A new branch, `findings/t7-execution-spans`, from `0248f12` (the merge of the release pull request), worked
in a git worktree of its own. No hardware, no provider job, and no contact with anyone.

**Sources.** The test record's span check (`span-check-t9.md`, `spans-t9.json`, `span_check_t9.py`), each checked
against its folder's `SHA256SUMS` before anything was taken from it. Nothing whose name contains "SEALED" was read.

**The data.**
- `ibm_fez/spans-t7.json`: the span check's entry for test 7's job, every field as fetched (each span's start and stop
  as the record gives them, read as UTC, the positions and shots it ran, each position's shots in it, every position's
  metadata, IBM's job times, the time of the read), with a `meta` block; and the read, in `source_code`, as verbatim
  lines of the script as run without the three lines that listed the other six jobs it read.
- `ibm_fez/t7-span-readings.json`: the readings against the spans, computed by this repository's recompute, a sidecar
  that names `t7-ramsey-xy.json` and `spans-t7.json` by their SHA-256. `t7-ramsey-xy.json` keeps its released bytes:
  its signed record is not edited (A18's ruling R1).

**The recompute.** `tests/_reuse_runs.py` gains `t7_spans` (each span's duration and runs of positions, the gaps in
start order, and whether every position ran in one span with all its shots, from the provider's starts, stops and
positions) and `t7_span_readings` (the weight per span by the method of the ten blocks, the blocks and neighbours of
the boundaries, and the copies check split by span through `manacitra.wait.copies_check`). `tests/_reproduce.py` gains
the case "Test 7, the execution spans": 850 fields compared, the provider's own fields excluded as the record they are.
- **The weight per span:** 0.457, 0.315 and 0.274, over 33, 42 and 27 positions that pass the lever.
- **The copies check split by span:** the 43 circuits whose copies ran in the same span give a sum of z² of 34.9 on
  43 degrees of freedom; the 85 whose copies ran in different spans give 836.8 on 85, with all 27 circuits beyond
  |z| = 3.
- **The boundaries:** the first, between positions 99 and 100, in block 4; the second, between 199 and 200, in block 8.

**The text.**
- **`docs/findings.md`, finding 28:** the reading in time ("sat near 0.45 for the first 100 or so of the 260 positions,
  about a minute into the three-minute run …") is replaced by the three spans, their times and gaps, the weight per
  span, the step at the first boundary with its neighbours, the blocks that hold the boundaries and the copies check
  split by span; the first consequence speaks of spans, not minutes; a labelled reading after the data names two
  classes of candidate as theories that can be proved wrong, untested. In what has not been shown, the bullet on the
  job average is rewritten and one bullet is added (what happens between execution spans).
- **Elsewhere:** the README's opening sentence on the weight; `docs/method.md`, two sentences under the copies check;
  `docs/reproduce.md`, the line that reproduces the span readings; `data/README.md`, the two files, their format and
  their recompute; `CHANGELOG.md`, the A26 line under 0.8.0.

**Readings, logged.** Every departure from the kickoff's wording is in the review packet (`A26-review-packet.md`), with
its reason.

**The tests:** 981 pass, against 972 at `0248f12` (9 new): finding 28's execution spans; the read kept as verbatim
lines; the reproduction case; and the data checks of the two new records. Changed: finding 28's tests for the new text,
the README opening's, the dates (three records on 16 October) and the not-shown bullets.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the two new files. The signing workflow signs them, `data/README.md` and
  `data/SHA256SUMS` on `main` after a merge; the tag waits for that.
- **CI:** runs on the draft pull request.

**Ruling R1 (17 October 2026, the author's go given in chat: "I approve the recommendations").** It answers the packet's
nine questions: the sidecar for the readings (Q1); "in the order the circuits were submitted" for the ten blocks (Q2);
"within each span the blocks agreed within their standard errors", with the three χ² figures, as written (Q3);
ibm_kingston named in finding 28's sentence on the test record's span check, the processor confirmed by the author in
chat on 17 October 2026, which the span check's files do not record (Q4); the changelog's lead, "The weight differed
between the job's three execution spans, from about 0.46 to 0.27, which the rule did not assume and finding 28 reports
as what the counts show." in place of the sentence that gave the job's duration (Q5); the README's table row, "the
weight differed between the job's execution spans" (Q6); the read kept as code, with its own test (Q7); the release date
following the tag's UTC day, with nothing to change before the tag (Q8); and the title (Q9). The tests of the three
sentences follow them.

## 47. Amendment A27: finding 29, the gated states, and the desk model Sandhi (17 October 2026)

**Why.** By the author's rulings of 17 October 2026, in chat: the findings decision ("Let's put Sandhi in the
repository"), one finding built on test 11's record with the kingston tests as the record of how its shape was found,
and the name Sandhi for the desk model. Finding 28's reading by execution span raised the question four tests on 17
October asked: when does a qubit's fringe change within a job, and when does it not.

**Order.** A new branch, `findings/t11-gated-states`, from `d57fe39` (0.8.0's version-DOI pull request merged), worked
in a git worktree of its own. No hardware, no provider job, and no contact with anyone.

**Sources.** The four rules (`t8-rule.md`, `t9-rule.md`, `t10-rule.md`, `t11-rule.md`), each checked against its
`.sha256` sidecar and against the public issue that carries it (issues 53, 54, 55 and 58); the hand-backs of tests 8 to
11 and of the span check, each file checked against its folder's `SHA256SUMS` before anything was taken from it; the
desk model's run 3.1, its 92 files checked against its `SHA256SUMS`; the model's kickoffs and its naming ruling. Files
not in their folder's `SHA256SUMS` (test 9's desk check and span-check write-up, the dry runs) were not copied. Nothing
whose name contains "SEALED" or "mantri-read" was read; the model's `historical-scorecard.json`, its own output, which
the kickoff names for publication, was read to be copied and scanned.

**The data.**
- `ibm_kingston/t8-survey.json`, `t9-day2-scan.json` and `t10-monitor.json`, `ibm_fez/t11-day2-monitor.json`: one record
  per test, in A25's layout: the jobs' records, the estimates before submission the rules ask for, the decisions on the
  later jobs, the analysis and readings under `archived`, the window and the calibration record, and the run's code as
  verbatim lines of the scripts as run. Left out of the records: each estimate's rate per shot and the earlier jobs'
  machine times, the allowance left after each job, and the snapshots' names.
- Beside the kingston records, each job's counts as the hand-back's gzip copy, byte for byte, and test 10's analysis
  record (`fits-t10.json.gz`), each named by its SHA-256; test 8's jobs 1 and 2 and test 9's job 1 fits as gzip copies
  made here (`fits-t8-job1.json.gz`, `fits-t8-job2.json.gz`, `fits-t9-job1.json.gz`), each record naming both SHA-256
  values. Test 11's counts are in its record.
- `ibm_kingston/spans-t8-t9.json`: the span check's entries for test 9's four jobs and test 8's jobs 1 and 3, its
  comparison of the scan's change points with the span boundaries, and its read without the line that lists test 7's
  job.
- The rules byte for byte, beside the records; the desk checks of tests 10 and 11 (the scripts and their reruns); test
  11's rulings, hash check and series tables.
- `desk/sandhi/`: the kickoffs of versions 2 and 3, version 3's errata and the naming ruling, with the desk runner's
  service written "the desk runner" in six places; and run 3.1 as delivered, with its scripts and `SHA256SUMS`. Three of
  its ledgers (`rates-model-01-v3.json`, `shuffled-stamp-ledger.json`, `normalized-trials.json`) are for the release's
  assets. `run.log` and two ledgers, `events-model-01-v3.json` and `frequency-ledger.json`, are not published: each
  carries a path of the runner's own folders, in a hashed record.

**The code.** `manacitra.wait` gains `ramsey_monitor`, `span_assignment`, `monitor_phase`, `median_phase` and
`monitor_weight`, ported from tests 10 and 11's analysis (`phase_t10.py`, `monitor_t11.py`), with the floors and
thresholds the caller's and no verdict words. On tests 10 and 11's archived counts they give every number those analyses
wrote, exactly. `tests/_reuse_runs.py`'s `t7_spans` takes a job's shots per position, test 7's 1,500 by default. The
identifier scan allows two exact forms more: a bootstrap's seed list as test 8's fits record it, and one field name of
test 11's analysis record.

**The recompute.** `tests/_reuse_runs.py` and `tests/_reproduce.py` gain four cases:
- "Test 10, the phase monitor": every qubit's verdict and numbers in all three jobs, the counts of verdicts and the
  pooled verdicts, by `monitor_phase` with the rule's thresholds: 7,576 fields, every one exact.
- "Test 11, day 2 and the monitor": job 1's fits, bootstrap, verdict, readings, weight per span and boundary changes by
  the functions the run used (`t7_ramsey_xy`, `t7_readings`, `t7_spans`, `t7_span_readings`) with its seeds; jobs 2 and
  3's phase and weight per repeat, switches, weight per span, boundary tables and verdicts by `monitor_phase` and
  `monitor_weight`; the pooled verdicts and the gap: 8,605 fields. Job 1's analysis draws five random streams, as test
  7's does, and A25's rule for test 7 is applied to it: the 39 fields that move by 8·10⁻⁴ or more over 200 other seeds
  of those streams (the telegraph diagnostic's fit, the bootstrap intervals that reach 10⁻³, the counts of failed starts
  and the periodogram's heights over its floor) are excluded with their movement, and 26 that move less are compared at
  10⁻³; every other field is exact. The first push compared all of job 1's fields; on CI's Linux runners the largest
  difference fell in two of the 39: S's count of failed starts, by 1, under Python 3.11, and a line of the telegraph
  diagnostic, by 500 kHz, under 3.13.
- "Test 9, job 1 on 43 and 134": the verdicts, the clauses and the band by `ramsey_xy_fit` with the run's seeds, exact.
  The fits' parameters and percentiles differ from the run's by up to 3.5·10⁻⁴ (multi-threaded; 6.3·10⁻⁷ with one thread
  per library), the run having fitted on six workers; they are excluded with that movement. Under 200 other seeds of its
  three random streams both verdicts held every time, and on 134 the two clauses on delta's lower bound against the
  5 kHz floor changed under 24: the bound, 35.06 kHz from the run's seeds, fell below the floor, to as low as 3.7 kHz.
  Those two clauses are excluded with that movement; the verdicts, the band and the other clauses stay exact.
- "Tests 8 and 9, the execution spans": each job's durations, runs of positions and gaps from the provider's record: 125
  fields, exact.
Test 8's record has no recompute case: its 132 qubits' fits with 2,000 bootstrap draws each are kept as the run wrote
them, every field excluded with its reason, as test 9's scan fits are. `tests/test_sandhi.py` checks that the model's
run is published as delivered, that its report carries the counts finding 29 quotes, and recomputes from the
repository's records the weight boundaries they hold (test 7's, test 11's job 1 and the monitor's); given the ledgers,
it recomputes every frequency count and the 38 shuffled weight boundaries from their rows.

**The text.**
- **`docs/findings.md`:** finding 29, in the order the records were made, each test's rule, verdicts and the numbers
  that decide them, with its items beside the verdict in the rule's order; the span reading; what the five records show
  together; the desk model Sandhi and the scorecard of its earlier bets. The table of findings gains its row. In what
  has not been shown, five bullets are added.
- **Elsewhere:** the README opens with finding 29 and its table of findings gains a tenth row; `docs/method.md` gains a
  subsection on the monitor, reading a job by execution span and a desk model as a step; `docs/reproduce.md`, the
  commits tests 8 to 11 were built at and the lines that reproduce them; `data/README.md`, the five records, the files
  beside them, their formats and what was changed when copying; `CHANGELOG.md`, `## 0.9.0 (unreleased)` with the lead
  the kickoff fixed and the A27 entry.
- **Not made:** the two figures the kickoff offers. By ruling R1 (item 15) they stay out of 0.9.0, and come back
  under their own ruling after test 13.

**Readings, logged.** Every departure from the kickoff's wording is in the review packet (`A27-review-packet.md`), with
its reason.

**The tests:** 1,007 pass and 1 is skipped (it needs the ledgers), against 981 at `d57fe39`.

**After the amendment.**
- **Ruff:** clean.
- **The identifier scan:** clean on the tree, on the staged files and on the git metadata.
- **The DCO check:** clean on the branch.
- **`data/SHA256SUMS`:** gains the new files. The signing workflow signs them on `main` after a merge.

**Ruling R1 (18 October 2026, the author's go given in chat: "I approve r1 for a27").** It answers the packet's
twenty-two questions and adds a twenty-third. Accepted as built: test 8's hash recorded before its run and posted after
it (1); the fits files kept in the tree as gzip copies (2); the counts as gzip (3); the model's scorecard published as
its output (5); the spans' sizes, the floors and test 11's time as the records give them (6, 8, 9); the commits of the
reruns (10); test 9's recompute and the scope of the recompute (12, 13); the scorecard as computed facts (14); the
kickoffs rows, the limits line, the scan's two exact forms, Sandhi's rerun line and the title (16, 18, 19, 21, 22).
Changed: two of the model's ledgers attached to the release as copies with their one `command` field written "[the desk
runner's environment]", both hashes in the folder's README, and `run.log` held (4); the changelog's lead takes the
runner's proposal (7); test 9's desk check copied as read, its SHA-256 in its record (11); A26's rerun line corrected to
`-k "spans and 7"` (20); the figures left out of 0.9.0 (15). Item 23, from test 12's recount: every sentence that stated
or implied that nothing changed inside a span in time, that the state held during a span, or that the monitor resolves
time within a span is recast as what the rules counted, switches between adjacent repeats of a span above each design's
floor and the level per span, the numbers and the verdict words unchanged: twenty sentences in finding 29, the README,
`docs/method.md`, the changelog and Sandhi's README, listed before and after in the hand-back's `A27-R1-sentences.md`.
Two sentences are added: test 12's place beside the record, in finding 29's close, and a bullet in what has not been
shown on the order in which a span's shots ran. Two tests that quote recast sentences follow them. The pull request is
held as a draft pending ruling R2, which follows test 13's per-shot read.

**Ruling R2 (18 October 2026, approved by the author in chat: "I approve A27 r2"), and its step two (approved by the
author about 07:13 UTC: "Approve and make the gated states change"; the go for it in chat: "Go as you recommend").**
Part A committed R1 (above). Part B follows tests 13 and 15. Test 13
([issue 61](https://github.com/dogma-guru/manacitra/issues/61)) read the per-shot results of test 11's monitor jobs and
test 12's: within an execution span every circuit sees the same state at the same shot index (SHARED in all nine
spans). Test 15 ([issue 63](https://github.com/dogma-guru/manacitra/issues/63)) read every monitor job on the record the
same way and fixed the error of a span's weight as that of a time average, √(2 b(1 − b) τ_c / T); under it, all 17
boundaries read are NO CHANGE.
- **A correction, recorded as one.** The rules of tests 10, 11, 12 and 14, and A26's span readings, propagated the
  shots' binomial noise as the error of a level per span. With the state shared within a span, that is not its error.
  Every sentence built on it that read a weight level difference at a span boundary as a change is recast: in finding
  29, the README, `docs/method.md`, the changelog and Sandhi's README. The verdict words and counts stand as their
  rules computed them, each rule's error named as what it was. No rule file is changed. The ruling's own text erred in
  five places, recorded in its step two: (f)'s literature, "on the record" for "of a monitor job", "1.6" for 1.16,
  "50 to 250" for T/(2τ_c), and test 14's attribution past its NOT USABLE gate.
- **Finding 29** is rewritten in the ruling's order: the records with their verdicts, then (a) the spans, (b) the
  state shared within a span, (c) the two lines on 143 as two states seen in turn, (d) the error of a span's weight,
  with test 15's table of every boundary in all its columns, the published shot-noise ratios among them, (e) the frame
  and the stamps, and (f) Sandhi set down at version 3, its files kept as published. The ruling's comparison with the
  literature is left out: A20's citation rule and the kickoff's word ban stand, and the comparison waits for a
  literature pass under A20. "True by construction" is said only of the jobs that read SHARED; test 10's job 3, which
  holds no qubit that can show the sharing, and test 9's scans keep their zero counts with the returned-order caveat.
  Where the README, the thread row, the changelog lead, Sandhi's README and the bullet on the order of a span's shots
  say that a span's circuits share the state, they say on which qubits: those where tests 13 and 15 read SHARED.
  One number departs from test 15's report: the longest mean run on 143's upper line is 0.3845 s in its record, 0.38
  at two places, where the report gives 0.39.
- **The name, retired.** By the author's ruling the finding's first name, "the gated states", is retired, a dated
  refusal: the record does not show gates; it shows a state shared within a span, switching in tenths of a second.
  The finding is now "The shared state within a span: when a qubit's fringe changes within a job", in its title, its
  row in the findings table, the README's heading, anchor and thread row, and the tests that quote them. "The gated
  states" stays where it was the name at the time: Sandhi's version 3 (its README's heading, its kickoffs' file
  names), this section's heading and the branch's name. The pull request's title follows the finding's.
- **Finding 28** is not rewritten. It gains one sentence at its end, pointing to test 15's borrowed reading of test 7's
  two boundaries (BETWEEN, 2.65; NO CHANGE, 0.71), and its two bullets in what has not been shown gain the clause
  "read again under finding 29, part (d)".
- **The data.** In `data/ibm_fez/`: tests 12 and 14's records, with their counts (`t12-short-monitor.json`,
  `t14-in-phase-control.json`, test 14's job machine time left out), and tests 13 and 15's
  (`t13-per-shot-read.json`, `t15-error-model-read.json`), each naming every per-shot array by its SHA-256, the arrays
  not published. Beside them: the four rules byte for byte, each checked against its sidecar and its issue (59, 61, 62
  and 63); their desk checks, hash checks, rulings, tables and test 15's logs, each checked against its hand-back's
  `SHA256SUMS` first. The four logs are published as `.log.txt`, their content byte for byte, each record giving the
  hand-back's name and SHA-256 beside the published name. Every file of the four hand-backs is in its `SHA256SUMS`.
  There is no recompute case for tests 12 to 15: every field of their records is excluded with its reason, and
  finding 29's numbers from them are checked by `tests/test_readme_numbers.py`. The identifier scan allows one exact
  form more: a field name of test 12's analysis record.
- **The tests.** `test_finding_29` checks the new sentences' numbers against the four records, and test 15's table
  row by row against its `boundaries`; its word check strips exactly `` `telegraph_sd` ``, the one quoted field name.
  The README's opening, the dates, the thread table and the data README's count of job IDs follow the recast.
  1,019 tests pass and 1 is skipped (the ledger test), against 1,007 and 1 at `8aebe1e`.

**Ruling R3 (18 October 2026, approved by the author: "I approve the changes").** An independent review of `dd769b3`,
from the public repository alone, made seven findings, all accepted; four trace to the wording of the rules, the
readings and the kickoff, recorded as such. No rule file, verdict word or count changes; each change is to what a sentence claims or
what a test computes.
- **B1.** The kingston qubits outside test 15's separable list get the word NOT SEPARABLE from its rule whatever their
  ratio, and finding 29 no longer says their ratio is near 1 whatever the order: their median was near 1.06 in each job,
  and 25 of 546 span readings, on 8 qubits, exceeded 3. The finding draws nothing from them, and what has not been shown
  says the shared-state reading is drawn only from qubits with two resolved lines.
- **S1.** "A third of one chip" becomes the population measured: about a third of the 47 kingston qubits compared
  across two stamps (16) changed by 4 kHz or more in the one-line fit.
- **S2.** "Every circuit sees the same state" becomes the dependence measured in the rows tested (the means at equal
  returned shot index far beyond independent shots), with the shared state as the reading of it and "the same stretch
  of time" conditional on that reading.
- **S3.** Correlation lags and runs are given in sweeps, returned indices, first; seconds only if the returned indices
  are chronological sweeps evenly spaced across the span. The duty is the fraction of a span's returned indices in the
  high state. The kingston runs carry test 15's inflation flags.
- **S4.** The error is named as test 15's estimated sampling standard deviation of a span's duty under its stationary
  two-state model with exponential correlation; a NO CHANGE carries no evidence of a change under that model and does
  not show the duties equal. The widest quarter-span duties on 143 are carried, and the 17 read boundaries are said to
  share spans and jobs.
- **S5.** `test_finding_29` recomputes every separable span (42) from test 15's published sweep means, recovered exactly
  as fractions of the span's rows, and checks the read's duty, lag, word, switches, runs, quarter-span duties, middle
  fifth, inflation flag and standard deviation against them; it then derives every cell of the boundary table from those
  spans and from the records that published the shot-noise ratios (tests 11, 12 and 14), recomputes the three ratios
  between 143's jobs, B1's counts and S1's 16 of 47 from the fits. Its string checks remain: the sentences it quotes,
  the README's opening and the dates are checked as strings against the text, each number in them read from a record.
- **M1.** A new pull request description, written around R2 and R3, with the first kept under a dated heading.
- **The desk check** of test 15 is described in the data index as an approximate calibration of its model.
  1,019 tests pass and 1 is skipped (the ledger test), as at `dd769b3`; R3 adds checks inside existing tests.

## 48. Release v0.9.0 (18 October 2026)

**What it carries.** Amendment A27 (pull request 60), section 47: finding 29, "The shared state within a span: when a
qubit's fringe changes within a job", on tests 8 to 15; the records of those tests; and the desk model Sandhi, set down
at version 3, under rulings R1 to R3, the last applying an independent review. Pull request 60 was merged as `be85d22`
with a merge commit, on the author's go ("merge it") after every check had passed on its head, `04b8e72`. Its new and
changed data files were signed on `main` in the bundle commit `374cbc4`, which changes bundles only (94 new, 2 signed
again).

**The tree check on `374cbc4`,** by the author's next go:
- All 382 files in `data/` have a bundle, and all 382 verified offline against `…/sign.yml@refs/heads/main`.
- The negative control, a data file against `@refs/tags/v0.7.0`, fails as it should.
- The tool was `sigstore` 4.5.0, installed by the author's standing leave (A20, C2) in a throwaway environment
  outside the repository, with the same wheel as 0.7.0's and 0.8.0's checks.
- The git identity scan is clean.
- The sign-off check over `d57fe39..374cbc4` flags only GitHub's merge commit `be85d22`, as at 0.8.0 (section 45); the
  bot's bundle commit is exempt, and every contributor commit is signed off.

**The version, by the author's rulings** (17 and 18 October: the kickoff of A27, its rulings R1 to R3, and the goes
for the merge, the tree check and this pull request, given in chat), is 0.9.0.
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2026-10-18)
  and the README's citation. The changelog heading `## 0.9.0 (unreleased)` becomes `## 0.9.0 (18 October 2026)`, and
  the README's "To be released as 0.9.0." becomes "Released as 0.9.0 on 18 October 2026.". The date is the UTC date,
  as every date of a run and a record here is.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`.
  The README's sentence and the changelog heading are checked by `test_the_readme_opens_with_the_latest_findings`, and
  "To be released as 0.9.0" joins the retired phrases.
- **The package.** Since 0.8.0, `src/` changes only in `manacitra.wait` and in the version line. `manacitra.wait` gains
  five public functions (`ramsey_monitor`, `span_assignment`, `monitor_phase`, `median_phase` and `monitor_weight`),
  one constant (`RAMSEY_MONITOR_READOUT`) and three private helpers. The packages build as `manacitra-0.9.0`, and
  neither the wheel nor the sdist contains `data/`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.8.0's DOI until Zenodo has minted v0.9.0's
(release step 4).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file.

**One test fixed.** `test_the_run_is_published_as_delivered` checked every file of Sandhi's `kickoffs/` folder
against the folder README. Once the sign run on `main` had put a bundle beside each file, it read the bundles as
kickoffs and failed on `main`'s head, `374cbc4`, since pull request 60's checks had run before the bundles existed. It
now leaves out the signing workflow's bundles, as `manacitra.archive.is_bundle` names them, as 0.8.0's release did
for the power check's folder (section 45).

**The release assets.** The desk model's three large ledgers and the two ledger copies of ruling R1, as Sandhi's
folder README lists them with their sizes and SHA-256. They are attached to the release at step 3, and each is checked
from a fresh download against the SHA-256 that README gives. The workflow's `build-release` job signs the packages it
builds and their `SHA256SUMS`; it does not build these files.

**The release path** is the release steps in `docs/index.md` section 9, each on the author's go:
1. the merge of this pull request with a merge commit, then signing on `main`;
2. the tree check against `…/sign.yml@refs/heads/main` and the git identity scan, then the annotated tag, on the bundle
   commit if there is one, otherwise on the merge commit;
3. the release, with its assets' signatures checked from a fresh download against `@refs/tags/v0.9.0`, and the
   negative control against `@refs/tags/v0.8.0`, and the five model assets checked against their SHA-256;
4. the version DOI, once Zenodo has minted it (`docs/v0.9.0-doi`).

The merge, the tag, the release and its verification, and the DOI are recorded here as each step is taken. The
hand-back is `release-0.9.0-report.md`.

**The release (18 October 2026), each step by the author's go given in chat on 18 October (UTC).**
- **The merge of the amendment.** Pull request 60 (A27) was marked ready and merged as `be85d22` with a merge commit,
  at 11:29:24 UTC, after every check had passed on its head, `04b8e72`. Signing on `main` wrote the bundles of its new
  and changed data files in `374cbc4`.
- **The first tree check,** at 12:39:01 to 12:40:14 UTC, on `374cbc4`: all 382 files in `data/` have a bundle, and all
  382 gave OK offline against `…/sign.yml@refs/heads/main`. The negative control: `data/ibm_fez/t15-error-model-read.json`
  against `…/sign.yml@refs/tags/v0.7.0` fails (exit status 1), its certificate naming `…/sign.yml@refs/heads/main`. The
  git identity scan was clean (174 reachable commits).
- **The merge of the release.** Pull request 64 (this release) was merged as `1dd778c` with a merge commit, at 14:01:45
  UTC, after every check had passed on its head, `ef7c39b`. No signed file changed, and the signing run on `1dd778c`
  committed nothing, so the tag is on the merge commit.
- **The tree check, before tagging,** at 15:29:15 to 15:30:26 UTC, on `1dd778c`: all 382 files in `data/` have a bundle,
  and all 382 gave OK offline against `…/sign.yml@refs/heads/main`; `data/` is unchanged since `374cbc4`. The negative
  control: `data/ibm_fez/t13-per-shot-read.json` against `…/sign.yml@refs/tags/v0.8.0` fails (exit status 1). The git
  identity scan was clean (176 reachable commits). The DCO check over `d57fe39..1dd778c` names GitHub's two merge
  commits, `be85d22` and `1dd778c`, which have no Signed-off-by line, as at 0.8.0; every contributor commit is signed off.
- **The tool.** `sigstore` 4.5.0 (wheel `f045b207…`), with Python 3.14.8 and pip 26.2.1 on macOS (arm64), installed by
  the author's standing leave (A20, C2) into a throwaway environment outside the repository: its 31 wheels downloaded
  first, then installed from that folder alone, `pip check` clean, no credentials. The same environment served both
  tree checks and the release's verification, and was deleted afterwards.
- **The tag and the release.** `v0.9.0` is annotated and unsigned, as every earlier tag (tag object `8400a6e`, message
  "Manacitra 0.9.0"), on `1dd778c`, at 15:31:37 UTC. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.9.0>, published at 15:39:25 UTC, with the changelog's 0.9.0
  entry as its notes and the desk model's five ledgers attached. Before they were attached, each one's size and SHA-256
  were checked against Sandhi's folder README at the tag, and the identifier scan was clean on all five.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, GitHub's two source archives and the five ledgers, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 15:41:37 UTC, each file checked one at a time:
  - All ten files gave exit status 0 offline against `…/sign.yml@refs/tags/v0.9.0`: the wheel (151,606 bytes), the sdist
    (321,084 bytes), `SHA256SUMS`, the five ledgers and GitHub's two source archives.
  - `shasum -a 256 -c SHA256SUMS` passes on both packages, and each ledger's SHA-256 is Sandhi's README's.
  - The negative control: against `…@refs/tags/v0.8.0`, all ten fail (exit status 1).
  - The wheel carries version 0.9.0, and neither package contains `data/`.
- **Zenodo.** GitHub's release events reached Zenodo: `created` (at 15:34:39 UTC, when the release was begun) and
  `released` were answered with HTTP 202, and `published` with HTTP 409, as at 0.8.0. Zenodo archived v0.9.0 with its own
  DOI, `10.5281/zenodo.23454906` (record created 15:39:40 UTC, its publication date 2026-10-18, linked to the `v0.9.0`
  tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it. It is the only v0.9.0 record under
  the concept DOI.
- **Step 4.** The README's version-DOI parenthetical names v0.9.0's DOI, `CITATION.cff` lists it among its `identifiers`
  beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.

## 49. Amendment A28: finding 30, the duty across spans, jobs and days, and release 0.10.0 (19 October 2026)

**Why.** By the author's approval of A28 on 19 October 2026 ("A28 is approved", in chat) and three answers given in
chat that day: 0.10.0 adds the per-shot read to the package; the 19 October note that test 17's rule says is
"published with the run" enters the repository as a dated excerpt, not as the whole file; and round 5c of the desk
power check is published beside round 5b. Two rulings were given in chat while the amendment was drafted: round 5c's
files are published under "round5c" names, with "the second machine" for the machine's name; and finding 30's title
reads "the desk model's scored bets", without the word "first", since finding 29 records bets of the model scored
earlier. The author named the issues that carry Sandhi's prediction digests: 66 (version 4) and 68 (version 4.1).

**Order.** A new branch, `findings/t17-the-duty-held`, from `f88ee7b` (0.9.0's version-DOI pull request merged),
worked in a git worktree of its own. No hardware, no provider job, and no contact with anyone. One commit per step:
the package, the data, the finding and the pages beside it, Sandhi, round 5c, the changelog.

**Sources.** The three rules (`t11-rule.md`, run unchanged on day 3; `t16-rule.md`; `t17-rule.md`), each checked
against its `.sha256` sidecar and against the public issue that carries it (issues 58, 67 and 69); the hand-backs of
day 3 and tests 16 and 17, every file checked against its folder's `SHA256SUMS` before anything was taken from it; the
model's two folders, checked against their `SHA256SUMS` and `FORECAST-SHA256SUMS`, and their prediction digests
against issues 66 and 68; round 5c's folder against its `SHA256SUMS`. Nothing whose name contains "SEALED",
"mantri-read", "mantri-check" or "scorecard-and" was read. The one exception the kickoff names, the note of 19 October,
was checked by its SHA-256 (`31808acd…352d`, as ruling 4 of test 17 names it) and by an exact byte search for its one
line, which occurs once, without the file being opened.

**The data.**
- `ibm_fez/t11-day3-monitor.json`, `t16-day3-per-shot-read.json` and `t17-long-monitor.json`: one record per test, in
  A27's layout. Left out of the records: each estimate's rate per shot; on day 3, the machine times of day 2's jobs set
  beside each estimate; the snapshots' names; and one line of test 17's go record, the author's message that names an
  allowance figure. The per-shot arrays are named by their SHA-256 and not published.
- The rules of tests 16 and 17 byte for byte; day 3's, 16's and 17's hash checks, rulings, tables and desk-check reruns
  beside them, the logs renamed `.log.txt`; `t17-middle-note-excerpt.md`, the note's one line with three sentences.
- `desk/sandhi/v4/` and `v4.1/` and two more kickoffs (see below), and `desk/t7-power-check-round5c/` (see below).

**The code.** `manacitra.wait` gains `sweep_series`, `sharing_ratio`, `two_state_reading`, `time_average_sd`,
`boundary_ratio` and `sweep_autocorrelation`, ported from test 15's `read_t15.py`, which tests 16 and 17 ran unchanged.
On the archived arrays of tests 16 and 17 they reproduce the fits files' 8,964 and 14,676 compared quantities, the
largest difference 1.4·10⁻¹⁷. The words, their thresholds and the branch rule stay with the caller.

**The recompute.** `tests/_reuse_runs.py` and `tests/_reproduce.py` gain three cases:
- "Test 11 on a third day": day 3's three jobs by the functions day 2's recompute uses, with day 2's seeds: 8,627
  fields. Job 1's analysis draws five random streams; under A25's rule for test 7, applied as A27 applied it to day 2,
  200 other seeds of those streams moved 41 of its fields by 8·10⁻⁴ or more: 11 fields are excluded with their
  movement, the periodogram's list of peaks over its floor is excluded whole (its last peaks sit within 0.03 to 0.06 of
  the floor, so its length can change on another stream), and 30 fields that move less are compared at 10⁻³. Every
  other field is exact, and the case passes under A25's other random stream.
- "Test 16, the per-shot read of day 3": 289 fields, recomputed through the package from the sweep means the read
  published (each recovered exactly as a count over the span's rows): every span's ratio, duty, lag, correlation time
  and sd, the four boundaries with their sensitivities, the jobs, the day means, the middle span against the ends, and
  job 1's borrowed rows, each within 5·10⁻¹⁵ of the record.
- "Test 17, the per-shot read and the middle test": 613 fields the same way, with the middle test's span positions,
  contrasts, Z and word; Z is −0.9707.
`tests/test_wait.py` plants a two-state process and recovers its duty and correlation time within their sampling error,
and, given test 17's arrays in `MANACITRA_SHOTS`, reproduces its long job's read; the test is skipped where the arrays
are absent, as they are on CI.

**Sandhi, versions 4 and 4.1.** Each version's report, predictions, fits, hierarchy, checks, scorer with its
dependencies and tests, C source, runtime record, run log, README and sums, and the scorecards of tests 16 and 17. The
compiled library is not committed. Local paths that the scorer or the runner wrote are written "[local path]", and the
desk runner's service "the desk runner", in the files the folder's README lists, each with both SHA-256 values. Files
over 5 MB (the two versions' fits and version 4's checks) are for the release's assets.

**Round 5c.** Its report, environment record, comparison script and output, and tables, under "round5c" names, with
"the second machine" for the machine's name and the private folder's name replaced, each with both SHA-256 values in the
folder's README; its results for the release's assets; the battery guard and the other run control left out and
listed. The README's four sentences were recounted from the two result files.

**The text.** Finding 30 in `docs/findings.md`, with its table row and four edits to what has not been shown; the
README's opening, its eleventh thread row, the count of thirty and one line under its limits; `docs/method.md`, two
subsections; `docs/reproduce.md`, the commits and lines; `docs/kickoffs.md`, three rows; `docs/index.md`, one row;
`data/README.md`, the records and folders; `CHANGELOG.md`, `## 0.10.0 (unreleased)` with the lead fixed in the kickoff.
Two figures, made from the data by `docs/make_diagrams.py`: the long job's sweep series by span with each threshold, and
the duties by span of day 3 and the long job with their errors and the day means.

**Checks.** The full suite and ruff; the identifier scan over the tree, the staged files and the git history, with the
vocabulary list; the DCO check; `tools/sha256sums.py --check`; every copied file scanned before it was copied; every
added line checked for dashes, the kickoff's words to avoid and the two offset words.

**CI on the first push.** Both test jobs failed three tests on `795a2ea`, and 1,047 passed: the check of
`data/SHA256SUMS`, and Sandhi's test of versions 4 and 4.1. A git ignore rule outside the repository (`*.log`) had kept
the two versions' `run.log` files out of `37f46ee`, while they stayed in the working tree, where every check passed.
`ef853d2` adds both as published, with the SHA-256 that `data/SHA256SUMS` and the folder's README already gave; the full
suite passed in a clean clone of the branch.

**Ruling R1 (19 October 2026, given by the author in chat: "Yes, these four are my rulings, the amendment of the
changelog's fixed lead included.").** It answers four of the packet's questions:
- Q1, the correlation time. The packet said the per-span correlation times of 17 and 19 October did not overlap; they
  do, once test 17's spans are counted: 0.121 to 0.191 s on 17 October, 0.143 to 0.349 s on 19 October (day 3 alone,
  0.193 to 0.334 s). "Moved" rested on test 16's read, which set day 2 beside day 3 only, and the kickoff's fixed lead
  carried it. The finding now gives both ranges and the job medians, 0.137 to 0.248 s, and says that the ranges overlap
  and that no rule on the record tests a change; the job-median table stays and "near 0.2 s" goes. The switching-time
  clause is deleted from the changelog's lead, an amendment of the kickoff's fixed text by this ruling, from the
  README's opening and from its eleventh row.
- Q2, the README's limits line stays and names the model's records as those "of tests 10 to 15 and of test 11's third
  day", since test 16 is a read of day 3, not a separate record. The opening of Sandhi's folder README, which said
  "tests 10 to 16", is corrected the same way.
- Q5, the plan words in test 17's record stay as its hand-back made them: the published rule carries "pay-as-you-go",
  "open plan" is in five earlier records, and none is an identifier.
- Q14, day 3's record names its report under `meta.not_copied` by SHA-256, as tests 16 and 17's do, with
  `numbers-t11-day3.json`, so that the list names every hand-back file the record does not carry (`48cbc3a`). Day 2's
  record, released in 0.9.0 and signed, stays as released.

The tests check each new sentence against the records, and that the old wording is gone.

**Ruling R2 (20 October 2026, approved by the author in chat: "Give me a prompt to update the PR as recommended"),**
after a review of pull request 70 at `8d11bd5`. The rulings of R1 stand.
- The desk runner's session variable. Three lines of version 4.1's run log carried the name of the variable that holds
  the desk runner's session identifier, a name that identifies its service. Each is written "[the desk runner's session
  variable]", and nothing else in the log changed. The folder's README lists the replacement, and its table gives the
  log's SHA-256 as published, `9e3680c2…a0c9` in place of `c70740d2…517d`, beside the delivered one; `data/SHA256SUMS`
  is rewritten. The two checks in `tests/test_sandhi.py` that refuse the service's names in Sandhi's files refuse this
  one too, in the same scope.
- Round 5c's untraced gap. The report, published as handed back, calls the held-out gaps a fact not traced; the folder's
  README traces them in its third sentence. The README now says so, in the ruling's sentence, directly after that
  paragraph, and a test checks it there. The report is not edited.

**Ruling R3 (20 October 2026, approved by the author in chat: "Approved"),** after an independent review of pull request
70 at `8d11bd5`. The rulings of R1 and R2 stand. The author amended two of its items the same day, in chat, after the
runner's recount found their numbers did not hold as written: items 6 and 9.
- Item 1, the command sessions' handles. Version 4.1's run log carried, on 14 lines, the handles of the command sessions
  its polling calls read: six five-digit values, 30 occurrences in three forms. Each is written "[a command session]",
  and nothing else in the log changed. The folder's README lists the replacement, and its table gives the log's SHA-256
  as published, `d0f1f54c…aee7` in place of `9e3680c2…a0c9`. `tests/test_sandhi.py` refuses a handle in any of those
  forms, with a negative control.
- Item 2, "the duty held". A NO CHANGE fails to detect a change at a boundary; it is not a test of constancy. The
  README's second sentence and the changelog's lead, the kickoff's fixed text amended by this ruling, say that every
  boundary read NO CHANGE, which does not show the duties equal; finding 30's limits bullet says the duty measurements
  and boundary tests are the record. No other "held" or "hold" in the new text is said of the duty.
- Item 3. Finding 30's opening scopes finding 29's boundaries to the monitor boundaries that could be read, all
  seventeen NO CHANGE (nine on ibm_kingston, eight on ibm_fez), the eleven others NOT READ, with test 7's shuffled job
  read beside them at a borrowed correlation time. Amended by R5, item 1: R3 had ruled "every weight boundary of the
  monitor jobs on the record, 17 of 17", which lost the word "read".
- Item 4. The scorecard tests recount version 4.1's scorecard on test 17's long job from its published files by the
  scorer's own definitions (the intervals, each bet's miss, each family's cutoff, and the likelihood probability, 62 of
  100), assert the stored summaries against the recount, and fail on an in-memory copy with one duty observation moved
  outside its interval. No published file changed.
- Item 5. Round 5c's README says that the report's sentence on the simulated data being the same rests on S's χ² over
  the fitted waits, while the held-out counts differ at the two points the README explains.
- Item 6, as amended. On the weight's branch the per-shot duty agrees with the monitor's weight by less than 0.012 on
  finding 29's twelve spans of 143 and by less than 0.015 on seventeen of finding 30's eighteen (largest 0.0112 and
  0.0141); A1's last span, which the per-shot read places on the other branch, is given both ways, 0.066 from the duty
  on that branch and 0.014 from the raw duty. The ruling's sentence had read 0.014 over all eighteen on the weight's
  branch, which holds only on the raw duty. Amended by R5, item 3: R3 had ruled "within 0.011" and "within 0.014",
  rounded maxima stated as bounds, false by a few ten-thousandths.
- Item 9, as amended. The method and `time_average_sd`'s docstring name the long-duration form and the exact variance,
  and bound the exact sd's shortfall at less than 2.6 percent on finding 29's spans (2.53, at test 14's antiphase wait)
  and less than 1.6 percent on finding 30's (1.51). The ruling had said at most 1.5 percent on both. No code changed.
- Item 10. Test 17's beside paragraph adds A2's first span, the run's lowest duty, at both thresholds, 0.142 and 0.446.
- Item 8 is a check for release step 4: before the version-DOI pull request, all four named assets on the 0.10.0 release
  with the digests their folders' READMEs give. Not taken: an equivalence margin for the duty, and count-vector digests
  for round 5c.

**Ruling R4 (20 October 2026, approved by the author in chat: "Looks good"; item 7's wording confirmed by the author,
three of its clauses amended after the runner's check).** A first reader from outside the field installed Manacitra,
reproduced the results and ran the examples, and sent notes, which the author relayed: the instructions for reproducing
the results were clear; the quick start's pick and the text's kept share looked like two different functions; several
words were unfamiliar; the documentation was a lot to take in at once; it was not clear which numbers to check after a
run; and the tests took about 10 minutes. The reader added that they are not in the field and may not be the audience.
- Items 1 and 4. The quick start picks with `pick_by_kept_share`, `manacitra pick`'s default since Amendment A15, rather
  than `pick_pairs`, Kickoff 33's highest-first rule, and prints the four statistics the map rule tests, each with its
  threshold, and the over-rotation the simulator planted on each of the 27 pairs beside the kept share it measured, with
  their correlation, r = −0.89. Its output is in the README as it printed, and a test runs the README's block and
  compares.
- Items 2 and 3. A glossary, "Words used here", takes each of its twelve entries from the page it links to, and no two
  pages define one differently; each page in `docs/` opens with what it holds, whom it is for and what to read first;
  the README gives a reading order.
- Item 5. The reproduction subset took about 6 minutes and the full suite about 14 minutes, once each in a clean clone
  on one laptop with 10 cores; the README and `docs/install.md` give both, the fast command first, with the reader's
  figure beside them.
- Item 7. "Who it is for", with how Manacitra and Sandhi relate, in the wording the author confirmed. The author amended
  three of its clauses after the runner found them false or too broad as written: test 8's rule was posted after its
  run; the timings are numbers no test can check against the published files, so the claim covers every number the runs
  measured; and Sandhi is a two-state model since version 4, version 3 having been set down for not describing the
  record. The README's and `docs/index.md`'s own statements of what the tests check are scoped the same way.
- Not taken: a change to make the command line print more, which would be new package behaviour and can be proposed for
  0.11.0, and shortening the long pages, whose length is the record.

**Ruling R5 (20 October 2026, approved by the author in chat: "approved"),** after a second independent review from a
separate service (not an empty context) of `051e43d`. The rulings of R1 to R4 stand. The author gave the wording for two
parts after the runner's check: the method page's header and three entries of the glossary.
- Item 1. Finding 30's opening counts finding 29's monitor boundaries as test 15's record holds them: of 28, the
  seventeen that could be read returned NO CHANGE, nine on ibm_kingston and eight on ibm_fez, and the eleven others, on
  ibm_kingston, were NOT READ, each with a span not read SHARED. R3 had written "17 of 17", losing the word "read"; its
  entry above carries a note. A test counts the rows.
- Item 2. The headers of `docs/index.md` and `docs/method.md` no longer say the long version holds every rule and
  threshold: it holds the three map rules with their thresholds, and each later test's rule is in its rule file, named
  in its row of the kickoffs, in the author's wording, since the findings name rule files only as paths and tests 12 to
  14's not at all. A line under `docs/index.md`'s section 3 says where the later per-shot words are defined, each
  checked in its rule file.
- Item 3. The two estimators' agreement is stated as bounds that hold: less than 0.012 on finding 29's twelve spans and
  less than 0.015 on seventeen of finding 30's eighteen, the largest 0.011194 and 0.014059. R3 had written "within
  0.011" and "within 0.014", rounded maxima stated as bounds; its entry above carries a note. The A1 exception stands as
  it was.
- Item 4. The glossary gains P(11), quadrature, monitor, antiphase and shot index, each from its page, the shot index
  keeping the returned-order condition; and a shot, P(1) and H, which no page defines, in the author's wording, without
  a link.
- Item 5. Until the release, the four 0.10.0 assets are written as to be attached to the 0.10.0 release, in the nine
  places a search of the tree found: Sandhi's README, round 5c's README, `data/README.md` and the changelog twice each,
  and a test's docstring. At release step 4, after the check that the four are on the release with the digests their
  READMEs give, the version-DOI pull request returns them to the present tense.
- The reviewer stated that its session was not empty-context, as the first review's had not been; the record calls it an
  independent review from a separate service, not from an empty context.

## 50. Release v0.10.0 (20 October 2026)

**What it carries.** Amendment A28 (pull request 70), section 49: finding 30, "The duty across spans, jobs and days, and
the desk model's scored bets", on test 11's third day and tests 16 and 17; the records of those tests; the per-shot read
in `manacitra.wait`; the desk model Sandhi's versions 4 and 4.1; and round 5c of the desk power check; under rulings R1
to R5, R3 and R5 answering independent reviews and R4 a first reader's notes, and two readability edits after them at
the author's request, which the next ruling records. Pull request 70 was merged as `d649477` with a merge commit, on the
author's go ("merge it") after every check had passed on its head, `dd6cd4d`. Its new and changed data files were signed
on `main` in the bundle commit `0eb3465`, which changes bundles only (74 new, 3 signed again).

**The tree check on `0eb3465`,** by the author's next go:
- All 456 files in `data/` have a bundle, and all 456 verified offline against `…/sign.yml@refs/heads/main`, each once.
- The negative control, `data/ibm_fez/t17-long-monitor.json`, new in A28, against `@refs/tags/v0.9.0`, fails as it
  should (exit status 1), its certificate naming `…/sign.yml@refs/heads/main`.
- The tool was `sigstore` 4.5.0, installed by the author's standing leave (A20, C2) in a throwaway environment outside
  the repository, with the same wheel as 0.9.0's checks, and deleted afterwards.
- The git identity scan is clean (207 reachable commits).
- The sign-off check over `f88ee7b..0eb3465` flags only GitHub's merge commit `d649477`, as at 0.8.0 and 0.9.0; the
  bot's bundle commit is exempt, and every contributor commit is signed off.

**The version, by the author's choice of 0.10.0** (19 October, in the kickoff of A28), and the goes for the merge, the
tree check and this pull request, given in chat:
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2026-10-20) and
  the README's citation. The changelog heading `## 0.10.0 (unreleased)` becomes `## 0.10.0 (20 October 2026)`, and the
  README's "To be released as 0.10.0." becomes "Released as 0.10.0 on 20 October 2026.". The date is the UTC date, as
  every date of a run and a record here is.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`,
  which accept a two-digit minor number as they stand: they escape the version string, and the latest version DOI is the
  one with the largest numbers, compared as integers. The README's sentence is checked by
  `test_the_readme_opens_with_the_latest_findings` and the changelog heading by `test_the_changelog_0_10_0`, and "To be
  released as 0.10.0" joins the retired phrases.
- **The package.** Since 0.9.0, `src/` changes only in `manacitra.wait` and in the version line. `manacitra.wait` gains
  six public functions (`sweep_series`, `sharing_ratio`, `two_state_reading`, `time_average_sd`, `boundary_ratio` and
  `sweep_autocorrelation`) and three constants (`SWEEP_PERCENTILES`, `SWEEP_MAX_LAG`, `SWEEP_LAG_CEILING`). The build
  takes the package from `src/` with one data file, `pinned_circuits.json`, and has no manifest, so `data/` is not built
  into either package. The workflow's `build-release` job builds them from the tag as `manacitra-0.10.0`, and the
  release step checks the built packages for it.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.9.0's DOI until Zenodo has minted v0.10.0's
(release step 5).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file.

**The release assets.** Four files, as their folders' READMEs list them with their sizes and SHA-256: Sandhi version 4's
fits (`v4/fits-model-01-v4.json`) and its checks, as the copy whose one local path is written "[local path]"
(`v4/checks-model-01-v4.json`), version 4.1's fits (`v4.1/fits-model-01-v4.1.json`), and round 5c's results
(`results-t7v51-round5c.jsonl`). They are attached at the release step, each checked from a fresh download against the
SHA-256 its README gives. Until then the tree writes them as to be attached to the 0.10.0 release (R5, item 5); the
version-DOI pull request returns those sentences to the present tense once the check has passed. The workflow's
`build-release` job signs the packages it builds and their `SHA256SUMS`; it does not build these files.

**The release path,** the rest of kickoff section 8, each step on the author's go:
3. the merge of this pull request with a merge commit, then signing on `main`; the tree check against
   `…/sign.yml@refs/heads/main` and the git identity scan; then the annotated tag, `git tag -a v0.10.0 -m "Manacitra
   0.10.0"`, on the bundle commit if there is one, otherwise on the merge commit;
4. the release, with the changelog's entry as its notes and the four assets attached; its signed assets checked from a
   fresh download against `@refs/tags/v0.10.0`, with the negative control against `@refs/tags/v0.9.0`, and the four
   assets against their SHA-256;
5. the version DOI, once Zenodo has minted it (`docs/v0.10.0-doi`), with the four assets' sentences returned to the
   present tense; if the Zenodo webhook times out, the author redelivers it.

The merge, the tag, the release and its verification, and the DOI are recorded here as each step is taken. The hand-back
is `release-0.10.0-report.md`.

**The release (20 October 2026), each step by the author's go given in chat on 20 October (UTC).**
- **The merge of the amendment.** Pull request 70 (A28) was marked ready and merged as `d649477` with a merge commit, at
  18:50:45 UTC, after every check had passed on its head, `dd6cd4d`. Signing on `main` wrote the bundles of its new and
  changed data files in `0eb3465`, and the tree check on it is above.
- **The merge of the release.** Pull request 72 (this release) was merged as `dd9727a` with a merge commit, at 21:46:05
  UTC, after every check had passed on its head, `2ff2232`. No signed file changed, and the signing run on `dd9727a`
  committed nothing, so the tag is on the merge commit.
- **The tree check, before tagging,** at 23:17:27 to 23:17:29 UTC, on `dd9727a`: all 456 files in `data/` have a bundle,
  and all 456 gave OK offline against `…/sign.yml@refs/heads/main`; `data/` is unchanged since `0eb3465`. The negative
  control: `data/ibm_fez/t16-day3-per-shot-read.json` against `…/sign.yml@refs/tags/v0.9.0` fails (exit status 1). The
  git identity scan was clean (209 reachable commits). The DCO check over `0eb3465..dd9727a` names GitHub's merge commit
  `dd9727a`, which has no Signed-off-by line, as at 0.8.0 and 0.9.0; every contributor commit is signed off.
- **The tool.** `sigstore` 4.5.0 (wheel `f045b207…`), with Python 3.14.8 and pip 26.2.1 on macOS (arm64), installed by
  the author's standing leave (A20, C2) into a throwaway environment outside the repository: its 31 wheels downloaded
  first, then installed from that folder alone, `pip check` clean, no credentials. A fresh environment served each tree
  check and the release's verification, and each was deleted afterwards.
- **The tag and the release.** `v0.10.0` is annotated and unsigned, as every earlier tag (tag object `7e93974`, message
  "Manacitra 0.10.0"), on `dd9727a`, at 23:17 UTC. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.10.0>, published at 23:39:50 UTC, with the changelog's 0.10.0
  entry as its notes and the four assets attached. Before they were attached, each was staged again from its source, the
  checks copy rebuilt by the staging rule with its one local path written "[local path]"; each one's size and SHA-256
  were checked against its folder's README at the tag, and the identifier scan was clean on all four.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, GitHub's two source archives and the four assets, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 23:42:02 to 23:42:04 UTC, each file checked one at a time: all nine gave OK
  offline against `…/sign.yml@refs/tags/v0.10.0`, the wheel (158,205 bytes), the sdist (367,140 bytes), `SHA256SUMS`,
  the four assets and GitHub's two source archives; `SHA256SUMS` matches both packages, and each asset's SHA-256 is its
  README's. The negative control: the wheel against `…@refs/tags/v0.9.0` fails (exit status 1). The wheel carries
  version 0.10.0, and neither package contains `data/` (27 and 72 entries).
- **Zenodo.** GitHub's release events reached Zenodo: `created` (at 23:39:46 UTC) and `released` were answered with HTTP
  202, and `published` with HTTP 500 (at 0.9.0, 409); the edits that followed, as signing attached the bundles, with 202
  but one with 403. Zenodo archived v0.10.0 with its own DOI, `10.5281/zenodo.23519346` (record created 23:40:07 UTC,
  linked to the `v0.10.0` tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it. Zenodo dates
  the record 2026-10-21; the release's UTC date, and the date this repository gives it, is 20 October 2026.
- **Step 5.** The README's version-DOI parenthetical names v0.10.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line. The nine
  sentences that wrote the four assets as to be attached to the 0.10.0 release (Sandhi's and round 5c's READMEs,
  `data/README.md` and the changelog's 0.10.0 entry twice each, and a test's docstring) are in the present tense again,
  as ruling R5, item 5, set, and `data/SHA256SUMS` is regenerated.

## 51. Amendment A29: findings 31 to 33, qubit 143 a month on, and release 0.11.0 (18 November 2026)

**Why.** By the author's approval of A29 on 18 November 2026 (UTC), in chat ("I approve the draft and go with your
recommendations."), and the author's ruling in chat that day: "Release 0.11.0 and close corresponding issues." The
amendment executes the rulings recorded in the hand-backs (test 18's six, test 19's five, test 20's four and test 21's
four, the fourth given after its hand-back) and states IBM Quantum Support's reproduction in the words the kickoff
fixes, under the permission IBM gave on 14 November 2026. The release and the issue steps each wait for their own go.

**Order.** A new branch, `findings/t20-a-month-on`, from `5a64434` (the bundles for 0.10.0's version-DOI merge),
worked in a git worktree of its own. No hardware, no provider job, and no contact with anyone. One commit per step: the
data and rules, the findings and the pages beside them, the probes, the changelog.

**Sources.** The four rules (`t18-rule.md`, `t19-rule.md`, `t20-rule.md`, `t21-rule.md`), each checked against its
`.sha256` sidecar and against the public issue that carries it (issues 71, 77, 78 and 79); the hand-backs of tests 18
to 21, every file checked against its folder's `SHA256SUMS` before anything was taken from it; the SHA-256 of
`scorecard-t18.json` as the scorer wrote it against the comment posted on issue 71 before test 20's go. Nothing whose
name contains "SEALED", "mantri-read", "mantri-check", "expectations", "sandhi-v5" or "scorecard-and" was read.

**The data.**
- `ibm_fez/t18-two-monitors.json`, `t19-readout-date1.json` and `t20-fifth-date.json`, and
  `ibm_kingston/t21-two-qubits.json`: one record per test, in A28's layout. The per-shot arrays are named by their
  SHA-256 and not published. Left out of the records: the snapshots' names, the private input and output folders that
  the stamp walks named, and the instance's label, already a placeholder in the hand-backs. Local paths that a script
  wrote into a copied record are written "[local path]", each listed in the record's `meta.local_paths_replaced`.
- The four rules byte for byte; each test's hash check, rulings and desk checks beside its record, the logs renamed
  `.log.txt`; test 19's withdrawn go of 15 November, `withdrawn-go-t19-20261115.md`.
- `desk/sandhi/v4.1/scorecard-t18.json` and `scorecard-t20.json`, with their calibration files, the local paths the
  scorer wrote written "[local path]", each replacement and both SHA-256 values listed in the folder's README.
- `tools/scan_patterns.py` allows test 21's bootstrap seed list, whose third seed is twelve digits, only inside that list.

**The recompute.** `tests/_reproduce.py` gains four cases, each against its record:
- "Test 18, the per-shot read and the middle test": 316 fields, by `monitor_per_shot_read` on the archived reads, with
  the middle test's contrasts, Z and word.
- "Test 19, date 1 of the readout series": 1,413 fields, every qubit's P(1|0), P(0|1), e, se, d and class from the
  counts and the published table saved before the job, by `t19_classes`.
- "Test 20, qubit 143 on a fifth date": 4,167 fields, job 1 by `t11_job1` with the run's seeds and the monitors as test
  18's. Under A25's rule for test 7, job 1 was recomputed under 40 other seeds of its random streams: 40 fields that
  moved, each by less than 10⁻³, are compared at 10⁻³, and the fields that moved more are excluded with their movement.
- "Test 21, job 1 on qubits 11 and 95": 173 fields, by `t21_job1` with the run's seeds; on the same rule, 15 fields that
  moved are compared at 10⁻³.
The field inventory lists 55 new fields compared at 10⁻³ and every other field of the four records, compared or
excluded with its reason.

**The text.** Findings 31 to 33 in `docs/findings.md`, with their table rows; IBM's reproduction as a dated note after
finding 31, in the kickoff's words; four new bullets in what has not been shown and three edits to it, each listed
before and after in the review packet. The README's opening, "Latest findings: qubit 143 a month on", its three thread
rows, the count of thirty three, one line under its limits and IBM's reproduction once, in the same words;
`docs/reproduce.md`, the records' pointers, the commits that built and read them and the scorer's two command lines;
`docs/kickoffs.md`, four rows; `docs/index.md`, one row and the count of diagrams. Two figures, made from the data by
`docs/make_diagrams.py`: 143's split by date, each scan with its interval, and the duty by span of test 20's monitors
with their errors. Two clock times of the drafts were corrected to the minute convention from the execution records
(test 20's job 1, 00:32 to 00:34 UTC; test 21's jobs, 03:41 to 03:56 UTC), test 19's submission is given to the minute,
and qubit 95's readout error in test 21's job 3, exactly 27 in 7,200, is quoted as 0.00375 rather than rounded at a half.

**The probes.** The author named the folder of the probes' hand-backs in chat, as the runner prompt asked; its name is
in no file. Each hand-back was checked against its `SHA256SUMS`, probe 03's attempt 1 against its own as well, and each
rule against its `rule.sha256` and the hash in its issue (74, 75 and 76): all matched. Probe 01's `go.log` quotes the
author's rulings that allowed its second and third starts, and its report describes all three, so its two earlier
attempts are published, as the author's instruction for probe 01 asked; probe 03 carries both its attempts and the
ruling that allowed the second. By ruling R1 the three rules are published byte for byte with their dollar caps, and in
every other file each dollar figure is written "[cost]" (173 replacements); the path of the hand-back folder, which four
scripts named, is written "[the hand-back folder]". Probe 03's final search kept six matched lines of attempt 1's
scripts, logged by line and reason with each line's hash; read together with the scripts, those would let a reader infer
one of the account's figures, so the runner asked, and by the author's answers of 18 November the six rows' line and
reason in both redaction logs, and the reason and the six entries' line and hash in both copies of `explain_kept.py`,
are written "[withheld]" (50 values); the scripts holding the lines and `go.log` are as handed back. The folder's README
lists the 52 changed files with both SHA-256 values; every other file is byte for byte as handed back. The identifier
scan allows six exact strings for these files: the device's ARN, which carries no account number; each task's results
directory, named by its task ID; the probes' issue references; and three ways the scripts and logs write the start of an
ARN without an account number. The probes' JSON files are not run records, and their programs belong to no run record:
`tests/test_data_meta.py`, `tests/test_readme_numbers.py`, `tests/test_program_catalogue.py`,
`tests/test_field_inventory.py` and `tools/program_catalogue.py` leave the folder out, and `PROGRAMS.md` says so.
`tests/test_probes.py` checks the rules, the sums, both digests of each changed file, that no dollar figure is left
outside the rules, and the withheld cells.

**The changelog.** `## 0.11.0 (unreleased)`, with the kickoff's lead verbatim and the entry for A29;
`tests/test_readme_numbers.py` checks the lead.

**Checks.** The full suite and ruff; the identifier scan over the tree, the staged files and the git history, with the
vocabulary list; the DCO check; `tools/sha256sums.py --check`; every copied file scanned before it was copied; every
added line checked for dashes and the kickoff's words to avoid.

## 52. Release v0.11.0 (20 November 2026)

**What it carries.** Amendment A29 (pull request 80), section 51: findings 31 to 33, on tests 18 to 21; the records of
those tests; the desk model Sandhi's two D1 scorecards; the three probes of a second provider's route, published as
records; and IBM Quantum Support's reproduction, in the words the kickoff fixes. Pull request 80 was marked ready and
merged as `4cdd3de` with a merge commit, at 19:27:05 UTC on 18 November, on the author's go ("Merge only, after CI")
after every check had passed on its head, `141b11b`. The `ci` run on `4cdd3de` passed.

**Signing on `main` did not run.** The signing run on `4cdd3de` (at 19:27:09 UTC) ended with GitHub's status
`startup_failure` and no job, so no bundle was written. At `4cdd3de`, 662 files in `data/` are signed targets: 456 have
a bundle, and 206, all new in A29, have none. Four files A29 changed (`data/PROGRAMS.md`, `data/README.md`,
`data/SHA256SUMS` and `data/desk/sandhi/README.md`) still carry the bundles of their versions before A29, which do not
match them. The repository's list of allowed actions, read on 19 November (UTC), allows GitHub's own actions and one
other pattern; the signing step of `sign.yml` uses `sigstore/gh-action-sigstore-python`, which is not on it. The last
signing run that passed, on `4f62f76` (21 October), ran the same `sign.yml`. The failed run gives no message through
GitHub's API, so it does not show whether the list is why it did not start.

**What waits for signing, and how it is done.** The tree check (`docs/index.md` section 9, step 2) needs every signed
file to carry a bundle that matches it, so it waits for signing on `main`, and the tag waits for the tree check.
`tools/sign_targets.py` signs a file that has no bundle, or that the push changed; a signing run on a later push would
sign the 206 files with no bundle but not the four changed ones. On 19 November the author added the signing action and
the one it calls to attach release bundles, `softprops/action-gh-release`, each pinned to the commit the workflow uses,
to the list of allowed actions, which is set above the repository. GitHub then refused to re-run the signing run on
`4cdd3de` ("This workflow run cannot be retried"), the run having never started. By the author's choice that day, this
pull request deletes the four bundles that no longer match (`data/PROGRAMS.md.sigstore.json`,
`data/README.md.sigstore.json`, `data/SHA256SUMS.sigstore.json` and `data/desk/sandhi/README.md.sigstore.json`), so that
all 210 files have no bundle and the signing run on this pull request's merge commit signs them, in one bundle commit.
Between the merge and that commit, the four files have no bundle.

**The version, 0.11.0, as the kickoff of A29 names it,** and the author's go for this pull request, given in chat:
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2026-11-19) and
  the README's citation. The changelog heading `## 0.11.0 (unreleased)` becomes `## 0.11.0 (19 November 2026)`, and the
  README's "To be released as 0.11.0." becomes "Released as 0.11.0 on 19 November 2026.". The date is the UTC date of
  this pull request, as every date of a run and a record here is the UTC date; if the release is published on a later
  UTC date, the date is changed before the tag. It was (below).
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`,
  as they stand. The README's sentence is checked by `test_the_readme_opens_with_the_latest_findings` and the changelog
  heading by `test_the_changelog_0_11_0`, and "To be released as 0.11.0" joins the retired phrases.
- **The package.** Since 0.10.0, `src/` changes only in the version line (kickoff rule 5). The build takes the package
  from `src/` with one data file, `pinned_circuits.json`, and has no manifest, so `data/` is not built into either
  package. The workflow's `build-release` job builds them from the tag as `manacitra-0.11.0`, and the release step
  checks the built packages for it.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.10.0's DOI until Zenodo has minted v0.11.0's
(release step 5).

**Signing.** Only the files in `data/` and `*.commit.json` are signed. This release pull request changes no signed file;
it deletes four bundles, as above, and changes no other bundle.

**The release assets.** None but what the workflow's `build-release` job builds and `sign-release` signs: the sdist, the
wheel and their `SHA256SUMS`. A29 names no file to attach.

**The merge, signing on `main`, and the date.** Pull request 81 merged as `a145779` with a merge commit, at 01:26:50 UTC
on 20 November, on the author's go ("Merge after CI") after every check had passed on its head, `d548306`. The signing
run on `a145779` passed and pushed the bundle commit `79ef276`, which adds 210 bundles and changes nothing else; at
`79ef276` every one of the 662 signed targets carries a bundle. The merge fell on 20 November (UTC), a day after the
date pull request 81 set. By the author's choice, the pull request from `release/v0.11.0-date` changes the date to 20
November in the changelog heading, `CITATION.cff`'s `date-released`, the README's sentence, this section's heading and
the tests that check them, and "Released as 0.11.0 on 19 November 2026" joins the retired phrases. That pull request
changes no signed file, so its merge has no bundle commit, and the tag goes on its merge commit.

**The probe test and the bundles.** The full suite, run on the date change from `79ef276`, failed three tests,
`test_every_file_is_as_handed_back_or_listed_as_changed` for each probe: the bundle commit put a bundle beside every
probe file, and the test, written in A29 before any probe file was signed, counted each bundle as a file its folder's
`SHA256SUMS` does not list. The `ci` workflow does not run on the signing workflow's push, so no run showed it. By the
author's choice, the same pull request makes the test leave out bundles with `archive.is_bundle`, as the tests of
Sandhi's run and of the grid's run record already do. The test changes; no probe file and no `SHA256SUMS` changes.

**The release path,** the rest of kickoff section 8, each step on the author's go:
3. the merge of this pull request with a merge commit, then signing on `main`, which signs A29's 210 files (above); the
   tree check against `…/sign.yml@refs/heads/main` and the git identity scan; then the annotated tag, `git tag -a
   v0.11.0 -m "Manacitra 0.11.0"`, on the merge commit of `release/v0.11.0-date` (above);
4. the release, with the changelog's entry as its notes and the assets attached; its signed assets checked from a fresh
   download against `@refs/tags/v0.11.0`, with the negative control against `@refs/tags/v0.10.0`;
5. the version DOI, once Zenodo has minted it (`docs/v0.11.0-doi`); if the Zenodo webhook times out, the author
   redelivers it.

Section 9's issue steps follow the release's check from a fresh download, on their own go. The merge, the tag, the
release and its check, and the DOI are recorded here as each step is taken. The hand-back is `release-0.11.0-report.md`.

**The release, each step by the author's go given in chat.**
- **The merge of the release and its date.** Pull request 81 was merged as `a145779`, and its signing run wrote the
  bundle commit `79ef276` (above). Pull request 82, from `release/v0.11.0-date`, was merged as `938cb4a` with a merge
  commit, at 03:58:42 UTC on 20 November, on the author's go ("Merge after CI") after every check had passed on its
  head, `9e1f833`. No signed file changed, and the signing run on `938cb4a` committed nothing, so the tag is on the
  merge commit.
- **The tree check, before tagging,** at 17:54:33 to 17:54:35 UTC on 20 November, on `938cb4a`: all 662 files in `data/`
  have a bundle, and all 662 gave OK offline against `…/sign.yml@refs/heads/main`, each once. The negative control:
  `data/ibm_fez/t18-two-monitors.json`, new in A29, against `…/sign.yml@refs/tags/v0.10.0` fails (exit status 1), its
  certificate naming `…/sign.yml@refs/heads/main`. The git identity scan was clean (227 reachable commits). The DCO
  check over `4cdd3de..938cb4a` names GitHub's merge commits `a145779` and `938cb4a`, which have no Signed-off-by line,
  as at earlier releases; the bot's bundle commit is exempt, and every contributor commit is signed off.
- **The tool.** `sigstore` 4.5.0 (wheel `f045b207…`), with Python 3.14.8 and pip 26.2.1 on macOS (arm64), installed by
  the author's standing leave (A20, C2) into a throwaway environment outside the repository: its 31 wheels downloaded
  first, then installed from that folder alone, `pip check` clean, no credentials. A fresh environment served the tree
  check and the release's check, and each was deleted afterwards.
- **The tag and the release.** `v0.11.0` is annotated and unsigned, as every earlier tag (tag object `23595de`, message
  "Manacitra 0.11.0"), on `938cb4a`, pushed at 17:56 UTC on 20 November. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.11.0>, published at 17:57:30 UTC, with the changelog's 0.11.0
  entry as its notes. No file was attached beyond what the workflow builds.
- **The release's signing run.** `gate`, `build-release` and `sign-release` passed. The release carries the sdist, the
  wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 03:52:24 to 03:52:25 UTC on 21 November, each file checked one at a time:
  all five gave OK offline against `…/sign.yml@refs/tags/v0.11.0`, the wheel (158,970 bytes), the sdist (388,854 bytes),
  `SHA256SUMS` and GitHub's two source archives; `SHA256SUMS` matches both packages. The negative control: the wheel
  against `…@refs/tags/v0.10.0` fails (exit status 1). The wheel carries version 0.11.0, and neither package contains
  `data/` (27 and 73 entries).
- **Zenodo.** GitHub's release events reached Zenodo: `released` was answered with HTTP 202, and `created` and
  `published` with HTTP 409; the 13 edits that followed, as signing attached the bundles, with 202. Zenodo archived
  v0.11.0 with its own DOI, `10.5281/zenodo.24404529` (record created 17:57:51 UTC, linked to the `v0.11.0` tree), under
  the concept DOI `10.5281/zenodo.23228518`, which now resolves to it. Zenodo dates the record 2026-11-20, the date this
  repository gives the release.
- **The issues (section 9 of the kickoff),** at 00:51:39 to 00:52:03 UTC on 24 November, after the release's check from
  a fresh download. Each issue was read first and is what the kickoff's table says, and every SHA-256 posted in them is
  that of a file in the `v0.11.0` tree. Issue 71's comment of 15 November also posted the SHA-256 of
  `scorecard-t18.json` as delivered, which Sandhi's README gives beside the published one, and of `report-t18.md`, which
  `data/ibm_fez/hash-check-t20.md` records. Issues 68, 71, 74, 75, 76, 78 and 79 are closed, each with the kickoff's one
  comment and no other text. Issue 77 stays open, with the kickoff's one comment: the series is open until 30 November
  2026 (UTC).
- **Step 5.** The README's version-DOI parenthetical names v0.11.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.

## 53. Amendment A30: finding 34, the desk model's version 5 scored once, and release 0.12.0 (17 December 2026)

**Why.** By the author's approval of A30 on 17 December 2026 (UTC), in chat ("I agree with the rulings."), the
amendment publishes test 22's record, under the rule posted in issue 85, and Sandhi version 5's bets, scorer and
simulation, fixed by digest in issue 84 before that rule was written; adds finding 34; places a dated note after finding
27 and one after finding 32; and prepares release 0.12.0. The release and the issue steps each wait for their own go.

**Order.** A new branch, `findings/t22-version-5-scored-once`, from `main` at `2a4929f` (after the tag `v0.11.0`). No
hardware, no provider job, and no contact with anyone. One commit per step: the data and the rule, the tests that
recompute and check them, the findings and the pages beside them, the changelog.

**Sources.** The rule, `t22-rule.md`, checked against its `.sha256` sidecar and against issue 85; the hand-back of test
22, every one of its 67 files checked against its `SHA256SUMS` before anything was taken from it; version 5's four
files against issue 84 and their own `sandhi-v5-SHA256SUMS`; test 19's hand-back only to confirm that one date ran;
Kickoff 62's survey record for finding 27's note. Nothing whose name contains "SEALED", "mantri-read", "mantri-check",
"expectations" or "scorecard-and" was read, and the preprint the note cites was not read.

**The data.**
- `ibm_fez/t22-sixth-date.json`: one record, in A28's layout. The per-shot arrays are named by their SHA-256 and not
  published. Left out of the record: the snapshots' names, as the stamps' column. Each script is kept as verbatim
  lines, every top-level statement whole unless it reads the account, names or reads an instance, or locates the
  author's working folders; four scripts that read the instances' usage or name an instance, and the two earlier
  scripts left out at test 20 for their dollar figures, are named by SHA-256 and not copied.
- The rule byte for byte; the rulings, the report before the go and the format check beside it byte for byte; the hash
  check with one replacement, the login that posted issue 85 written "the author" on its line 7, both SHA-256 values in
  the record's `meta.replacements`.
- `desk/sandhi/v5/`: the bets, the scorer, the simulation and its output byte for byte, with `sandhi-v5-SHA256SUMS` and
  test 22's card as written, and a README. These four files are published as fixed: no scan, linter or test changed
  them, and `ruff` in CI does not read `data/`.
- `desk/sandhi/v4.1/scorecard-v41-t22.json`, with its calibration file, the eight local paths the scorer wrote written
  "[local path]", both SHA-256 values in the folder's README.

**The recompute.** `tests/_reproduce.py` gains one case, "Test 22, qubit 143's scan on its sixth date": 3,048 fields,
job 2 by test 7's analysis with the run's seeds (`t22_scan`). Its 38 fields that resample shots are compared at 10⁻³,
test 20's job 1's marks at job 2, less the two span readings test 22's record does not carry. Under A25's rule for
test 7, job 2 was recomputed under 40 other seeds of its five random streams, after CI on Linux returned another value
for one interval of the diagnostic model T: the 38 marked fields each moved by less than 10⁻⁴, and the 24 fields that
moved more, the diagnostic model T's fit and the bootstrap's intervals among them, are excluded with their movement, as
test 20's were. `tests/_reuse_runs.py`'s
`t22_scorer_inputs` writes back from the record the counts, fits and stamps files version 5's scorer read.
`tests/test_sandhi.py` checks version 5's four files against their digests, runs its worked cases (`--worked-cases`;
not `--grid`), checks the card's words and counts, recounts version 4.1's scorecard on test 22, and, with the per-shot
arrays in `MANACITRA_SHOTS`, reruns the scorer by the rule's command and compares the card.

**The text.** Finding 34 in `docs/findings.md`, with its table row; the dated notes after findings 27 and 32, in the
kickoff's words; two new bullets in what has not been shown and two edits to it, each listed before and after in the
review packet. The README's opening, "Latest findings: the desk model's version 5, scored once", its row, the count of
thirty four and one line under its limits; `docs/reproduce.md`, the record's pointer, the commits and both scorers'
command lines; `docs/kickoffs.md`, one row; `docs/index.md`, the words, one row and the count of diagrams. Two figures,
made from the data by `docs/make_diagrams.py`: 143's split on five dates, each scan with its interval, and the duty of
test 22's nine monitor spans as version 5's card reads them, finding 31's figures left as published.

**The changelog.** `## 0.12.0 (unreleased)`, with the kickoff's lead verbatim and the entry for A30;
`tests/test_readme_numbers.py` checks the lead.

**Checks.** The full suite and ruff; the identifier scan over the tree, the staged files and the git history, with the
vocabulary list; the DCO check; `tools/sha256sums.py --check`; every copied file scanned before it was copied; every
added line checked for dashes and the kickoff's words to avoid.

## 54. Amendment A31: finding 35, test 23, into release 0.12.0 (19 December 2026)

**Why.** By the author's approval of A31 on 17 December 2026 (UTC), in chat, the amendment publishes test 23's record,
under the rule and the analysis script fixed by digest in issue 86, adds finding 35 and puts it into release 0.12.0.
This section is written with the release pull request; A31's own pull request, 88, did not carry one.

**Sources.** The hand-back of test 23, every one of its 39 files checked against its `SHA256SUMS`; the rule and the
script against issue 86; the rehearsal's made-up job and its card against the rule's section 2. Nothing whose name
contains "SEALED", "mantri-read", "expectations" or "scorecard-and" was read, and the preprint the rule cites was not
read by the runner.

**The data.** `ibm_fez/t23-asymmetry-and-hadamard.json`, one record: the counts files, the cards, the published tables,
the stamps and the walk, the submission and fetch records, the decisions and the rehearsal's outputs; the raw results
are named by SHA-256 and not published. The rule, the script, the rulings, the report before the go and the desk check
with its output are beside it byte for byte, and the hash check with one replacement, in the record's
`meta.replacements`. The rehearsal is in `desk/t23/`, since every JSON file in `ibm_fez/` is read as a run's record.

**The recompute.** `tests/_reproduce.py` gains one case, 2,604 fields of the two cards, by the published script.
`tests/test_t23.py` runs the script as the rule gives it on both counts files and on the rehearsal's job, and compares
the cards, the versions aside. No field was excluded as seed-sensitive.

**The text.** Finding 35 with one figure; one sentence after finding 27's dated note; one bullet in what has not been
shown; the README's row and count; the changelog's entry and one sentence in 0.12.0's lead.

**After the review.** The author's review of `ac29d57` asked for two fixes, made in `f277563`. CI then failed on both
Python versions: a test's import of the published script wrote a bytecode cache under `data/`, one file more than
`data/SHA256SUMS` lists. `22f4130` imports it without writing bytecode, with a test. The runner's own machine turns
bytecode writing off, which is why its runs of the suite had passed.

## 55. Release v0.12.0 (22 December 2026)

**What it carries.** Amendments A30 (pull request 87, section 53) and A31 (pull request 88, section 54): findings 34
and 35, on tests 22 and 23, with their records and posted rules; the desk model Sandhi's version 5, with its card on
test 22; version 4.1's scorecard on the same test; and the dated notes after findings 27 and 32. Pull request 87 merged
as `a8163ad` at 01:26:53 UTC on 18 December, and pull request 88 as `0d77d20` at 02:40:57 UTC on 19 December, on the
author's go ("Merge A31"), each with a merge commit and after every check had passed on its head.

**Signing on `main`** ran after each merge and passed: bundle commits `ad4f4bd`, for A30, and `90565b9`, for A31. At
`90565b9` every one of the 689 signed targets in `data/` carries a bundle, and no bundle is without its file.

**The version, 0.12.0, as the kickoff of A30 names it,** and the author's go for this pull request, given in chat on 19
December ("go"):
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2026-12-19) and
  the README's citation. The changelog heading `## 0.12.0 (unreleased)` becomes `## 0.12.0 (19 December 2026)`, and the
  README's "To be released as 0.12.0." becomes "Released as 0.12.0 on 19 December 2026.". The date is the UTC date of
  this pull request; if the release is published on a later UTC date, the date is changed before the tag. It was
  (below).
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`,
  as they stand. The README's sentence is checked by `test_the_readme_opens_with_the_latest_findings` and the changelog
  heading by `test_the_changelog_0_12_0`, and "To be released as 0.12.0" joins the retired phrases.
- **The package.** Since 0.11.0, `src/` changes only in the version line. The workflow's `build-release` job builds the
  packages from the tag as `manacitra-0.12.0`.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.11.0's DOI until Zenodo has minted v0.12.0's.

**Signing.** This pull request changes no signed file and no bundle, so its merge has no bundle commit, and the tag goes
on its merge commit.

**The release assets.** None but what the workflow's `build-release` job builds and `sign-release` signs: the sdist, the
wheel and their `SHA256SUMS`. A30 and A31 name no other file to attach.

**The release path,** the rest of A30's kickoff section 8, each step on the author's go:
3. the merge of this pull request with a merge commit; the tree check against `…/sign.yml@refs/heads/main` and the git
   identity scan; then the annotated tag, `git tag -a v0.12.0 -m "Manacitra 0.12.0"`, on the merge commit;
4. the release, with the changelog's entry as its notes; its signed assets checked from a fresh download against
   `@refs/tags/v0.12.0`, with the negative control against `@refs/tags/v0.11.0`;
5. the version DOI, once Zenodo has minted it (`docs/v0.12.0-doi`); if the Zenodo webhook times out, the author
   redelivers it.

The issue steps, for issues 84, 85, 77 and 86, follow the release's check from a fresh download, on their own go. The
merge, the tag, the release and its check, and the DOI are recorded here as each step is taken. The hand-back is
`release-0.12.0-report.md`.

**The merge, the tree check and the first tag.** Pull request 89 merged as `6ca0766` with a merge commit, at 11:35:51
UTC on 19 December, on the author's go ("yes") after every check had passed on its head, `f918f13`. No signed file
changed, and the signing run on `6ca0766` committed nothing. The tree check, at 11:37:35 to 11:37:37 UTC on 19 December,
on a fresh clone of `6ca0766`: all 689 signed files in `data/` have a bundle, and all 689 gave OK offline against
`…/sign.yml@refs/heads/main`, each once. The negative control: `data/ibm_fez/t23-asymmetry-and-hadamard.json`, new in
A31, against `…/sign.yml@refs/tags/v0.11.0` fails (exit status 1). The git identity scan was clean (246 reachable
commits). The DCO check names GitHub's merge commit `6ca0766`, which has no Signed-off-by line, as at earlier releases.
The tool: `sigstore` 4.5.0 (wheel `f045b207…`, the same as 0.11.0's), with Python 3.15.2, by the author's standing leave
(A20, C2), installed from its 31 downloaded wheels alone into a throwaway environment outside the repository, with no
credentials, and deleted afterwards. The annotated tag `v0.12.0` (tag object `70460b4`, "Manacitra 0.12.0") was put on
`6ca0766` and pushed at 11:38 UTC on 19 December.

**The date, and the tag moved.** The release was not published on 19 December. On 21 December (UTC), by the author's
choice in chat ("Go with your recommendation"), the pull request from `release/v0.12.0-date` changes the date to 22
December, the UTC date on which the release is published, in the changelog heading, `CITATION.cff`'s `date-released`,
the README's sentence, this section's heading and the tests that check them, and "Released as 0.12.0 on 19 December
2026" joins the retired phrases. It changes no signed file. Once it is merged, the tag `v0.12.0` is deleted and put on
its merge commit, as an annotated tag with the same message. No release, download, Zenodo record or DOI had used the
first tag.

**The release, each step by the author's go given in chat.**
- **The merge of the date.** Pull request 90, from `release/v0.12.0-date`, was merged as `2abe53c` with a merge commit,
  at 23:51:02 UTC on 21 December, after every check had passed on its head, `a07525b`; the full suite in a clean clone
  passed beforehand (1132 passed, 4 skipped). No signed file changed, and the signing run on `2abe53c` committed
  nothing, so the tag is on the merge commit.
- **The tree check, before the tag was moved,** at 23:51:20 to 23:51:22 UTC on 21 December, on a fresh clone of
  `2abe53c`: all 689 signed files in `data/` have a bundle, and all 689 gave OK offline against
  `…/sign.yml@refs/heads/main`, each once. The negative control against `…/sign.yml@refs/tags/v0.11.0` fails (exit
  status 1). The git identity scan was clean (248 reachable commits). The tool is the one named above, in a fresh
  throwaway environment, deleted afterwards.
- **The tag and the release.** The tag `v0.12.0` was deleted from `6ca0766` and put on `2abe53c`, annotated and
  unsigned, as every earlier tag (tag object `cac49f5`, message "Manacitra 0.12.0"), pushed at 23:51:36 UTC on 21
  December. The release is at <https://github.com/dogma-guru/manacitra/releases/tag/v0.12.0>, published at 00:00:45
  UTC on 22 December, with the changelog's 0.12.0 entry as its notes. No file was attached beyond what the workflow
  builds.
- **The release's signing run:** `build-release` and `sign-release` passed. The release carries the
  sdist, the wheel and `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 00:02:48 to 00:02:49 UTC on 22 December, each file checked one at a time:
  all five gave OK offline against `…/sign.yml@refs/tags/v0.12.0`, the wheel (159,337 bytes), the sdist (406,765 bytes),
  `SHA256SUMS` and GitHub's two source archives; `SHA256SUMS` matches both packages. The negative control: the wheel
  against `…@refs/tags/v0.11.0` fails (exit status 1). The wheel carries version 0.12.0, and neither package contains
  `data/` (27 and 74 entries).
- **Zenodo.** Of GitHub's first release events, `published` and `created` were answered with HTTP 202, and `released`
  timed out (HTTP 500); no record followed. On 22 December, by the author's delegation in chat ("Go ahead and complete
  the tasks needed"), `released` was redelivered at 14:52:44 UTC and answered with HTTP 409, and `published` at
  14:55:00 UTC and timed out (HTTP 504); no further redelivery was made, so as not to risk a second record. Zenodo
  archived v0.12.0 with its own DOI, `10.5281/zenodo.25788343` (record created 10:24:32 UTC on 30 December, linked to
  the `v0.12.0` tree), under the concept DOI `10.5281/zenodo.23228518`, which now resolves to it. Checked at 18:29 UTC
  on 31 December: it is the only v0.12.0 record among the concept's 14 versions, and its archive holds the same 1534
  files, byte for byte, as GitHub's source archive of the tag, at `2abe53c`. Zenodo dates the record 2026-12-30, the
  day it was created; the release date this repository gives is 22 December 2026, the day the release was published,
  and it is not changed.
- **The issues (section 9 of A30's kickoff, and A31's issue 86),** at 14:57:00 to 14:57:06 UTC on 22 December, after
  the release's check from a fresh download, by the same delegation. Each issue was read first, and every SHA-256 posted
  in them is that of a file in the `v0.12.0` tree. Issues 84, 85, 77 and 86 are closed, each with its one comment and
  no other text.
- **Step 5.** The README's version-DOI parenthetical names v0.12.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.

## 56. Amendment A32: finding 36, the desk model's version 5 scored a second time, into release 0.13.0 (1 January 2027)

**Why.** By the author's kickoff of 1 January 2027 (UTC), the amendment publishes test 24's record under the rule posted
in issue 92, which states that the rule file "will be published unchanged with the run, whatever the result"; applies
Amendment A26's reading by execution span to the scans of tests 22 and 24, after the data; and adds finding 36. The
release and the issue step each wait for their own go.

**Order.** A new branch, `findings/t24-version-5-second-run`, from `main` at `d1129c4`. No hardware, no provider job, and
no contact with anyone. One commit per step: the data, the tests that recompute and check them, the finding and the
pages beside it, the changelog and this section.

**Sources.** The kickoff, by its SHA-256; the rule and its two files against issue 92 and the rule's section 2; the
hand-back of test 24, every one of its 83 files checked against its `SHA256SUMS` before anything was taken from it.
Nothing whose name contains "SEALED", "mantri-read", "mantri-check", "expectations" or "scorecard-and" was read.

**Ruling R1, and the fault it answers.** The kickoff said to apply the span reading unchanged. The reading's boundary
part takes each span to be one unbroken run of positions, and on these two scans the spans are not all so: test 22's
position 196 ran in span 2 and 197 to 200 in span 1; test 24's position 99 ran in span 1 and 100 in span 0, and its 197
in span 2 and 198 to 200 in span 1. The work stopped there, and the author ruled: the full output is kept unchanged and
the code is not changed; each record carries a note and the true spans beside it, with every listed position given the
span it ran in; the finding quotes the weight per span and the copies check only, and says why. Nothing about the four
earlier dates changes.

**The data.**
- `ibm_fez/t24-seventh-date.json`: one record, in A30's layout. The per-shot arrays are named by their SHA-256 and not
  published. Each script is kept as verbatim lines, every top-level statement whole unless it reads the account, names
  or reads an instance, reads the allowance, or locates the author's working folders.
- The rule, the rulings, the report before the go and the format check byte for byte; the hash check with one
  replacement, the login that posted issue 92 written "the author", both SHA-256 values in `meta.replacements`.
- `desk/sandhi/v5/sandhi-v5-card-t24.json` as written; `desk/sandhi/v4.1/scorecard-v41-t24.json` with its calibration
  file, the eight local paths the scorer wrote written "[local path]", both SHA-256 values in the folder's README.
- `desk/t24/`: the script of the rule's made-up turned runs and its table, byte for byte, with a README that labels
  them synthetic.
- `ibm_fez/t22-span-readings.json` and `t24-span-readings.json`: the span reading of each scan, beside the record and
  not in it. Test 22's record, card and rule keep their published bytes.

**The recompute.** `tests/_reproduce.py` gains two cases. "Test 24, qubit 143's scan on its seventh date": 2,960 fields,
job 2 by `t22_scan` with the run's seeds, 39 of them marked as resampling shots and compared at 10⁻³. "Tests 22 and 24,
the scans by execution span": 861 fields a scan. Under A25's rule for test 7, job 2 was recomputed under 40 other seeds
of its random streams: each of the 39 marked fields moved by less than 10⁻³, the largest by 0.000667, and the 66 fields
that moved more are excluded with their movement. They are 23 of test 22's 24, the other having not moved here and being
compared, and the 43 heights of the periodogram's peaks over its floor (next paragraph). The peaks and their own heights
are compared. `tests/test_sandhi.py` checks the card's words and numbers, recounts version 4.1's scorecard, and, with
the per-shot arrays in `MANACITRA_SHOTS`, reruns version 5's scorer by the rule's command on the inputs written back
from the record; it was run so for tests 22 and 24, and each card came back.

**CI on the first push.** One test failed on Linux, on both Python versions: test 24's case, at a peak's height over the
periodogram's floor. It differed by 4.44·10⁻⁶ under Python 3.13 and by 0.0465 under 3.11. The floor comes from 1,000
draws of binomial noise, which a platform's floating point can move (A17's lesson). The 40 seeds had already moved these
43 fields, by 0.0468 to 0.306, so A25's rule excludes them, as it did in tests 7 and 11; the first push had left them
compared at 10⁻⁶ by mistake. They are now excluded with their movement. No other field compared at 10⁻⁶ moved by 10⁻⁶ or
more under those seeds. The record, its words and finding 36 are unchanged, and the finding quotes none of the 43.

**The text.** Finding 36 in `docs/findings.md`, with its table row; in what has not been shown, version 5's one run
becomes two, one bullet is added, and two bullets that named six dates and one run are brought up to date. The README's
opening, its row, the count of thirty six and one line under its limits; `docs/reproduce.md`, `docs/kickoffs.md` and
`docs/index.md`. No figure: a figure of the split by date would draw this scan's interval as the bootstrap gives it,
beside others, without the fit's quality that the text sets next to it.

**The changelog.** `## 0.13.0 (unreleased)`, with a lead drafted here, for the author's reading, and the entry for A32.

**Checks.** The full suite and ruff, also in a clean clone; the identifier scan over the tree, the staged files and the
git history; the DCO check; `tools/sha256sums.py --check`; every added line checked for dashes and the kickoff's words to
avoid.

## 57. Release v0.13.0 (1 January 2027)

**What it carries.** Amendment A32 (pull request 93, section 56): finding 36, on test 24, with its record and posted
rule; the desk model Sandhi's version 5's second card, and version 4.1's scorecard on the same test; the rule's made-up
turned runs; and the scans of tests 22 and 24 by execution span, a reading after the data. Pull request 93 merged as
`782bbdd` at 22:26:14 UTC on 1 January, on the author's go, with a merge commit and after every check had passed on its
head.

**Signing on `main`** ran after the merge: bundle commit `1650862`. There, every one of the 703 signed targets in
`data/` carries a bundle, and no bundle is without its file.

**The version, 0.13.0, as the kickoff of A32 names it.**
- **Where it is set.** In `pyproject.toml`, the package, `CITATION.cff` (`version`, and `date-released` 2027-01-01) and
  the README's citation. The changelog heading `## 0.13.0 (unreleased)` becomes `## 0.13.0 (1 January 2027)`, and the
  README's "To be released as 0.13.0." becomes "Released as 0.13.0 on 1 January 2027.". The date is the UTC date on which
  the release is to be published; if it is published on a later UTC date, the date is changed before the tag.
- **The citation's year.** The README's citation names the year of the version it cites, so it becomes "(2027)", with
  `date-released`.
- **What keeps them together.** `test_the_version_is_the_same_everywhere` and `test_the_citation_uses_the_concept_doi`.
  The README's sentence is checked by `test_the_readme_opens_with_the_latest_findings` and the changelog heading by
  `test_the_changelog_0_12_0`, and "To be released as 0.13.0" joins the retired phrases.
- **The package.** Since 0.12.0, `src/` changes only in the version line.

**The citation.** `CITATION.cff` and the README's citation keep the concept DOI, `10.5281/zenodo.23228518`. The README's
version-DOI parenthetical, and `CITATION.cff`'s identifiers, name v0.12.0's DOI until Zenodo has minted v0.13.0's.

**Signing.** This pull request changes no signed file and no bundle, so its merge has no bundle commit, and the tag goes
on its merge commit.

**The release assets.** None but what the workflow's `build-release` job builds and `sign-release` signs: the sdist, the
wheel and their `SHA256SUMS`.

**The release path,** A30's kickoff section 8 as A32's names it, each step on the author's go:
3. the merge of this pull request with a merge commit; the tree check against `…/sign.yml@refs/heads/main` and the git
   identity scan; then the annotated tag, `git tag -a v0.13.0 -m "Manacitra 0.13.0"`, on the merge commit;
4. the release, with the changelog's entry as its notes; its signed assets checked from a fresh download against
   `@refs/tags/v0.13.0`, with the negative control against `@refs/tags/v0.12.0`;
5. the version DOI, once Zenodo has minted it (`docs/v0.13.0-doi`).

Issue 92 is closed after the release's check from a fresh download, on its own go, with the comment the kickoff fixed.

**The merge, the tree check and the tag, by the author's go given in chat on 1 January,** for the whole path: the merge
of pull request 93 once CI was green, the release pull request, the tag, the release, its check from a fresh download,
the DOI and its pull request, and the closing of issue 92.
- **The merge.** Pull request 94 merged as `e90775b` with a merge commit, at 23:07:15 UTC on 1 January, after every
  check had passed on its head, `ee725fa`. No signed file changed, and the signing run on `e90775b` committed nothing.
- **The tree check,** at 23:07:43 to 23:07:45 UTC, on a fresh clone of `e90775b`: all 703 signed files in `data/` have a
  bundle, and all 703 gave OK offline against `…/sign.yml@refs/heads/main`, each once. The negative control,
  `data/ibm_fez/t24-seventh-date.json` against `…/sign.yml@refs/tags/v0.12.0`, fails (exit status 1). The git identity
  scan was clean (260 reachable commits). The tool: `sigstore` 4.5.0 (wheel `f045b207…`, the same as 0.12.0's), by the
  author's standing leave (A20, C2), installed from its 31 downloaded wheels alone into a throwaway environment outside
  the repository, with no credentials, and deleted afterwards.
- **The tag and the release.** The tag `v0.13.0` is annotated and unsigned, as every earlier tag (tag object `fe6e396`,
  message "Manacitra 0.13.0"), on `e90775b`. The release is at
  <https://github.com/dogma-guru/manacitra/releases/tag/v0.13.0>, published at 23:07:58 UTC on 1 January, with the
  changelog's 0.13.0 entry as its notes. No file was attached beyond what the workflow builds.
- **The release's signing run:** `build-release` and `sign-release` passed. The release carries the sdist, the wheel and
  `SHA256SUMS`, and GitHub's two source archives, each with its `.sigstore.json` bundle.
- **Its assets, from a fresh download,** at 23:09:50 to 23:09:51 UTC, each file checked one at a time: all five gave OK
  offline against `…/sign.yml@refs/tags/v0.13.0`, the wheel (159,532 bytes), the sdist (415,886 bytes), `SHA256SUMS` and
  GitHub's two source archives; `SHA256SUMS` matches both packages. The negative control: the wheel against
  `…@refs/tags/v0.12.0` fails (exit status 1). The wheel carries version 0.13.0, and neither package contains `data/`
  (27 and 74 entries).
- **Issue 92** was read first: the SHA-256 posted in it is that of `data/ibm_fez/t24-rule.md` in the `v0.13.0` tree. It
  was closed at 23:10:17 UTC, after the release's check, with its one comment and no other text.
- **Zenodo.** Of GitHub's first release events, `created` and `published` were answered with HTTP 202, and `released`
  with HTTP 500; nothing was redelivered. Zenodo archived v0.13.0 with its own DOI, `10.5281/zenodo.25882132`
  (registered 23:08:20 UTC on 1 January, linked to the `v0.13.0` tree), under the concept DOI `10.5281/zenodo.23228518`,
  which now resolves to it. Checked at 23:19 UTC: it is the only v0.13.0 record among the concept's 15 versions. Its
  archive, downloaded at 23:26 UTC, holds the same 1562 files, byte for byte, as GitHub's source archive of the tag, at
  `e90775b`. Zenodo dates the record 2027-01-02; the release date this repository gives is 1 January 2027, the day the
  release was published in UTC, and it is not changed.
- **Step 5.** The README's version-DOI parenthetical names v0.13.0's DOI, `CITATION.cff` lists it among its
  `identifiers` beside the concept DOI (its `doi` stays the concept DOI), and `VERSION_DOIS` gains its line.
