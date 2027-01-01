# Copyright 2026 Dogma LLC
# SPDX-License-Identifier: Apache-2.0
"""Amendment A27: the desk model Sandhi beside finding 29 (data/desk/sandhi/). Its run is published as delivered and
checked against its own SHA256SUMS; its report carries the counts finding 29 quotes; the weight boundaries that the
repository's own records hold are recomputed from them; and, where the ledgers attached to the release are given
(MANACITRA_SANDHI_LEDGERS, a folder holding them), every count is recomputed from the ledgers' rows."""

import hashlib
import json
import math
import os
import re
from pathlib import Path

import pytest

from manacitra import archive

ROOT = archive.data_dir() / "desk" / "sandhi"
RUN = ROOT / "v3.1"
PREDICTIONS = {
    "predictions-model-01-v3.md": "745059e38db0e54f4bcef2bc8cad17a2fde40223f0a1dde75982a621817a38a3",
    "predictions-model-01-v3.json": "02b8003461f948991217be683bc0706f611da57ac4e03d53ca8745274fc019b4",
}
#: The two ledgers attached to the release as copies, their one `command` field written "[the desk runner's
#: environment]" (A27, ruling R1, item 4): the SHA-256 of each copy as published
PUBLISHED = {
    "events-model-01-v3.json": "000a75d40761f6f28ce9221134fe700d3a883538ffbb89dbd1346259e8350618",
    "frequency-ledger.json": "14ceaf554d9a843d35c72b406fd6d9b6814eb7f8f48a559f56fe2d574043b73f",
}
#: A command session's handle as the desk runner's polling calls passed it: a session_id followed by digits, alone or
#: as an array, or an array of digits mapped to session_id (A28, ruling R3, item 1)
HANDLE = re.compile(r"session_id\W{0,4}\d|\[[\d,]+\]\.map\(session_id")
#: The frequency counts at 4 kHz the kickoff names, per job: (within-span events, trials, boundary events, trials)
FREQUENCY = {
    "9, job 2": (0, 509, 0, 77),
    "9, job 3": (0, 349, 0, 55),
    "10, job 1": (0, 9100, 1, 125),
    "10, job 2": (0, 9033, 0, 124),
    "10, job 3": (0, 7073, 0, 98),
}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _sums() -> dict:
    out = {}
    for line in (RUN / "SHA256SUMS").read_text().splitlines():
        if line.strip():
            h, name = line.split(maxsplit=1)
            out[name.strip()] = h
    return out


def test_the_run_is_published_as_delivered():
    """Every file of the run here matches its line in the run's own SHA256SUMS, the two prediction files carry the
    digests the folder's README gives, and the kickoffs carry no name of the desk runner's service."""
    sums = _sums()
    files = [p for p in RUN.rglob("*") if p.is_file() and p.name != "SHA256SUMS" and not archive.is_bundle(p)]
    assert files and all(_sha(p) == sums[p.relative_to(RUN).as_posix()] for p in files)
    readme = (ROOT / "README.md").read_text()
    for name, h in PREDICTIONS.items():
        assert _sha(RUN / name) == h == sums[name] and h in readme
    # the signing workflow's bundles (FILE.sigstore.json) sit beside the files on main, and are not the folder's files
    for k in (p for p in (ROOT / "kickoffs").iterdir() if not archive.is_bundle(p)):
        text = k.read_text()
        assert not re.search(r"chat\s*gpt|open\s*ai|codex", text, re.I), k.name
        assert _sha(k) in readme, k.name
    for held in ("run.log", "events-model-01-v3.json", "frequency-ledger.json"):
        assert held in sums and not (RUN / held).exists() and f"`{held}`" in readme
    for name, h in PUBLISHED.items():
        assert sums[name] in readme and h in readme, name  # both hashes of each copy (A27, R1, item 4)


def test_the_report_carries_the_counts_finding_29_quotes():
    """The run's report, a hashed record, holds the counts and rates finding 29 states, and its three sentences."""
    rep = (RUN / "report-model-01-v3.md").read_text()
    for job, (we, wn, be, bn) in FREQUENCY.items():
        assert f"| {job} | {we} / {wn} | {be} / {bn} |" in rep, job
    for row in (
        "| All shuffled | 16 / 38 | 11 / 38 |",
        "| Test 11 monitors | 4 / 4 | 1 / 4 |",
        "| F at 4kHz | 1 / 479 |",
        "| S at 4kHz | 17 / 48 |",
        "| W_B at own | 0 / 285 |",
    ):
        assert row in rep, row
    for s in (
        "The model is a kinetic description; it names no cause.",
        "A record below its own floor is censored, not absent.",
        "The predictions are the model's, written before the run they predict, and they are what can prove it wrong.",
    ):
        assert s in rep
    assert "No eligible observed cell lies outside its simulated 5th to 95th percentiles." in rep


