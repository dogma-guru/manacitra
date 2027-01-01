# Test 24: the format checks (t24-rule.md section 6)

Run at 2027-01-01T03:52:25Z (UTC), before any reading of the data. Every JSON file was read with a parser that refuses a key given twice.

| check | file | result | detail |
|---|---|---|---|
| 1 | `counts-t24-job1.json` | pass | parses; no key given twice |
| 1 | `counts-t24-job3.json` | pass | parses; no key given twice |
| 1 | `counts-t24-job4.json` | pass | parses; no key given twice |
| 1 | `shots-t24-job1-meta.json` | pass | parses; no key given twice |
| 1 | `shots-t24-job3-meta.json` | pass | parses; no key given twice |
| 1 | `shots-t24-job4-meta.json` | pass | parses; no key given twice |
| 1 | `counts-t24-job2.json` | pass | parses; no key given twice |
| 1 | `shots-t24-job2-meta.json` | pass | parses; no key given twice |
| 1 | `fits-t24-job2.json` | pass | parses; no key given twice |
| 1 | `stamps-t24.json` | pass | parses; no key given twice |
| 2 | `shots-t24-job1.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 2 | `shots-t24-job3.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 2 | `shots-t24-job4.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 3 | `counts-t24-job1.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t24-job1.json` | pass | largest disagreement 0 s |
| 3 | `counts-t24-job3.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t24-job3.json` | pass | largest disagreement 0 s |
| 3 | `counts-t24-job4.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t24-job4.json` | pass | largest disagreement 0 s |
| 3 | `counts-t24-job2.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t24-job2.json` | pass | largest disagreement 0 s |
| 5 | `counts-t24-job1.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 5 | `counts-t24-job3.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 5 | `counts-t24-job4.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 6 | `fits-t24-job2.json` | pass | seven values finite True; Delta0 -0.00911697369226468 MHz, delta 0.04428504765639451 MHz, within 0.125 MHz True |
| 7 | `fits-t24-job2.json` | pass | fits job_id under key 2 equals the scan's: True; 4 job ids, 4 distinct |
| 8 | `counts-t24-job1.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t24-job3.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t24-job4.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t24-job2.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `fits-t24-job2.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `shots-t24-job1-meta.json` | pass | tie to counts-t24-job1.json: meta job_id 'dcrht060csbc73fjsh50', counts job_id 'dcrht060csbc73fjsh50' (section 6, check 8) |
| 8 | `shots-t24-job1.npz` | pass | tie to shots-t24-job1-meta.json: by name True; both digests in the hashes-before-analysis file True (section 6, check 8) |
| 8 | `shots-t24-job3-meta.json` | pass | tie to counts-t24-job3.json: meta job_id 'dcrhv3gq40ec73fvqgf0', counts job_id 'dcrhv3gq40ec73fvqgf0' (section 6, check 8) |
| 8 | `shots-t24-job3.npz` | pass | tie to shots-t24-job3-meta.json: by name True; both digests in the hashes-before-analysis file True (section 6, check 8) |
| 8 | `shots-t24-job4-meta.json` | pass | tie to counts-t24-job4.json: meta job_id 'dcri027qvvas73ark1lg', counts job_id 'dcri027qvvas73ark1lg' (section 6, check 8) |
| 8 | `shots-t24-job4.npz` | pass | tie to shots-t24-job4-meta.json: by name True; both digests in the hashes-before-analysis file True (section 6, check 8) |
| 8 | `stamps-t24.json` | pass | source names ibm_fez; no qubit, the stamp being the backend's (section 6, check 8) |

**Every check passes.**
