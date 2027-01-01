# Test 24: hash checks

All times UTC. Digests are SHA-256, computed by the runner with `shasum -a 256`.

## The rule

| file | computed | posted in public issue 92 (by the author, 2027-01-01T02:53:44Z) | result | checked at |
|---|---|---|---|---|
| `t24-rule.md` | `3f18888eb67f2fe56b7e5918801e5e8fa7d5c1b444e9ef615d2a0a6318ba31a8` | `3f18888eb67f2fe56b7e5918801e5e8fa7d5c1b444e9ef615d2a0a6318ba31a8` | match | 2027-01-01T02:56:48Z |

The author gave the issue in the chat at 2027-01-01T02:54:34Z. The digest was read from the issue's body as posted.

## Section 2 of the rule

| file | computed | the rule's table | result | checked at |
|---|---|---|---|---|
| `sandhi-v5-bets.md` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | match | 2027-01-01T02:56:48Z |
| `score_sandhi_v5.py` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | match | 2027-01-01T02:56:48Z |
| `sandhi-v5-bets-direction-simulation.py` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | match | 2027-01-01T02:56:48Z |
| `sandhi-v5-bets-direction-simulation.json` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | match | 2027-01-01T02:56:48Z |
| `FORECAST-SHA256SUMS` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | match | 2027-01-01T02:56:48Z |
| `src/manacitra/wait.py` | `6f68d97a4b8b68399c5e26f710e5444044ae3c909a8aca319ec445a8a28f5e6c` | `6f68d97a4b8b68399c5e26f710e5444044ae3c909a8aca319ec445a8a28f5e6c` | match | 2027-01-01T02:56:48Z |
| `t22-rule.md` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | match | 2027-01-01T02:56:48Z |
| `sandhi-v5-card-t22.json` | `67c58ade421d446234ef477784c6b6a5785ab0cfd6f1cfdeafce52ec733a6d95` | `67c58ade421d446234ef477784c6b6a5785ab0cfd6f1cfdeafce52ec733a6d95` | match | 2027-01-01T02:56:48Z |
| `scorecard-v41-t22.json` | `4f4f2059d2d4d556f7f4b687f304bb2d2a3c5065c7cebd230c8ed83aa05c0c19` | `4f4f2059d2d4d556f7f4b687f304bb2d2a3c5065c7cebd230c8ed83aa05c0c19` | match | 2027-01-01T02:56:48Z |
| `t24_turned_runs.py` | `fc12cbad82b5475748985015519ae7859418149f282bd4e238751c7e618f1fa7` | `fc12cbad82b5475748985015519ae7859418149f282bd4e238751c7e618f1fa7` | match | 2027-01-01T02:56:48Z |
| `t24-turned-table.json` | `c26769217ab3a9ff7e7f12ba057ae5861545036f196cf8d8e49089ddd3a9e08c` | `c26769217ab3a9ff7e7f12ba057ae5861545036f196cf8d8e49089ddd3a9e08c` | match | 2027-01-01T02:56:48Z |

`FORECAST-SHA256SUMS` and `wait.py` were hashed from `git show v0.11.0:<path>` after fetching tags from the public repository. Tag v0.11.0 resolves to commit `938cb4a548b64eedadfd49f1f371b3cc7741ed5e`; the rule names `938cb4a548b64eedadfd49f1f371b3cc7741ed5e`.

## Version 5's four files against issue 84

| file | computed | issue 84 | result | checked at |
|---|---|---|---|---|
| `sandhi-v5-bets.md` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | match | 2027-01-01T02:56:49Z |
| `score_sandhi_v5.py` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | match | 2027-01-01T02:56:49Z |
| `sandhi-v5-bets-direction-simulation.py` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | match | 2027-01-01T02:56:49Z |
| `sandhi-v5-bets-direction-simulation.json` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | match | 2027-01-01T02:56:49Z |

## Version 4.1's scorer and predictions (`sandhi-v41-scorer/`, copied from test 22's copy, its run log left out)

| file | computed | expected | result | checked at |
|---|---|---|---|---|
| `FORECAST-SHA256SUMS` (the copy) | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | match | 2027-01-01T02:56:49Z |
| `predictions-model-01-v4.1.md` (rule, section 9) | `5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f` | `5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f` | match | 2027-01-01T02:56:49Z |
| `predictions-model-01-v4.1.json` (rule, section 9) | `a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54` | `a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54` | match | 2027-01-01T02:56:49Z |

`shasum -a 256 -c FORECAST-SHA256SUMS` at 2027-01-01T02:56:49Z:

```
predictions-model-01-v4.1.md: OK
predictions-model-01-v4.1.json: OK
score_model_01_v4_1.py: OK
calibration_v4_1.py: OK
calibration-state.json: OK
record_io.py: OK
hmm_model.py: OK
hmm_core.c: OK
hmm_core.dylib: OK
run_boundaries.py: OK
run_checks.py: OK
```

## Again at the go

| what | result | checked at |
|---|---|---|
| `t24-rule.md` against issue 92 (last updated 2027-01-01T02:53:44Z) | `3f18888eb67f2fe56b7e5918801e5e8fa7d5c1b444e9ef615d2a0a6318ba31a8`, match | 2027-01-01T03:18:37Z |