def _events(means, nearest):
    """Adjacent span means against five combined errors (the record's own resolution), and the nearest three on
    either side of each boundary against 0.10 (the fixed floor)."""
    own = [abs(b[0] - a[0]) > 5 * math.hypot(a[1], b[1]) for a, b in zip(means, means[1:])]
    fixed = [abs(sum(after) / len(after) - sum(before) / len(before)) >= 0.10 for before, after in nearest]
    return sum(own), sum(fixed), len(own)


def test_the_weight_boundaries_the_records_hold():
    """The weight boundaries of test 7 and of test 11's three jobs, recomputed from the repository's records: the
    shuffled jobs' span means and errors (A26's method) and nearest three positions; the monitor's span means, each
    with the larger of its propagated error and its scatter, and nearest three whole repeats. They are the model's
    rows: t7, 2 of 2 and 1 of 2; test 11's job 1, 1 of 2 and 0 of 2; the monitors, 4 of 4 and 1 of 4."""
    rep = (RUN / "report-model-01-v3.md").read_text()
    t7 = archive.load("ibm_fez/t7-span-readings.json")
    t11 = archive.load("ibm_fez/t11-day2-monitor.json")["archived"]["analysis"]["jobs"]
    for name, sr, row in (
        ("t7", t7, "| t7 job1 | 2 / 2 | 1 / 2 |"),
        ("t11", t11["1"]["span_readings_A26"], "| t11 job1 | 1 / 2 | 0 / 2 |"),
    ):
        means = [(x["weighted_mean"], x["se"]) for x in sr["weight_per_span"]]
        near = [
            ([x["weight"] for x in b["before"]], [x["weight"] for x in b["after"]])
            for b in sr["span_boundaries"].values()
        ]
        own, fixed, n = _events(means, near)
        assert row == f"| {name} job1 | {own} / {n} | {fixed} / {n} |" and row in rep
    own = fixed = n = 0
    for j in ("2", "3"):
        rows = [r for r in t11[j]["repeats"] if not r["straddles"]]
        spans = list(dict.fromkeys(r["span"] for r in rows))
        means = []
        for x in t11[j]["weight"]["per_span"]:
            means.append((x["mean_w"], max(x["se_propagated"], x["se_sd_over_sqrt_n"])))
        near = []
        for a, b in zip(spans, spans[1:]):
            near.append(([r["w"] for r in rows if r["span"] == a][-3:], [r["w"] for r in rows if r["span"] == b][:3]))
        o, f, m = _events(means, near)
        own, fixed, n = own + o, fixed + f, n + m
    assert f"| Test 11 monitors | {own} / {n} | {fixed} / {n} |" == "| Test 11 monitors | 4 / 4 | 1 / 4 |"


LEDGERS = os.environ.get("MANACITRA_SANDHI_LEDGERS")


@pytest.mark.skipif(not LEDGERS, reason="needs the ledgers (MANACITRA_SANDHI_LEDGERS, a folder holding them)")
def test_every_count_from_the_ledgers():
    """From the ledgers themselves, each first checked against the run's SHA256SUMS or, for a copy attached to the
    release, against its published SHA-256: the frequency counts at 4 kHz per
    job, within spans and at their boundaries, and the weight boundaries of the shuffled jobs, 16 of 38 at the record's
    resolution and 11 of 38 at 0.10."""
    d, sums = Path(LEDGERS), _sums()
    for name in ("frequency-ledger.json", "shuffled-stamp-ledger.json"):
        assert _sha(d / name) in (sums[name], PUBLISHED.get(name)), name
    rows = json.loads((d / "frequency-ledger.json").read_text())["rows"]
    for job, want in FREQUENCY.items():
        t, j = (int(x) for x in re.findall(r"\d+", job))
        got = []
        for cls in ("within_span", "span_boundary"):
            sel = [r for r in rows if (r["test"], r["job"], r["trial_class"]) == (t, j, cls) and r["eligible_4khz"]]
            got += [sum(1 for r in sel if r["event_4khz"]), len(sel)]
        assert tuple(got) == want, job
    wb = json.loads((d / "shuffled-stamp-ledger.json").read_text())["weight_boundaries"]
    assert (len(wb), sum(r["event_own"] for r in wb), sum(r["event_fixed"] for r in wb)) == (38, 16, 11)


