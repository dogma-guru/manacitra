# Test 22: hash checks

All times UTC. Digests are SHA-256, computed by the runner with `shasum -a 256`.

## The rule

| file | computed | posted in public issue 85 (by the author, 2026-12-17T20:04:29Z) | `t22-rule.sha256` | result | checked at |
|---|---|---|---|---|---|
| `t22-rule.md` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49` | match | 2026-12-17T20:06:58Z |

The author gave the issue's number in the chat at 2026-12-17T20:06:41Z. The digest was read from the issue's body as posted.

## Section 2 of the rule

| file | computed | rule's table | issue 84 | result | checked at |
|---|---|---|---|---|---|
| `sandhi-v5-bets.md` | `9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1` | same | same | match | 2026-12-17T20:07:05Z |
| `score_sandhi_v5.py` | `dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241` | same | same | match | 2026-12-17T20:07:05Z |
| `sandhi-v5-bets-direction-simulation.py` | `4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c` | same | same | match | 2026-12-17T20:07:05Z |
| `sandhi-v5-bets-direction-simulation.json` | `affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b` | same | same | match | 2026-12-17T20:07:05Z |
| version 4.1's `FORECAST-SHA256SUMS` at tag v0.11.0, `data/desk/sandhi/v4.1/` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` | same | not in issue 84 (the rule fixes it by the release) | match with the rule | 2026-12-17T20:07:14Z |
| `src/manacitra/wait.py` at tag v0.11.0 | `6f68d97a4b8b68399c5e26f710e5444044ae3c909a8aca319ec445a8a28f5e6c` | same | not in issue 84 (the rule fixes it by the release) | match with the rule | 2026-12-17T20:07:14Z |

Tag v0.11.0 resolves to commit `938cb4a548b64eedadfd49f1f371b3cc7741ed5e`, as the rule names. The two release files were hashed from `git show v0.11.0:<path>` after fetching tags from the public repository.

`sandhi-v5-SHA256SUMS` lists the same four digests as issue 84.

## Version 4.1's scorer and predictions (`tests/t22-fez-143-d5/sandhi-v41-scorer/`, copied from test 20's copy)

| check | expected | result | checked at |
|---|---|---|---|
| `FORECAST-SHA256SUMS` | `7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083` (rule, section 2) | same, match | 2026-12-17T20:08:06Z |
| the 11 files it lists, `shasum -a 256 -c FORECAST-SHA256SUMS` | every file OK | 11 of 11 OK | 2026-12-17T20:08:06Z |
| `predictions-model-01-v4.1.md` | `5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f` (rule, section 8) | same, match | 2026-12-17T20:08:06Z |
| `predictions-model-01-v4.1.json` | `a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54` (rule, section 8) | same, match | 2026-12-17T20:08:06Z |

The copy's `FORECAST-SHA256SUMS`, `README.md`, scorer and predictions JSON are also byte for byte the files at tag v0.11.0 in `data/desk/sandhi/v4.1/`.

## Again at the go

| what | result | checked at |
|---|---|---|
| `t22-rule.md` | `9613dab67386d5927e6a56240963c9c77f6e5f9120eac227eb83d793eeb24d49`, match | 2026-12-17T20:53:32Z |
| issue 85 | carries the same digest; created and last updated 2026-12-17T20:04:29Z, no edit since | 2026-12-17T20:53:32Z |
