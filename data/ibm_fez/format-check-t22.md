# Test 22: the format checks (t22-rule.md section 6)

Run at 2026-12-17T21:23:19Z (UTC), before any reading of the data. Every JSON file was read with a parser that refuses a key given twice.

| check | file | result | detail |
|---|---|---|---|
| 1 | `counts-t22-job1.json` | pass | parses; no key given twice |
| 1 | `counts-t22-job3.json` | pass | parses; no key given twice |
| 1 | `counts-t22-job4.json` | pass | parses; no key given twice |
| 1 | `shots-t22-job1-meta.json` | pass | parses; no key given twice |
| 1 | `shots-t22-job3-meta.json` | pass | parses; no key given twice |
| 1 | `shots-t22-job4-meta.json` | pass | parses; no key given twice |
| 1 | `counts-t22-job2.json` | pass | parses; no key given twice |
| 1 | `fits-t22-job2.json` | pass | parses; no key given twice |
| 1 | `stamps-t22.json` | pass | parses; no key given twice |
| 2 | `shots-t22-job1.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 2 | `shots-t22-job3.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 2 | `shots-t22-job4.npz` | pass | 300 names, 300 distinct; exactly p000 to p299: True |
| 3 | `counts-t22-job1.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t22-job1.json` | pass | largest disagreement 0 s |
| 3 | `counts-t22-job3.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t22-job3.json` | pass | largest disagreement 0 s |
| 3 | `counts-t22-job4.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t22-job4.json` | pass | largest disagreement 0 s |
| 3 | `counts-t22-job2.json` | pass | span numbers [0, 1, 2] |
| 4 | `counts-t22-job2.json` | pass | largest disagreement 0 s |
| 5 | `counts-t22-job1.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 5 | `counts-t22-job3.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 5 | `counts-t22-job4.json` | pass | 296 monitor labels; values ['5.6000000000000005'] |
| 6 | `fits-t22-job2.json` | pass | seven values finite True; Delta0 -0.0203643911813684 MHz, delta 0.04465346648920327 MHz, within 0.125 MHz True |
| 7 | `fits-t22-job2.json` | pass | fits job_id under key 2 equals the scan's: True; 4 job ids, 4 distinct |
| 8 | `counts-t22-job1.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t22-job3.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t22-job4.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `counts-t22-job2.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `fits-t22-job2.json` | pass | backend 'ibm_fez', qubit 143 |
| 8 | `shots-t22-job1-meta.json` | pass | tie to counts-t22-job1.json: meta job_id 'dci4sbm3bgfs73dn20d0', counts job_id 'dci4sbm3bgfs73dn20d0' (ruling 1) |
| 8 | `shots-t22-job1.npz` | pass | tie to shots-t22-job1-meta.json: by name True; both digests in the hashes-before-analysis file True (ruling 1) |
| 8 | `shots-t22-job3-meta.json` | pass | tie to counts-t22-job3.json: meta job_id 'dci4ua4s3rfc73b91ikg', counts job_id 'dci4ua4s3rfc73b91ikg' (ruling 1) |
| 8 | `shots-t22-job3.npz` | pass | tie to shots-t22-job3-meta.json: by name True; both digests in the hashes-before-analysis file True (ruling 1) |
| 8 | `shots-t22-job4-meta.json` | pass | tie to counts-t22-job4.json: meta job_id 'dci4vcss3rfc73b91ld0', counts job_id 'dci4vcss3rfc73b91ld0' (ruling 1) |
| 8 | `shots-t22-job4.npz` | pass | tie to shots-t22-job4-meta.json: by name True; both digests in the hashes-before-analysis file True (ruling 1) |
| 8 | `stamps-t22.json` | pass | source names ibm_fez; no qubit, the stamp being the backend's (ruling 1) |

**Every check passes.**