# --------------------------------------------------------------------------- versions 4 and 4.1 (Amendment A28)
#: The digests the author posted before each version's run: version 4's in issue 66, before test 11's third day, and
#: version 4.1's in issue 68, before test 17
POSTED_V4 = {
    "v4": (
        66,
        {
            "predictions-model-01-v4.md": "718a0b86f3caeb832630a2431f6c14e137d9c0b90ffe10ac877cbc0ac5b7481b",
            "predictions-model-01-v4.json": "cd8e4b87b64aa818a43b533ed0725cda47af79f1c1be25890743f1c1646f92af",
            "score_model_01_v4.py": "42287f2e3f881b148bfa10f23cfbc190dff2959fc156e0bdb88b6e627601d7bf",
            "FORECAST-SHA256SUMS": "1115b9bdddb43c0e81a68905709a8025d58106799e69da40f89614e76bddfcc2",
        },
    ),
    "v4.1": (
        68,
        {
            "predictions-model-01-v4.1.md": "5b2e45dea15f613d4314a959d5c06bebf0a663a5f1cb7e607f442ce45b98628f",
            "predictions-model-01-v4.1.json": "a30488be57eade0df185c594cd83befa5817f8e54261a47423017d0d9814fc54",
            "score_model_01_v4_1.py": "ae4aed5c957c5c5942629e82a5ccd291141a3038cb2a8aa490ff3f165493632c",
            "FORECAST-SHA256SUMS": "7903a281ccc808ed8dd13c4b316919554879ec29a353f7093642c98b9081b083",
        },
    ),
}


def _sums_of(path: Path) -> dict:
    out = {}
    for line in path.read_text().splitlines():
        if line.strip():
            h, name = line.split(maxsplit=1)
            out[name.strip()] = h
    return out


@pytest.mark.parametrize("version", ["v4", "v4.1"])
def test_versions_4_and_4_1_are_published_as_delivered(version):
    """Amendment A28, section 3: every file of the version here is its run's file, checked against the run's own
    SHA256SUMS, or, where the folder's README lists a replacement ("[local path]", "the desk runner", the session or,
    by ruling R2, the name of its variable), carries the published SHA-256 the README gives beside the delivered one,
    which is the run's; the scorer and its dependencies match FORECAST-SHA256SUMS, whose own digest and the
    predictions' are those posted; the compiled library is not committed; and no file names a home path or the desk
    runner's service."""
    folder = ROOT / version
    sums = _sums_of(folder / "SHA256SUMS")
    forecast = _sums_of(folder / "FORECAST-SHA256SUMS")
    readme = (ROOT / "README.md").read_text()
    issue, posted = POSTED_V4[version]
    assert f"[issue {issue}](https://github.com/dogma-guru/manacitra/issues/{issue})" in readme
    files = sorted(p for p in folder.iterdir() if p.is_file() and not archive.is_bundle(p))
    assert files and not (folder / "hmm_core.dylib").exists() and "hmm_core.dylib" in forecast
    replaced = 0
    for p in files:
        h = _sha(p)
        name = p.name
        row = next(line for line in readme.splitlines() if line.startswith(f"| `{version}/{name}` |"))
        if name.startswith("scorecard-"):  # from the tests' hand-backs, not the model's runs (A30: "scorecard-v41-t22")
            hashes = re.findall(r"`([0-9a-f]{64})`", row)
            assert h == hashes[-1] and (len(hashes) == 2 or row.endswith("| the same |")), name
            continue
        if name == "SHA256SUMS":
            assert row.endswith(f"`{h}` | the same |")
            continue
        if row.endswith("| the same |"):
            assert h == sums[name], name
        else:
            replaced += 1
            assert f"| `{sums[name]}` | `{h}` |" in row, name
            assert name not in forecast, name  # nothing the forecast hashed is changed
        if name in forecast:
            assert h == forecast[name], name
        text = p.read_text()
        assert not re.search(r"/Users/|/home/|chat\s*gpt|open\s*ai|codex", text, re.I), name
        assert not HANDLE.search(text), name
    for name, h in posted.items():
        assert _sha(folder / name) == h and h in readme, name
    assert replaced == {"v4": 3, "v4.1": 4}[version]


def test_the_command_session_handles_are_refused():
    """A28, ruling R3, item 1: version 4.1's run log carried, at 61f34df, the handles of the command sessions its
    polling calls read, 30 of them, six values on 14 lines; each is written "[a command session]", and the files check
    above refuses a handle in any form. The negative control writes one handle back into the published log, in memory,
    and then every handle, as the log stood at 61f34df; the check must catch both."""
    log = (ROOT / "v4.1" / "run.log").read_text()
    assert log.count("[a command session]") == 30 and not HANDLE.search(log)
    lines = [line for line in log.split("\n") if "[a command session]" in line]
    assert len(lines) == 14
    assert HANDLE.search(log.replace("[a command session]", "12345", 1))  # made-up digits, not a handle of the run
    assert HANDLE.search(log.replace("[a command session]", "67890"))
    assert HANDLE.search("const rs=await Promise.allSettled([12345,67890].map(session_id=>tools.write_stdin(")


