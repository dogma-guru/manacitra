# The made-up job for test 23's rehearsal

Test 23's rule (finding 35, [`../../ibm_fez/t23-rule.md`](../../ibm_fez/t23-rule.md)) asks, before any go, that its analysis, [`../../ibm_fez/analyse_t23.py`](../../ibm_fez/analyse_t23.py), run on a made-up job give the card fixed with the rule (its section 11, item 1). This folder holds that job, that card and the script that made the job. Everything in the job is synthetic: it is an input to a rehearsal, not a measurement of any device and not a run record.

The files are as they stand in the rule's folder, byte for byte. The rule's section 2 gives the SHA-256 of the first two, and the run's hash check matched both before the rehearsal.

| file | what | SHA-256 |
|---|---|---|
| `t23-rehearsal-input.json` | the made-up job, in the form of a counts file | `250209aad57e12c9065cef63a400dfd73064fe7ac29854349f4861105a42cf63` |
| `t23-rehearsal-expected.json` | the card the analysis gives on it | `b11e848cae5b661df3c2f355eae350a9240ab56ff0153bb003066f8dc85af496` |
| `make_rehearsal_t23.py` | the script that made the job, from the readout survey of 15 October (`../../ibm_fez/k62-peak-check.json`) | `6a35ede2b92b98d8dbf2414e5ef5336a29c071d81500256ad923c9cba9066588` |

`tests/test_t23.py` runs the analysis on the made-up job and compares its card with the expected one, every word and whole number the same and every other number within one part in a thousand million, the versions aside, as the rule's section 11 states it.
