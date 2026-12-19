# Copyright 2026 Dogma LLC
# SPDX-License-Identifier: Apache-2.0
"""Test 23 (finding 35, Amendment A31): the posted files against their digests, and analyse_t23.py run by the rule's
command on the two counts files written back from the record and on the rehearsal's made-up job, each card compared
with its published one, the versions aside, as the rule's section 11 compares them."""

import hashlib
import json
import math
import subprocess
import sys

import pytest

from manacitra import archive

try:
    DATA = archive.data_dir()
except archive.DataNotFound as e:
    pytest.skip(f"needs the dataset: {e}", allow_module_level=True)

RECORD = "ibm_fez/t23-asymmetry-and-hadamard.json"
SCRIPT = DATA / "ibm_fez" / "analyse_t23.py"
POSTED = {  # issue 86 (the rule and the script) and the rule's section 2 (the script and the rehearsal's two files)
    DATA / "ibm_fez" / "t23-rule.md": "54e5e183da417ed5c4b3c80c7ef8237f7942b2a9007f9a72d0adcd2819abf690",
    SCRIPT: "4e18c4dae77986895dd9735e887a71df17965bbeb35c94239e4837a54e3f6be9",
    DATA
    / "desk"
    / "t23"
    / "t23-rehearsal-input.json": "250209aad57e12c9065cef63a400dfd73064fe7ac29854349f4861105a42cf63",
    DATA
    / "desk"
    / "t23"
    / "t23-rehearsal-expected.json": "b11e848cae5b661df3c2f355eae350a9240ab56ff0153bb003066f8dc85af496",
}


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _record() -> dict:
    return archive.load(RECORD)


def _differences(mine, theirs, where=""):
    """Every word and whole number the same, every other number within one part in a thousand million (section 11)."""
    if isinstance(theirs, dict):
        if not isinstance(mine, dict) or set(mine) != set(theirs):
            return [f"{where}: keys differ"]
        return [d for k in theirs for d in _differences(mine[k], theirs[k], f"{where}/{k}")]
    if isinstance(theirs, list):
        if not isinstance(mine, list) or len(mine) != len(theirs):
            return [f"{where}: lengths differ"]
        return [d for i, (m, t) in enumerate(zip(mine, theirs)) for d in _differences(m, t, f"{where}[{i}]")]
    if isinstance(theirs, float) or isinstance(mine, float):
        ok = isinstance(mine, (int, float)) and math.isclose(mine, theirs, rel_tol=1e-9, abs_tol=0.0)
        return [] if ok else [f"{where}: {mine!r} against {theirs!r}"]
    return [] if mine == theirs and type(mine) is type(theirs) else [f"{where}: {mine!r} against {theirs!r}"]


def _run(counts_path, card_path):
    r = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), str(counts_path), str(card_path)],
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert r.returncode == 0, r.stdout + r.stderr
    card = json.loads(card_path.read_text())
    card.pop("versions")
    return card


def test_the_posted_files_are_unchanged():
    for path, digest in POSTED.items():
        assert _sha(path.read_bytes()) == digest, path.name
    m = _record()["meta"]
    assert (m["rule"]["sha256"], m["rule"]["analysis"]["sha256"]) == (
        POSTED[DATA / "ibm_fez" / "t23-rule.md"],
        POSTED[SCRIPT],
    )
    assert m["rule"]["posted"]["issue"] == 86 and m["rule"]["analysis"]["posted_in_issue"] == 86
    beside = {f["published"]: f["sha256"] for f in m["files_beside"]}
    for name in (
        "ibm_fez/desk-check-t23-mantri.py",
        "ibm_fez/desk-check-t23-mantri.out.txt",
        "desk/t23/make_rehearsal_t23.py",
    ):
        assert _sha((DATA / name).read_bytes()) == beside[name], name


@pytest.mark.parametrize("job", ["A", "B"])
def test_the_script_gives_each_published_card(job, tmp_path):
    rec = _record()
    c = rec["counts_files"][job]
    text = json.dumps(c["content"], indent=1)
    assert _sha(text.encode()) == c["sha256"]  # written back byte for byte, as the hand-back's SHA256SUMS gives it
    assert {s["file"]: s["sha256"] for s in rec["meta"]["sources"]}[c["file"]] == c["sha256"]
    path = tmp_path / c["file"]
    path.write_text(text)
    mine = _run(path, tmp_path / f"card-t23-job{job}.json")
    published = dict(rec["archived"]["cards"][job])
    published.pop("versions")
    assert not _differences(mine, published), _differences(mine, published)[:10]


def test_the_script_gives_the_rehearsal_card(tmp_path):
    mine = _run(DATA / "desk" / "t23" / "t23-rehearsal-input.json", tmp_path / "OUT.json")
    expected = json.loads((DATA / "desk" / "t23" / "t23-rehearsal-expected.json").read_text())
    expected.pop("versions")
    assert not _differences(mine, expected), _differences(mine, expected)[:10]


def test_importing_the_script_writes_nothing_under_data(monkeypatch):
    """With bytecode writing on, as on CI, the import leaves no file under data/, so data/SHA256SUMS still matches."""
    from _reproduce import analyse_t23_module

    monkeypatch.setattr(sys, "dont_write_bytecode", False)
    before = {p for p in DATA.rglob("*")}
    mod = analyse_t23_module()
    assert callable(mod.analyse) and callable(mod.spearman)
    assert {p for p in DATA.rglob("*")} == before
    assert sys.dont_write_bytecode is False  # put back as it was


def test_section_8_item_6_from_the_two_cards():
    """The runner's choice under section 9: the script's own rank correlation of job A's b with job B's, and of the
    residuals, over the qubits read in both, in rising order, from the cards' rows."""
    from _reproduce import analyse_t23_module

    rec = _record()
    mod = analyse_t23_module()
    ra = {r["qubit"]: r for r in rec["archived"]["cards"]["A"]["per_qubit"]}
    rb = {r["qubit"]: r for r in rec["archived"]["cards"]["B"]["per_qubit"]}
    qs = sorted(set(ra) & set(rb))
    item = rec["archived"]["run_analysis"]["item_6"]
    assert item["n_qubits"] == len(qs) == 156
    for key, field in (("spearman_b_A_with_b_B", "b"), ("spearman_residual_A_with_residual_B", "residual")):
        got = mod.spearman([ra[q][field] for q in qs], [rb[q][field] for q in qs])
        assert math.isclose(got, item[key], rel_tol=1e-12), key