def test_the_carried_sentences_and_their_plain_reading():
    """The folder's README quotes each version's three carried sentences word for word as its report carries them
    (version 3's from run 3.1's report; versions 4 and 4.1's from both reports), and gives after each quotation, as a
    paragraph of its own and not inside the quotation, a reading of it in plain words, at the author's choice of 20
    October 2026. The quotations are not changed."""
    lines = (ROOT / "README.md").read_text().split("\n")
    reports = {
        "Version 3's report carries three sentences:": [RUN / "report-model-01-v3.md"],
        "Versions 4 and 4.1 carry three sentences:": [ROOT / v / f"report-model-01-{v}.md" for v in ("v4", "v4.1")],
    }
    plain = {
        "Version 3's report carries three sentences:": (
            "In plain words: the model describes how the records change and does not say why; a change too small for a "
            "record to see is counted as unseen, not as one that did not happen; and its forecasts, written before the "
            "run, are the test it can fail."
        ),
        "Versions 4 and 4.1 carry three sentences:": (
            "In plain words: the model describes how each span switches between two states and does not say why; its "
            "clock is the order in which the provider returns the shots, and its times are in seconds only if that is "
            "the order in which they ran; and its forecasts, written before the run, are what can count against it."
        ),
    }
    for lead, files in reports.items():
        i = lines.index(lead)
        quote, reading = lines[i + 2], lines[i + 4]
        assert quote.startswith("> ") and lines[i + 1] == lines[i + 3] == ""
        sentences = re.findall(r'"([^"]+)"', quote)
        assert len(sentences) == 3
        for f in files:
            text = f.read_text()
            assert all(s in text for s in sentences), f.name
        assert reading == plain[lead] and not reading.startswith(">")
        assert "—" not in reading and "–" not in reading


def test_the_scorecards_family_counts():
    """Amendment A28, section 3: the scorecards as the scorers wrote them, the local paths aside. Version 4's on test
    11's third day (test 16) scored no calibrated bet, every family "not fully testable"; version 4.1's on test 17's
    long job (D2) scored 12 duty bets with 0 misses (cutoff 5), 24 correlation bets with 0 (cutoff 9) and 4 emission
    bets with 2 (cutoff 3), no family counting against it, and no likelihood rejection at 1 percent against 0.62. By
    ruling R3, item 4, every one of those summaries is recounted from the published files by the scorer's own
    definitions (`_reuse_runs.scorecard_t17_recount` states them), and an in-memory copy with one duty observation
    moved outside its interval must fail the recount."""
    c16 = json.loads((ROOT / "v4" / "scorecard-t16.json").read_text())
    assert {f["status"] for f in c16["families"]} == {"not fully testable"}
    assert sum(f["bets_scored"] for f in c16["families"]) == sum(f["misses"] for f in c16["families"]) == 0
    assert (
        c16["sharing_spans_counting_against"] == []
        and c16["prediction_sha256"] == POSTED_V4["v4"][1]["predictions-model-01-v4.json"]
    )
    c17 = json.loads((ROOT / "v4.1" / "scorecard-t17.json").read_text())
    fam = {
        f["family"]: (f["bets_scored"], f["misses"], f["smallest_miss_count_under_0p05"], f["counts_against"])
        for f in c17["families"]
    }
    assert fam == {"duty": (12, 0, 5, False), "correlation": (24, 0, 9, False), "emissions": (4, 2, 3, False)}
    assert c17["matching_scenario"] == "actual" and c17["any_monitor_boundary_LR_p_under_0p01"] is False
    assert c17["prediction_sha256"] == POSTED_V4["v4.1"][1]["predictions-model-01-v4.1.json"]
    (actual,) = [x for x in c17["scenario_scores"] if x["scenario"] == "actual"]
    (lr,) = [e for e in actual["probability_events"] if e["prediction"] == "any_LR_reject_probability"]
    assert (lr["probability"], lr["observed"]) == (0.62, False)
    import copy

    import _reuse_runs as rr

    calib = json.loads((ROOT / "v4.1" / "scorecard-t17.calibration.json").read_text())
    r = rr.scorecard_t17_recount(c17, calib)
    assert {f: (g["bets"], g["misses"], g["cutoff"], g["counts_against"]) for f, g in r["families"].items()} == fam
    assert (r["lr_probability"], r["lr_trials"]) == (0.62, 100)
    assert rr.scorecard_t17_differences(c17, calib) == []
    bad = copy.deepcopy(c17)  # the negative control
    (duty,) = [s for s in bad["prediction_scores"] if s["quantity"] == "threshold_duty"]
    duty["observations"][0]["value"] = 0.99
    assert rr.scorecard_t17_differences(bad, calib) == ["inside_90 of threshold_duty at B1-q143-s0", "family duty"]
    for c in (c16, c17):
        assert c["prediction_file"] == "[local path]"


