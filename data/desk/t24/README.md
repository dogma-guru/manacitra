# The made-up turned runs of test 24's rule

Test 24's rule (finding 36, [`../../ibm_fez/t24-rule.md`](../../ibm_fez/t24-rule.md)) says in its section 8 what follows if version 5 of the desk model cannot read its states in Y, and gives beside it what version 5's scorer returned on made-up runs in which the two lines had turned. This folder holds the script that makes those runs and the table it wrote. Everything in them is synthetic. They take test 22's spans, lengths, weights and duties, turn the directions by a fixed angle and draw the outcomes again. They are not a measurement of any device, not a forecast and not a run record, and they say nothing of how likely a turn is.

The files are as they stand in the rule's folder, byte for byte. The rule's section 2 gives the SHA-256 of both, and the run's hash check matched both before the go.

| file | what | SHA-256 |
|---|---|---|
| `t24_turned_runs.py` | the script: `make` writes one made-up hand-back turned by a given angle, `table` runs the scorer on twenty at each angle | `fc12cbad82b5475748985015519ae7859418149f282bd4e238751c7e618f1fa7` |
| `t24-turned-table.json` | its table: at each angle, how often each word was returned in twenty made-up runs | `c26769217ab3a9ff7e7f12ba057ae5861545036f196cf8d8e49089ddd3a9e08c` |

The script reads test 22's hand-back, whose per-shot arrays are not published, and version 5's scorer. `tests/test_readme_numbers.py` checks both files against the digests the rule gives, and what finding 36 says of the table against the table.
