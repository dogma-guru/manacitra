# Test 23: the author's rulings

Received in the thread on 17 December 2026 at 22:13:57Z (UTC), the author's own message, recorded by the runner at 2026-12-17T22:14Z, before the go and before any job was submitted. No data of this test existed. The author states that none changes the rule's text, a word or a threshold. The questions and proposed answers are in `prego-report-t23.md`, sections 7 and 9.

1. **The order of the twelve positions:** (S0, S1, SH) four times.
2. **U:** `qpu_charge_time_seconds` from job A's recorded metrics.
3. **R:** read after job A's fetch, once the instance's consumed seconds have risen by at least U; read every 30 seconds for up to 10 minutes; failing that, the remaining seconds read before job A less U, and that is recorded.
4. **A new stamp's table during a job:** the stamp is read every five minutes while a job runs, and once at the fetch.
5. **A stamp the walk at the go did not see:** test 22's ruling 5 applies.
6. **ibm_fez not operational:** read every five minutes, the author told at once.
7. **The raw result:** saved as fetched, in the provider's JSON encoding, its SHA-256 recorded before counting.
8. **The Hadamard check:** the backend's translation of one Hadamard at optimization level 0, rz(π/2), sx, rz(π/2), and nothing else, on each qubit read.
9. **The published table:** the full table and its stamp saved as its own file before each job; the counts file carries `prob_meas1_prep0` and `prob_meas0_prep1`.
10. **Job B's qubits:** exactly job A's qubits; if one is not operational at job B's build, job B is not submitted. The author states this is the rule as written.
11. **Rehearsal item 2:** met, with one more check before the go: one circuit of twelve qubits with an X on qubit 3 alone, every qubit measured into its own bit, run through StatevectorSampler and the same writer; the counts file must show ones on qubit 3 and on no other, or there is no go.

## Ruling 11's check, made at 2026-12-17T22:14:15Z

`ruling11_check_t23.py`, 4,000 shots, StatevectorSampler seed 23311, saved by `hw_t23.save_raw` and written by `hw_t23.write_counts`, unchanged (hw_t23.py SHA-256 `9b0488a21393a4cbd0b2e7e624ac617812ffa7325ada05e7fcbab5acddc12d90`). Qubit 3: 4,000 ones. Every other qubit: 0. **Met.** Files: `rehearsal/counts-ruling11-x3.json`, `rehearsal/ruling11-check.json`.

## The count

Eleven numbered answers. The author's text calls item 10 the rule as written. The runner counts ten rulings (1 to 9 and 11) and one confirmation (10). The count is restated in the final report.