#: Amendment A29: issue 71's comment of 15 November 2026, 02:44:02 UTC, fixed the SHA-256 of test 18's scorecard as
#: delivered before test 20 ran; the published copy differs from it only in its local paths (the folder's README)
T18_SCORECARD_POSTED = "01999991619b1180cbb223514e715a1a6b9ef6a99e8617088227fb4306e3345b"


@pytest.mark.parametrize(
    "test,families,lr",
    [
        (
            "t18",
            {
                "duty": (12, 2, 6, False),
                "correlation": (24, 0, 9, False),
                "emissions": (8, 0, 4, False),
                "job_mean_duty_difference": (1, 0, None, None),
            },
            0.58,
        ),
        (
            "t20",
            {
                "duty": (12, 2, 5, False),
                "correlation": (24, 0, 9, False),
                "emissions": (8, 4, 4, True),
                "job_mean_duty_difference": (1, 0, None, None),
                "shuffled_weight_A26": (3, 2, None, None),
                "shuffled_sd": (0, 0, None, None),
            },
            0.66,
        ),
    ],
)
def test_the_d1_scorecards_family_counts(test, families, lr):
    """Amendment A29: version 4.1's scorecards on D1, test 18's two monitor jobs, and on D1, SECOND RUN, the same bets
    unchanged on test 20's, set beside each other and not pooled. On test 18 no family counted against the model; on
    test 20 the emissions family did, 4 misses of 8 at a cutoff of 4. Every family's bets, misses, cutoff and verdict,
    every interval and every bet's inside_90, and the likelihood probability are recounted from the published files
    by the scorer's definitions (`_reuse_runs.scorecard_t17_recount`), and an in-memory copy with one duty observation
    moved outside its interval must fail the recount. Test 18's scorecard as delivered is the one whose SHA-256 issue
    71 carries, named beside its published copy in the folder's README."""
    import copy

    import _reuse_runs as rr

    card = json.loads((ROOT / "v4.1" / f"scorecard-{test}.json").read_text())
    calib = json.loads((ROOT / "v4.1" / f"scorecard-{test}.calibration.json").read_text())
    stored = {
        f["family"]: (f["bets_scored"], f["misses"], f["smallest_miss_count_under_0p05"], f["counts_against"])
        for f in card["families"]
    }
    assert stored == families
    r = rr.scorecard_t17_recount(card, calib)
    assert {f: (g["bets"], g["misses"], g["cutoff"], g["counts_against"]) for f, g in r["families"].items()} == families
    assert (r["lr_probability"], r["lr_trials"]) == (lr, 100)
    assert rr.scorecard_t17_differences(card, calib) == []
    assert card["matching_scenario"] == "actual" and card["prediction_file"] == "[local path]"
    assert card["prediction_sha256"] == POSTED_V4["v4.1"][1]["predictions-model-01-v4.1.json"]
    bad = copy.deepcopy(card)  # the negative control
    (duty,) = [s for s in bad["prediction_scores"] if s["quantity"] == "threshold_duty"]
    unit = next(o for o in duty["observations"] if o["inside_90"])
    unit["value"] = 0.99
    assert rr.scorecard_t17_differences(bad, calib) == [f"inside_90 of threshold_duty at {unit['unit']}", "family duty"]
    if test == "t18":
        readme = (ROOT / "README.md").read_text()
        row = next(line for line in readme.splitlines() if line.startswith("| `v4.1/scorecard-t18.json` |"))
        assert f"| `{T18_SCORECARD_POSTED}` | `{_sha(ROOT / 'v4.1' / 'scorecard-t18.json')}` |" in row
        assert "issues/71#issuecomment-6888107307" in readme


