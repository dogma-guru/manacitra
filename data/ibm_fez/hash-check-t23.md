# Test 23: hash check

Run by the hardware runner. Every time is UTC.

The author gave the public issue: github.com/dogma-guru/manacitra, issue 86, opened 2026-12-17T21:56:09Z, read at 2026-12-17T21:57:54Z.

| file | digest posted in issue 86 or listed in section 2 of the rule | digest computed | match | time computed |
|---|---|---|---|---|
| `t23-rule.md` | `54e5e183da417ed5c4b3c80c7ef8237f7942b2a9007f9a72d0adcd2819abf690` (issue 86) | `54e5e183da417ed5c4b3c80c7ef8237f7942b2a9007f9a72d0adcd2819abf690` | yes | 2026-12-17T21:57:54Z |
| `analyse_t23.py` | `4e18c4dae77986895dd9735e887a71df17965bbeb35c94239e4837a54e3f6be9` (rule section 2, and issue 86) | `4e18c4dae77986895dd9735e887a71df17965bbeb35c94239e4837a54e3f6be9` | yes | 2026-12-17T21:58:01Z |
| `t23-rehearsal-input.json` | `250209aad57e12c9065cef63a400dfd73064fe7ac29854349f4861105a42cf63` (rule section 2) | `250209aad57e12c9065cef63a400dfd73064fe7ac29854349f4861105a42cf63` | yes | 2026-12-17T21:58:01Z |
| `t23-rehearsal-expected.json` | `b11e848cae5b661df3c2f355eae350a9240ab56ff0153bb003066f8dc85af496` (rule section 2) | `b11e848cae5b661df3c2f355eae350a9240ab56ff0153bb003066f8dc85af496` | yes | 2026-12-17T21:58:01Z |

The local file `t23-rule.sha256` gives the same digest as issue 86 for the rule.

Tool: `shasum -a 256` on macOS.
