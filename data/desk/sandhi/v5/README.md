# Sandhi version 5

Version 5 of the desk model is version 4.1 with two of its families replaced and nothing else new: the duty family by a bet on the monitors' duty whose level is allowed to move between dates, and the emissions family by a bet on each state's direction against the same run's scan, with a third bet on the gap between the scan's weight and the monitors' duty. It also drops version 4.1's two outcomes on the shuffled job, its weight and its sd, as its bets file's section 1 says. The outcomes it carries from version 4.1 are scored by version 4.1's scorer, unchanged, and version 5 gives no single verdict.

Its bets were written for one run of design D5 on ibm_fez's qubit 143: a monitor, test 7's scan, then two more monitors. Test 22 made that run on 17 December 2026 (UTC) and scored it once ([finding 34](../../../../docs/findings.md#finding-34)). Test 24 made the same run again on 1 January 2027 (UTC), the SECOND RUN, and scored it once by the same bets, unchanged and not refitted to test 22 ([finding 36](../../../../docs/findings.md#finding-36)). The two are not pooled, and no word is given for the pair.

**Fixed before the run.** The four files below were fixed by their SHA-256 digests in public [issue 84](https://github.com/dogma-guru/manacitra/issues/84) on 17 December 2026 (UTC), before test 22's rule was written, and are published here byte for byte, unchanged after the run. Test 22's rule was then fixed by its digest in [issue 85](https://github.com/dogma-guru/manacitra/issues/85) (`../../../ibm_fez/t22-rule.md`), and test 24's in [issue 92](https://github.com/dogma-guru/manacitra/issues/92) (`../../../ibm_fez/t24-rule.md`), before any job of each was built.

| file | what | SHA-256 |
|---|---|---|
| `sandhi-v5-bets.md` | the three bets, what counts against each, when a bet is not read, and the limits the desk states for itself | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` |
| `score_sandhi_v5.py` | the script that reads a run's hand-back and gives each bet its word | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` |
| `sandhi-v5-bets-direction-simulation.py` | how often the direction bet would count against the model by chance alone, under stated assumptions | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` |
| `sandhi-v5-bets-direction-simulation.json` | its output | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` |

Beside them, `sandhi-v5-SHA256SUMS` lists the same four digests, as delivered with them (SHA-256 `cb09390e0f15fe1786ea0611ea4ae1c876e96d02081edc8f94cdc8d4b845af16`), and `sandhi-v5-card-t22.json` is the card the scorer wrote on test 22's run, as it wrote it (SHA-256 `67c58ade421d446234ef477784c6b6a5785ab0cfd6f1cfdeafce52ec733a6d95`). `sandhi-v5-card-t24.json` is the card the same scorer wrote on test 24's run, as it wrote it (SHA-256 `84398868ac2cad418e4bbd04f25e34d3a74bcad0140e831e4e27597fb3d78646`). The scorer, and every card it writes, calls itself a draft that is not hashed; the bets file's section 7 says why that label was left: so that the scorer stays byte for byte the file that was read and fixed. Its digest identifies it.

**Read before approval.** A second reader, a different model working in its own session, read the bets and the scorer four times and advised another revision each time. The author approved the bets with that known, and the bets file states what remains as its limits (its section 8).

The desk check, the six drafts of the bets and the second reader's four reports are in the desk's record and are not in this release.

**Rerunning the scorer.** By the command test 22's and test 24's rules give (section 7 of each), from this folder, with `PACKAGE` a checkout of the repository at v0.11.0 and the run's hand-back files; the command is in [`../../../../docs/reproduce.md`](../../../../docs/reproduce.md). The monitors' per-shot arrays are not published, and the scorer needs them. `python3 score_sandhi_v5.py --worked-cases` runs its worked cases without them. `tests/test_sandhi.py` checks the four files against their digests, runs the worked cases, and checks each card's words and counts.