#: Amendment A30: version 5's four files, fixed by their digests in issue 84 before test 22's rule was written
V5 = ROOT / "v5"
V5_POSTED = {
    "sandhi-v5-bets.md": "9f17afe92a4599ed6df3cdeea1ad09aa36b1676e5fd5ed3aaf09445644a4fbf1",
    "score_sandhi_v5.py": "dba41080b7369a088de5f9bd51c6a1bc7de2b4030b8f3f7eb3e160ecbceb5241",
    "sandhi-v5-bets-direction-simulation.py": "4bd082362206bd8e80d57c30a3dcfcfdde3206d445c5d6b802d2834ac248a83c",
    "sandhi-v5-bets-direction-simulation.json": "affbbe58e661fe1c97115754b756e4a6e4568c55329f7e331237282b058e176b",
}
V5_CARD = "67c58ade421d446234ef477784c6b6a5785ab0cfd6f1cfdeafce52ec733a6d95"
#: Amendment A32: the card of test 24, the SECOND RUN, as the scorer wrote it
V5_CARD_T24 = "84398868ac2cad418e4bbd04f25e34d3a74bcad0140e831e4e27597fb3d78646"


def test_version_5_is_published_as_fixed():
    """Amendment A30, section 1: the four files of version 5 carry the digests issue 84 posted and its own
    sandhi-v5-SHA256SUMS lists, byte for byte; the cards are test 22's and (A32) test 24's as the scorer wrote
    them; the folder holds nothing else but its README, which names every digest and the issue."""
    assert _sums_of(V5 / "sandhi-v5-SHA256SUMS") == V5_POSTED
    for name, h in V5_POSTED.items():
        assert _sha(V5 / name) == h, name
    assert _sha(V5 / "sandhi-v5-card-t22.json") == V5_CARD
    assert _sha(V5 / "sandhi-v5-card-t24.json") == V5_CARD_T24
    names = {p.name for p in V5.iterdir() if p.is_file() and not archive.is_bundle(p)}
    cards = {"sandhi-v5-card-t22.json", "sandhi-v5-card-t24.json"}
    assert names == set(V5_POSTED) | cards | {"sandhi-v5-SHA256SUMS", "README.md"}
    readme = (V5 / "README.md").read_text()
    assert "[issue 84](https://github.com/dogma-guru/manacitra/issues/84)" in readme
    assert all(h in readme for h in (*V5_POSTED.values(), V5_CARD, V5_CARD_T24, _sha(V5 / "sandhi-v5-SHA256SUMS")))


def test_version_5s_worked_cases():
    """Amendment A30, section 3: the scorer's worked cases, run as the bets file gives them (`--worked-cases`; not
    `--grid`), end with exit code 0."""
    import subprocess
    import sys

    r = subprocess.run(
        [sys.executable, "-I", str(V5 / "score_sandhi_v5.py"), "--worked-cases"], capture_output=True, text=True
    )
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]


def test_version_5s_card_on_test_22():
    """Amendment A30, section 3: the words and counts finding 34 quotes, read from the card and recounted from its
    spans: ten directions within 8 degrees, the largest 3.870, mean signed -1.643; five spans' duties from 0.276 to
    0.380, mean 0.3284; the gap 0.5375 less 0.3284; the first monitor's duty 0.343; one span not read; the scan's word
    and its lines' places less 17 November's."""
    c = json.loads((V5 / "sandhi-v5-card-t22.json").read_text())
    tol = float(c["rules"]["TOL_DEG"])
    placed = [s for s in c["monitor_spans"] if s["set_against_the_scan"]]
    diffs = [p["diff_deg"] for s in placed for p in s["placed"].values() if p["direction_read"]]
    b1 = c["bet_3_1_direction"]
    assert (b1["word"], b1["comparisons"], b1["misses"], b1["counts_against"]) == ("HOLDS", 10, 0, False)
    assert len(diffs) == 10 and sum(abs(d) > tol for d in diffs) == 0 and tol == 8
    assert round(max(map(abs, diffs)), 3) == round(b1["largest_abs"], 3) == 3.870
    assert round(sum(diffs) / 10, 3) == round(b1["mean_signed"], 3) == -1.643
    read = [s["duty"] for s in c["monitor_spans"] if s["read"]]
    b2 = c["bet_3_2_duty"]
    assert (b2["word"], b2["spans"], b2["spans_outside"], b2["mean_outside"]) == ("HOLDS", 5, 0, False)
    assert (min(read), max(read), round(sum(read) / 5, 4), round(b2["mean"], 4)) == (0.276, 0.38, 0.3284, 0.3284)
    (skipped,) = [s for s in c["monitor_spans"] if not s["read"]]
    assert (skipped["job"], skipped["span"], round(skipped["separation"], 3), skipped["duty"]) == (
        "M2",
        2,
        0.508,
        0.339,
    )
    b3 = c["bet_3_3_gap"]
    assert (b3["word"], b3["counts_against"], c["rules"]["GAP_FLOOR"]) == ("HOLDS", False, "0.05")
    assert (round(b3["w"], 4), round(b3["d"], 4), round(b3["gap"], 4)) == (0.5375, 0.3284, 0.2091)
    m0 = c["section_4_M0"]
    z = [s["duty"] for s in c["m0_spans"] if s["read"]]
    assert (m0["word"], m0["m0_spans_read"], round(sum(z) / 3, 3), round(m0["Z"], 3)) == (
        "NEAR THE MONITORS",
        3,
        0.343,
        0.343,
    )
    assert (round(m0["Z_less_d"], 4), round(m0["w_less_Z"], 4)) == (0.0146, 0.1945)
    s = c["scan"]
    assert (s["job_id"], s["package_word"], s["high_line"]) == (
        "dci4t7cf4m3s73ccqssg",
        "TWO FIXED FREQUENCIES",
        "Delta0 - delta",
    )
    assert (round(s["high_less_17_nov"], 1), round(s["low_less_17_nov"], 1)) == (-27.9, -29.2)
    assert c["stamps"]["changes_utc"] == ["2026-12-17T20:45:19+00:00"]


def test_version_4_1s_scorecard_on_test_22():
    """Amendment A30, section 3: version 4.1's scorecard on test 22's two monitors after the scan (the outcomes version
    5 carries), recounted by the scorer's definitions as test 20's was: duty 0 misses of 12, correlation 0 of 24,
    emissions 7 of 8 at a cutoff of 4. These are version 4.1's words, not version 5's. Its local paths are written
    "[local path]", eight times, and the folder's README names the delivered and published digests."""
    import _reuse_runs as rr

    card = json.loads((ROOT / "v4.1" / "scorecard-v41-t22.json").read_text())
    calib = json.loads((ROOT / "v4.1" / "scorecard-v41-t22.calibration.json").read_text())
    families = {
        "duty": (12, 0, 6, False),
        "correlation": (24, 0, 9, False),
        "emissions": (8, 7, 4, True),
        "job_mean_duty_difference": (1, 0, None, None),
    }
    stored = {
        f["family"]: (f["bets_scored"], f["misses"], f["smallest_miss_count_under_0p05"], f["counts_against"])
        for f in card["families"]
    }
    assert stored == families
    r = rr.scorecard_t17_recount(card, calib)
    assert {f: (g["bets"], g["misses"], g["cutoff"], g["counts_against"]) for f, g in r["families"].items()} == families
    assert rr.scorecard_t17_differences(card, calib) == []
    assert card["prediction_sha256"] == POSTED_V4["v4.1"][1]["predictions-model-01-v4.1.json"]
    assert (ROOT / "v4.1" / "scorecard-v41-t22.json").read_text().count('"[local path]"') == 8


def test_version_5s_card_on_test_24():
    """Amendment A32: the words and counts finding 36 quotes, read from test 24's card and recounted from its spans:
    twelve directions within 8 degrees, the largest 4.455, mean signed -0.177; six spans' duties from 0.247 to 0.341,
    mean 0.3103; the gap 0.5474 less 0.3103; the first monitor's duty 0.314; every span read."""
    c = json.loads((V5 / "sandhi-v5-card-t24.json").read_text())
    tol = float(c["rules"]["TOL_DEG"])
    assert c["rules"] == json.loads((V5 / "sandhi-v5-card-t22.json").read_text())["rules"]
    spans = c["monitor_spans"]
    assert len(spans) == 6 and all(s["read"] and s["set_against_the_scan"] for s in spans)
    diffs = [p["diff_deg"] for s in spans for p in s["placed"].values() if p["direction_read"]]
    b1 = c["bet_3_1_direction"]
    assert (b1["word"], b1["comparisons"], b1["misses"], b1["counts_against"]) == ("HOLDS", 12, 0, False)
    assert len(diffs) == 12 and sum(abs(d) > tol for d in diffs) == 0 and tol == 8
    assert round(max(map(abs, diffs)), 3) == round(b1["largest_abs"], 3) == 4.455
    assert round(sum(diffs) / 12, 3) == round(b1["mean_signed"], 3) == -0.177
    duties = [s["duty"] for s in spans]
    b2 = c["bet_3_2_duty"]
    assert (b2["word"], b2["spans"], b2["spans_outside"], b2["mean_outside"]) == ("HOLDS", 6, 0, False)
    assert (min(duties), max(duties), round(sum(duties) / 6, 4)) == (0.247, 0.341, 0.3103)
    b3 = c["bet_3_3_gap"]
    assert (b3["word"], b3["counts_against"]) == ("HOLDS", False)
    assert (round(b3["w"], 4), round(b3["d"], 4), round(b3["gap"], 4)) == (0.5474, 0.3103, 0.2371)
    m0 = c["section_4_M0"]
    z = [s["duty"] for s in c["m0_spans"] if s["read"]]
    assert (m0["word"], len(z), round(sum(z) / 3, 3), round(m0["Z"], 3)) == ("NEAR THE MONITORS", 3, 0.314, 0.314)
    s = c["scan"]
    assert (s["job_id"], s["package_word"], s["high_line"]) == (
        "dcrhtv7qvvas73arjuj0",
        "TWO FIXED FREQUENCIES",
        "Delta0 - delta",
    )
    assert (round(s["y_apart"], 3), round(s["high_angle"], 1), round(s["chi2_per_dof"], 2)) == (0.836, 69.0, 10.59)
    assert c["stamps"]["changes_utc"] == ["2027-01-01T03:41:46+00:00"]


def test_version_4_1s_scorecard_on_test_24():
    """Amendment A32: version 4.1's scorecard on test 24's two monitors after the scan, recounted by the scorer's
    definitions as test 22's was: duty 0 misses of 12 at a cutoff of 5, correlation 0 of 24 at 9, emissions 2 of 8 at 4.
    These are version 4.1's words, not version 5's. Its local paths are written "[local path]", eight times."""
    import _reuse_runs as rr

    card = json.loads((ROOT / "v4.1" / "scorecard-v41-t24.json").read_text())
    calib = json.loads((ROOT / "v4.1" / "scorecard-v41-t24.calibration.json").read_text())
    families = {
        "duty": (12, 0, 5, False),
        "correlation": (24, 0, 9, False),
        "emissions": (8, 2, 4, False),
        "job_mean_duty_difference": (1, 0, None, None),
    }
    stored = {
        f["family"]: (f["bets_scored"], f["misses"], f["smallest_miss_count_under_0p05"], f["counts_against"])
        for f in card["families"]
    }
    assert stored == families
    r = rr.scorecard_t17_recount(card, calib)
    assert {f: (g["bets"], g["misses"], g["cutoff"], g["counts_against"]) for f, g in r["families"].items()} == families
    assert rr.scorecard_t17_differences(card, calib) == []
    assert card["prediction_sha256"] == POSTED_V4["v4.1"][1]["predictions-model-01-v4.1.json"]
    assert (ROOT / "v4.1" / "scorecard-v41-t24.json").read_text().count('"[local path]"') == 8


SHOTS = os.environ.get("MANACITRA_SHOTS")


@pytest.mark.skipif(not SHOTS, reason="needs the tests' per-shot arrays, which are not published (MANACITRA_SHOTS)")
@pytest.mark.parametrize("test,record", [("t22", "t22-sixth-date"), ("t24", "t24-seventh-date")])
def test_version_5s_scorer_reruns(test, record, tmp_path):
    """Amendment A30, section 3, and A32: with a test's three monitors' per-shot arrays (named by SHA-256 in the
    record), the scorer run by the rule's command on the inputs written back from the record, against the package at
    the commit given (MANACITRA_V5_SRC, the src/ folder of a checkout at v0.11.0; else this checkout's), writes the
    published card. Each array is checked against its digest first."""
    import shutil
    import subprocess
    import sys

    import _reuse_runs as rr

    rec = archive.load(f"ibm_fez/{record}.json")
    arrays = {a["file"]: a["sha256"] for a in rec["meta"]["arrays_not_published"]}
    for j in (1, 3, 4):
        name = f"shots-{test}-job{j}.npz"
        path = Path(SHOTS) / name
        if not path.exists():
            pytest.skip(f"{name} is not in MANACITRA_SHOTS")
        assert _sha(path) == arrays[name]
        shutil.copy(path, tmp_path / name)
    rr.t22_scorer_inputs(rec, tmp_path, test)
    shutil.copy(V5 / "score_sandhi_v5.py", tmp_path)
    src = os.environ.get("MANACITRA_V5_SRC") or str(Path(archive.__file__).resolve().parents[1])
    cmd = [sys.executable, "-I", "score_sandhi_v5.py", "--src", src, "--stamps", f"stamps-{test}.json"]
    cmd += ["--out", "card.json", "--scan", f"counts-{test}-job2.json", f"fits-{test}-job2.json", "--scan-job", "2"]
    cmd += [
        "--m1",
        f"counts-{test}-job3.json",
        f"shots-{test}-job3.npz",
        "--m2",
        f"counts-{test}-job4.json",
        f"shots-{test}-job4.npz",
    ]
    cmd += ["--m0", f"counts-{test}-job1.json", f"shots-{test}-job1.npz"]
    r = subprocess.run(cmd, cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    got = json.loads((tmp_path / "card.json").read_text())
    want = json.loads((V5 / f"sandhi-v5-card-{test}.json").read_text())
    got.pop("versions"), want.pop("versions")
    assert got == want
