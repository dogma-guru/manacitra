# Copyright 2026 Dogma LLC
# SPDX-License-Identifier: Apache-2.0
"""Make the README's and the long documentation's twelve diagrams from the data in data/, as SVG with a PNG fallback.

    python docs/make_diagrams.py [--out docs/diagrams]

1. kept-share.svg   the kept share in one picture: two circuits, their ideal outcomes, one good and one poor pair
2. chip-map.svg     ibm_fez's coupling map, the 27 pairs coloured by kept share, beside the published error rates;
                    chip-map-table.md, the same values as a table
3. three-checks.svg the three checks behind the map's verdict on ibm_fez: halves, circuit A against B, k against x
4. pipeline.svg     map, verdict, pick, run
5. payoff.svg       workload fidelity against the prior kept share, with the two picks of 8 marked
6. sealed-prediction.svg   how to check a sealed prediction: seal, run, reveal, verify
7. kickoff.svg      how a result was made: brief, sealed predictions, go, run, hand-back, independent check, scorecard
8. whole-chip-days.svg   Kickoff 35: all of ibm_fez's couplers on three days, shaded by rank, beside the published score
9. map-explainer.svg     how the map works in one picture, for docs/index.md: circuits, levels, k, the chip, the checks
10. reuse-wait.svg       Kickoff 47 (finding 13): XOR_5's reuse circuit without and with refocusing; qubit 143's Ramsey
                         and echo curves, with the fit of one steady offset drawn as a fit
11. wait-test-hardware.svg  Kickoff 48 (finding 14): the wait test's F on five chains without and with refocusing,
                         with the value predicted from each waiting qubit's Ramsey loss; four qubits' Ramsey curves
12. phase-sweep.svg      Kickoff 52 (finding 18): on qubit 144, the wait test's F and the idle- and active-neighbour
                         Ramseys' kept share against a known phase swept all the way round, each with its fit

Colours: one sequential blue ramp for magnitude; two categorical slots for the two picks; text in ink, never in a
series colour. Diagrams 8 and 9 draw thin lines across the whole chip, so they use the ramp without its lightest step
(MAP_RAMP), which keeps every shade at 2:1 contrast or more against the surface. The figures carry their own light
surface so they read on light and dark pages alike.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import patheffects  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

from manacitra import archive  # noqa: E402
from manacitra.circuits import CIRCUITS, GAP  # noqa: E402
from manacitra.layout import pick_pairs  # noqa: E402
from manacitra.report import heavy_hex_coordinates  # noqa: E402

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
MUTED = "#8a8985"
GRID = "#e4e3df"
SERIES_1 = "#2a78d6"  # categorical slot 1: blue
SERIES_2 = "#eb6834"  # categorical slot 2: orange
RAMP = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]
SEQ = LinearSegmentedColormap.from_list("manacitra_blue", RAMP)
MAP_RAMP = RAMP[2:]
MAP_SEQ = LinearSegmentedColormap.from_list("manacitra_map", MAP_RAMP)
HALO = [patheffects.withStroke(linewidth=3, foreground=SURFACE)]

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "text.color": INK,
        "axes.labelcolor": INK_2,
        "axes.edgecolor": MUTED,
        "xtick.color": INK_2,
        "ytick.color": INK_2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "svg.hashsalt": "manacitra",
        "svg.fonttype": "none",
    }
)


def save(fig, out: Path, name: str):
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    fig.savefig(out / f"{name}.png", bbox_inches="tight", dpi=160, metadata={"Software": None})
    plt.close(fig)


# --------------------------------------------------------------------------- 1. the kept share
def circuit_sketch(ax, x0, y0, title, angle_colour):
    """Two qubit lines, three CZ, single-qubit boxes between them; the boxes are where the two variants differ."""
    w = 4.6
    for dy in (0.0, -0.7):
        ax.plot([x0, x0 + w], [y0 + dy, y0 + dy], color=MUTED, lw=1.2)
    ax.text(x0 - 0.15, y0, "q₀", ha="right", va="center", color=INK_2, fontsize=9)
    ax.text(x0 - 0.15, y0 - 0.7, "q₁", ha="right", va="center", color=INK_2, fontsize=9)
    xs_box = [x0 + 0.35, x0 + 1.55, x0 + 2.75, x0 + 3.95]
    xs_cz = [x0 + 1.05, x0 + 2.25, x0 + 3.45]
    for xb in xs_box:
        for dy in (0.0, -0.7):
            ax.add_patch(
                FancyBboxPatch(
                    (xb - 0.22, y0 + dy - 0.17),
                    0.44,
                    0.34,
                    boxstyle="round,pad=0.01,rounding_size=0.06",
                    fc=angle_colour,
                    ec="none",
                    zorder=3,
                )
            )
    for xc in xs_cz:
        ax.plot([xc, xc], [y0, y0 - 0.7], color=INK, lw=1.4, zorder=3)
        for dy in (0.0, -0.7):
            ax.plot(xc, y0 + dy, "o", color=INK, ms=5, zorder=4)
    ax.text(x0, y0 + 0.45, title, ha="left", va="bottom", fontsize=10, color=INK)


def diagram_kept_share(out: Path):
    run = archive.load("ibm_fez/k31-map.json")
    an = archive.map_from_record(run)
    P = archive.p11_table(run)
    order = run["order"]
    no = np.mean([P[i] for i, lbl in enumerate(order) if lbl == "A no"], axis=0)
    off = np.mean([P[i] for i, lbl in enumerate(order) if lbl == "A off"], axis=0)
    kA = np.array(an["kA"])
    good, poor = int(np.argmax(kA)), int(np.argmin(kA))
    pairs = run["pairs"]

    fig = plt.figure(figsize=(10.5, 4.4))
    ax0 = fig.add_axes([0.0, 0.0, 0.42, 1.0])
    ax0.set_xlim(-0.6, 5.2)
    ax0.set_ylim(-3.2, 1.6)
    ax0.axis("off")
    circuit_sketch(ax0, 0.2, 0.7, "circuit A, no offset", RAMP[1])
    circuit_sketch(ax0, 0.2, -1.6, "circuit A, offset", RAMP[3])
    ax0.text(
        0.2,
        -2.85,
        "The same three CZ gates (black). Only the single-qubit\nangles (boxes) differ between the two.",
        fontsize=9,
        color=INK_2,
        va="top",
    )

    ax = fig.add_axes([0.50, 0.17, 0.48, 0.70])
    cols = [
        ("ideal\n(exact model)", CIRCUITS["A"].ideal_no, CIRCUITS["A"].ideal_off, None),
        (f"pair {pairs[good]}\nkept most", no[good], off[good], kA[good]),
        (f"pair {pairs[poor]}\nkept least", no[poor], off[poor], kA[poor]),
    ]
    for i, (_name, pn, po, k) in enumerate(cols):
        ax.plot([i, i], [pn, po], color=MUTED, lw=2, zorder=1)
        ax.plot(i, pn, "o", ms=9, color=RAMP[1], mec=SURFACE, mew=2, zorder=3)
        ax.plot(i, po, "o", ms=9, color=RAMP[3], mec=SURFACE, mew=2, zorder=3)
        ax.text(i + 0.1, po + 0.002, f"offset {po:.3f}", va="bottom", fontsize=8.5, color=INK_2)
        ax.text(i + 0.1, pn - 0.002, f"no offset {pn:.3f}", va="top", fontsize=8.5, color=INK_2)
        label = f"gap {po - pn:+.3f}" if k is None else f"gap {po - pn:+.3f},  k = {k:.2f}"
        ax.text(i, max(po, pn) + 0.012, label, ha="center", va="bottom", fontsize=9.5, color=INK)
    ax.set_xticks(range(3), [c[0] for c in cols])
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.5, 2.8)
    ax.set_ylim(0.80, 1.035)
    ax.set_ylabel("P(11), the share of shots reading 11")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    fig.text(
        0.50,
        0.94,
        f"k = measured gap ÷ ideal gap ({GAP['A']}). ibm_fez, 5 October 2026, 32,000 shots per variant per pair.",
        fontsize=9,
        color=INK_2,
    )
    save(fig, out, "kept-share")


# --------------------------------------------------------------------------- 2. the chip map
def diagram_chip_map(out: Path):
    run = archive.load("ibm_fez/k31-map.json")
    edges = [tuple(e) for e in archive.load("ibm_fez/coupling-map.json")["edges"]]
    an = archive.map_from_record(run)
    pairs = [tuple(p) for p in run["pairs"]]
    k = dict(zip(pairs, an["kA"]))
    x = {tuple(r["pair"]): r["x"] for r in run["published_at_submission"]}
    coords = heavy_hex_coordinates(edges)

    fig = plt.figure(figsize=(11, 5.6))
    ax1 = fig.add_axes([0.0, 0.08, 0.62, 0.82])
    ax2 = fig.add_axes([0.66, 0.30, 0.33, 0.45])

    rank_k = {p: i + 1 for i, p in enumerate(sorted(pairs, key=lambda p: -k[p]))}
    rank_x = {p: i + 1 for i, p in enumerate(sorted(pairs, key=lambda p: x[p]))}

    def draw(ax, values, invert, lw, ranks=None):
        """Two cues for each pair's value: the shade, and the line's width (thicker is better); `ranks` adds each
        pair's rank as a number beside it, so the figure reads without colour against the table."""
        lo, hi = min(values.values()), max(values.values())
        for a, b in edges:
            (x0, y0), (x1, y1) = coords[a], coords[b]
            ax.plot([x0, x1], [y0, y1], color=GRID, lw=1.0, zorder=1)
        for (a, b), v in values.items():
            t = (v - lo) / (hi - lo)
            t = 1 - t if invert else t
            (x0, y0), (x1, y1) = coords[a], coords[b]
            ax.plot(
                [x0, x1],
                [y0, y1],
                color=SEQ(0.12 + 0.88 * t),
                lw=lw * (0.35 + 0.65 * t),
                solid_capstyle="round",
                zorder=2,
            )
            if ranks:
                ax.annotate(
                    str(ranks[(a, b)]),
                    ((x0 + x1) / 2, (y0 + y1) / 2),
                    xytext=(7, 0) if x0 == x1 else (0, 7),
                    textcoords="offset points",
                    ha="left" if x0 == x1 else "center",
                    va="center" if x0 == x1 else "baseline",
                    fontsize=7,
                    color=INK,
                    zorder=4,
                    path_effects=[patheffects.withStroke(linewidth=2.5, foreground=SURFACE)],
                )
        ax.scatter([c[0] for c in coords.values()], [c[1] for c in coords.values()], s=4, color=MUTED, zorder=3, lw=0)
        ax.set_aspect("equal")
        ax.axis("off")
        return lo, hi

    lo, hi = draw(ax1, k, False, 7.5, rank_k)
    ax1.set_title(
        "The map: each measured pair's kept share k (numbers: rank, 1 = kept most)", loc="left", fontsize=11, color=INK
    )
    xlo, xhi = draw(ax2, x, True, 4.5)
    ax2.set_title("The published error rates for the same pairs", loc="left", fontsize=9.5, color=INK)

    cax = fig.add_axes([0.08, 0.06, 0.40, 0.025])
    cb = fig.colorbar(
        plt.cm.ScalarMappable(norm=matplotlib.colors.Normalize(0.12, 1.0), cmap=SEQ), cax=cax, orientation="horizontal"
    )
    cb.set_ticks([0.12, 1.0], labels=[f"kept least\n(k = {lo:.2f})", f"kept most\n(k = {hi:.2f})"])
    cb.outline.set_visible(False)
    cax2 = fig.add_axes([0.69, 0.22, 0.27, 0.02])
    cb2 = fig.colorbar(
        plt.cm.ScalarMappable(norm=matplotlib.colors.Normalize(0.12, 1.0), cmap=SEQ), cax=cax2, orientation="horizontal"
    )
    cb2.set_ticks([0.12, 1.0], labels=[f"highest error\n(x = {xhi:.3f})", f"lowest error\n(x = {xlo:.3f})"])
    cb2.outline.set_visible(False)
    cb2.ax.tick_params(labelsize=8.5)
    fig.text(
        0.0,
        0.97,
        "ibm_fez, 27 pairs, 5 October 2026 (12:37 UTC). Grey: couplers not measured in this run.",
        fontsize=9,
        color=INK_2,
    )
    fig.text(
        0.66,
        0.12,
        "Dark and thick mean better on both maps. Read side by\n"
        "side, the two maps order the pairs differently\n(r = −0.18 between k and x on this run).\n"
        "Every pair's k, x and ranks: chip-map-table.md.",
        fontsize=8.5,
        color=INK_2,
        va="top",
    )
    save(fig, out, "chip-map")
    rows = [
        "# The chip map, pair by pair",
        "",
        "The values behind diagram 2 (`chip-map.svg`): ibm_fez, Kickoff 31, 5 October 2026, 12:37 UTC. k is the kept",
        "share on circuit A; x is IBM's published score at submission (the pair's two-qubit error plus both readout",
        "errors). Rank by k: 1 kept the most (the number beside each pair in the figure). Rank by x: 1 has the lowest",
        "published error. Generated by `docs/make_diagrams.py` from `data/ibm_fez/k31-map.json`.",
        "",
        "| rank by k | pair | k | x | rank by x |",
        "|---|---|---|---|---|",
    ]
    for p in sorted(pairs, key=lambda p: rank_k[p]):
        rows.append(f"| {rank_k[p]} | {p[0]}-{p[1]} | {k[p]:.3f} | {x[p]:.4f} | {rank_x[p]} |")
    (out / "chip-map-table.md").write_text("\n".join(rows) + "\n")


# --------------------------------------------------------------------------- 3. the three checks
def diagram_three_checks(out: Path):
    """Kickoff 31 on ibm_fez, the map rule's three checks as three scatters, each with its r against its threshold."""
    from manacitra import verdicts as V
    from manacitra.stats import format_p

    run = archive.load("ibm_fez/k31-map.json")
    an = archive.map_from_record(run)
    pairs = [tuple(p) for p in run["pairs"]]
    xpub = {tuple(r["pair"]): r["x"] for r in run["published_at_submission"]}
    x = np.array([xpub[p] for p in pairs])
    kA, kB = np.array(an["kA"]), np.array(an["kB"])
    h1, h2 = np.array(an["kA_half1"]), np.array(an["kA_half2"])
    cond, v = an["verdict"]["conditions"], an["verdict"]["verdict"]
    copies = sum(1 for i in run["halves"]["A"][0] if run["order"][i - 1] == "A no")
    shots_half = copies * run["meta"]["shots_per_circuit"]

    def minus(t):
        return t.replace("-", "−")

    def r2(val):
        return minus(f"{val:.2f}")

    fig, axs = plt.subplots(1, 3, figsize=(11.5, 4.7))
    fig.subplots_adjust(wspace=0.42, top=0.66, bottom=0.14)

    def dots(ax, xv, yv):
        ax.scatter(xv, yv, s=42, color=SERIES_1, edgecolor=SURFACE, linewidth=1.2, zorder=3)
        ax.grid(True, color=GRID, lw=0.8)
        ax.set_axisbelow(True)

    def check(ax, title, text, ok):
        ax.set_title(title, loc="left", pad=40, fontsize=11.5)
        ax.text(
            0.0,
            1.03,
            ("passes   " if ok else "fails   ") + text,
            transform=ax.transAxes,
            fontsize=9.5,
            color=INK,
            va="bottom",
            linespacing=1.4,
        )

    a = axs[0]
    dots(a, h1, h2)
    lim = (min(h1.min(), h2.min()) - 0.05, max(h1.max(), h2.max()) + 0.05)
    a.plot(lim, lim, color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1)
    a.set_xlim(lim)
    a.set_ylim(lim)
    a.set_xlabel("k from half 1 of the runs")
    a.set_ylabel("k from half 2 of the runs")
    a.text(
        0.03,
        0.97,
        "dashed: the same k\nin both halves",
        transform=a.transAxes,
        ha="left",
        va="top",
        fontsize=8.5,
        color=INK_2,
    )
    check(
        a,
        "1  Does it repeat?",
        f"r = {r2(an['S1']['r_split_A']['pearson'])}  (needs ≥ {V.MAP_REPEAT_AT_LEAST:g})",
        cond["r_split >= 0.5"],
    )

    a = axs[1]
    dots(a, kA, kB)
    a.set_xlabel("k on circuit A")
    a.set_ylabel(f"k on circuit B (gap {GAP['B']:.3f})")
    p = format_p(an["S2"]["p_one_sided"], an["n_permutations"]).split(" (")[0]
    check(
        a,
        "2  Does it carry over?",
        f"r = {r2(an['S2']['r_AB']['pearson'])}, {p}\n(needs ≥ {V.MAP_TRANSFER_AT_LEAST:g} with p < {V.MAP_P_BELOW:g})",
        cond["r_AB >= 0.4 with p < 0.05"],
    )

    a = axs[2]
    dots(a, x, kA)
    a.set_xlabel("published error score x (IBM; lower is better)")
    a.set_ylabel("k on circuit A")
    a.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(4))
    check(
        a,
        "3  Is it already in x?",
        f"r = {r2(an['S3']['r_Ax']['pearson'])}  (needs |r| < {V.MAP_SCORE_EXPLAINS:g})\n"
        f"and A↔B with x removed: r = {r2(an['S3']['r_AB_given_x'])}  (needs ≥ {V.MAP_PARTIAL_AT_LEAST:g})",
        cond["|r_Ax| < 0.5"] and cond["r_AB.x >= 0.3"],
    )

    t = run["meta"]["utc"]
    when = (np.datetime64(t.rstrip("Z")) + np.timedelta64(30, "s")).astype("datetime64[m]").item()
    fig.text(
        0.0,
        0.975,
        f"The three checks behind the verdict. ibm_fez, Kickoff 31: {v}",
        fontsize=13.5,
        weight="bold",
        color=INK,
    )
    fig.text(
        0.0,
        0.905,
        f"Each dot is one of the {len(pairs)} pairs, {when.day} {when:%B %Y}, {when:%H:%M} UTC. Half 1 is the outer "
        f"copies of circuit A in the run order, half 2 the inner ones\n({shots_half:,} shots per variant per pair "
        f"each). {v}: the map repeats, carries over to a second circuit, and is not already in x.",
        fontsize=9.5,
        color=INK_2,
        va="top",
        linespacing=1.4,
    )
    save(fig, out, "three-checks")


# --------------------------------------------------------------------------- 4. the pipeline
def diagram_pipeline(out: Path):
    fig, ax = plt.subplots(figsize=(11, 3.9))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 3.9)
    ax.axis("off")
    boxes = [
        ("Map", "16 short circuits on non-\noverlapping pairs at once", "k per pair: how much of\na known gap it kept"),
        (
            "Verdict",
            "k from two circuits,\nsplit halves, published x",
            "NOISE / REDUNDANT /\nDIAGNOSTIC / MAP PRESENT\n/ NOT SETTLED",
        ),
        ("Pick", "the map (and, for\ncomparison, x)", "the n pairs closest to\nk = 1; verdict not checked"),
        ("Run (yours)", "your own job, run by\nyou on the picked pairs", "not run by Manacitra"),
    ]
    w, h, gap, y = 2.2, 1.25, 0.55, 1.15
    for i, (name, inp, outp) in enumerate(boxes):
        x0 = 0.25 + i * (w + gap)
        yours = name.startswith("Run")
        ax.add_patch(
            FancyBboxPatch(
                (x0, y),
                w,
                h,
                boxstyle="round,pad=0.02,rounding_size=0.12",
                fc=SURFACE if yours else "#eef4fc",
                ec=RAMP[3],
                lw=1.2,
                ls=(0, (4, 3)) if yours else "-",
            )
        )
        ax.text(x0 + w / 2, y + h - 0.22, name, ha="center", va="top", fontsize=12, color=INK, weight="bold")
        ax.text(x0 + w / 2, y + 0.18, f"out: {outp}", ha="center", va="bottom", fontsize=8.3, color=INK_2)
        ax.text(x0 + w / 2, y - 0.12, f"in: {inp}", ha="center", va="top", fontsize=8.3, color=INK_2)
        if i < 3:
            ax.add_patch(
                FancyArrowPatch(
                    (x0 + w + 0.04, y + h / 2),
                    (x0 + w + gap - 0.04, y + h / 2),
                    arrowstyle="-|>",
                    mutation_scale=14,
                    color=INK_2,
                    lw=1.2,
                )
            )
    ax.add_patch(Rectangle((0.25, 3.05), 4 * w + 3 * gap, 0.62, fc="none", ec=MUTED, lw=1, ls=(0, (4, 3))))
    ax.text(
        0.37,
        3.36,
        "In the author's use, by the author's dated records (not part of this release): the rules and a set of\n"
        "predictions were written down, hashed and sealed before each map job was sent.",
        fontsize=8.6,
        color=INK_2,
        va="center",
    )
    ax.add_patch(
        FancyArrowPatch(
            (0.25 + w / 2, 3.05),
            (0.25 + w / 2, y + h + 0.03),
            arrowstyle="-|>",
            mutation_scale=12,
            color=MUTED,
            lw=1,
            ls=(0, (4, 3)),
        )
    )
    ax.text(
        0.25,
        0.1,
        "Persistence (how long a map lasts) is a fifth step: on ibm_fez a whole-chip map held for two days "
        "(finding 7); beyond that is open.",
        fontsize=8.6,
        color=MUTED,
    )
    save(fig, out, "pipeline")


# --------------------------------------------------------------------------- 5. the payoff
def diagram_payoff(out: Path):
    fez = archive.fez_or_kingston("ibm_fez")
    k31, k32, k33 = fez["k31-map"], fez["k32-isolation"], fez["k33-payoff"]
    prior = archive.isolation_analysis(k32, k31["pairs"], k31["archived"]["analysis"]["kA"])
    k_prior = np.array(prior["kD_all27"])
    pay = archive.payoff_from_record(k33, k_prior, prior["L_D_all27"], archive.workload_ideal())
    W = np.array(pay["W"])
    x = [r["x"] for r in k33["published_at_submission"]]
    by_k, by_x = set(pick_pairs(k_prior, 8)), set(pick_pairs(x, 8, highest=False))
    err_k = 1 - W[list(by_k)].mean()
    err_x = 1 - W[list(by_x)].mean()
    less = 100 * (1 - err_k / err_x)

    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    others = [i for i in range(len(W)) if i not in by_k | by_x]
    ax.scatter(k_prior[others], W[others], s=46, color="#c3c2b7", ec=SURFACE, lw=1.5, zorder=2, label="other pairs")
    ks = sorted(by_k)
    ax.scatter(k_prior[ks], W[ks], s=70, color=SERIES_1, ec=SURFACE, lw=1.5, zorder=3, label="top 8 by the map")
    xs = sorted(by_x)
    ax.scatter(
        k_prior[xs], W[xs], s=150, facecolor="none", ec=SERIES_2, lw=2, zorder=4, label="top 8 by published error rates"
    )
    ax.axhline(1 - err_k, color=SERIES_1, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.axhline(1 - err_x, color=SERIES_2, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.text(0.47, 1 - err_k + 0.00015, f"map's pick: mean error {err_k:.4f}", fontsize=8.5, color=INK_2, va="bottom")
    ax.text(
        0.47, 1 - err_x + 0.00015, f"published pick: mean error {err_x:.4f}", fontsize=8.5, color=INK_2, va="bottom"
    )
    ax.set_xlabel("kept share k, measured two hours before (Kickoff 32's run)")
    ax.set_ylabel("workload fidelity W (8 random 9-CZ circuits)")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    ax.set_title(
        f"Choosing by the map: {less:.1f}% less error than choosing by the published rates",
        loc="left",
        fontsize=11,
        color=INK,
        pad=22,
    )
    ax.text(
        0,
        1.02,
        "ibm_fez, 5 October 2026, 15:20 UTC. Pairs in both picks carry both marks. "
        f"G = {pay['gains']['k_prior']['G']:+.4f}, 90% interval [{pay['gains']['k_prior']['ci90'][0]:+.4f}, "
        f"{pay['gains']['k_prior']['ci90'][1]:+.4f}].",
        transform=ax.transAxes,
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "payoff")


# --------------------------------------------------------------------------- 6. how to check a sealed prediction
def diagram_seal(out: Path):
    fig, ax = plt.subplots(figsize=(12, 3.9))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.9)
    ax.axis("off")
    steps = [
        (
            "1  Seal, post the hash",
            "manacitra seal p.md",
            "Shows the file existed then,\nwithout showing what\nit says.",
        ),
        ("2  Run the job", "results arrive", "The file stays as it was;\nchanging it now would\nbreak step 4."),
        ("3  Reveal the salt", "manacitra reveal p.md", "Publishes the file and\nits salt, so anyone\ncan check."),
        ("4  Anyone verifies", "manacitra verify p.md", "MATCH: the predictions\ncame before the results."),
    ]
    xs = [0.3 + i * 2.9 for i in range(4)]
    y = 2.85
    ax.plot([xs[0], xs[-1] + 2.3], [y, y], color=MUTED, lw=1.2, zorder=1)
    ax.add_patch(
        FancyArrowPatch((xs[-1] + 2.1, y), (xs[-1] + 2.55, y), arrowstyle="-|>", mutation_scale=12, color=MUTED, lw=1.2)
    )
    ax.text(xs[-1] + 2.55, y + 0.2, "time", ha="right", fontsize=8.5, color=MUTED)
    for i, (title, cmd, what) in enumerate(steps):
        x = xs[i]
        ax.plot(x + 0.08, y, "o", ms=11, color=RAMP[3] if i != 1 else RAMP[1], mec=SURFACE, mew=2, zorder=3)
        ax.text(x, y + 0.45, title, fontsize=10.5, color=INK, weight="bold", va="bottom")
        ax.text(x, y - 0.35, cmd, fontsize=8.6, color=INK_2, family="DejaVu Sans Mono", va="top")
        ax.text(x, y - 0.75, what, fontsize=8.8, color=INK_2, va="top", linespacing=1.4)
    ax.text(
        0.3,
        0.15,
        "The hash in step 1 is SHA-256 of a secret random salt followed by the file, so a short prediction cannot be "
        "guessed from it.\nWhere the hash is posted, and the Sigstore signature on the commit record "
        "(a public log entry naming this repository's\nworkflow, with its time), show who sealed it and when.",
        fontsize=8.4,
        color=MUTED,
        va="bottom",
        linespacing=1.4,
    )
    save(fig, out, "sealed-prediction")


# --------------------------------------------------------------------------- 7. how a result was made: a kickoff
def diagram_kickoff(out: Path):
    """A vertical timeline: one step a row, its name in bold and one short line beside it."""
    steps = [
        ("Brief", "The question and every rule, fixed in writing"),
        ("Sealed predictions", "Hashed and timed before any data exist"),
        ("Go", "The author approves each submission in chat"),
        ("Run", "Each job is sent once, never resubmitted"),
        ("Hand-back", "Code, data, a report and checksums"),
        ("Independent check", "The results recomputed with separate code"),
        ("Scorecard", "Every prediction marked; nothing edited"),
    ]
    n = len(steps)
    fig, ax = plt.subplots(figsize=(8.2, 5.6))
    ax.set_xlim(0, 8.2)
    ax.set_ylim(-0.9, n)
    ax.axis("off")
    ys = [n - 0.5 - i for i in range(n)]
    ax.plot([0.45, 0.45], [ys[0], ys[-1]], color=MUTED, lw=1.4, zorder=1)
    for i, ((title, what), y) in enumerate(zip(steps, ys)):
        ax.plot(0.45, y, "o", ms=24, color=RAMP[1] if title == "Run" else RAMP[3], mec=SURFACE, mew=2.5, zorder=3)
        ax.text(0.45, y, str(i + 1), ha="center", va="center", fontsize=11, color=INK, weight="bold", zorder=4)
        ax.text(0.95, y + 0.1, title, fontsize=12.5, color=INK, weight="bold", va="bottom")
        ax.text(0.95, y - 0.06, what, fontsize=11, color=INK_2, va="top")
    ax.text(
        0.0,
        -0.75,
        "A rule changes only by a dated amendment, before the data it governs are seen;\n"
        "the original rule is still reported beside the new one.",
        fontsize=9.5,
        color=MUTED,
        va="bottom",
        linespacing=1.4,
    )
    save(fig, out, "kickoff")


# --------------------------------------------------------------------------- shared by 8 and 9
def _minus(t: str) -> str:
    return t.replace("-", "−")


def _r2(v: float) -> str:
    return _minus(f"{v:.2f}")


def _when(utc: str) -> str:
    """A UTC time as the README shows it, to the nearest minute: '5 October 2026, 12:37 UTC'."""
    t = (np.datetime64(utc.rstrip("Z")) + np.timedelta64(30, "s")).astype("datetime64[m]").item()
    return f"{t.day} {t:%B %Y}, {t:%H:%M} UTC"


def _draw_chip(ax, coords, all_edges, values: dict, grey=(), lw_max=4.2, circled=None):
    """values: edge -> t in [0, 1] (1 = better: darker and thicker). grey: edges drawn dotted grey."""
    for a, b in all_edges:
        (x0, y0), (x1, y1) = coords[a], coords[b]
        ax.plot([x0, x1], [y0, y1], color=GRID, lw=1.0, zorder=1)
    for (a, b), t in values.items():
        (x0, y0), (x1, y1) = coords[a], coords[b]
        ax.plot([x0, x1], [y0, y1], color=MAP_SEQ(t), lw=lw_max * (0.3 + 0.7 * t), solid_capstyle="round", zorder=2)
    for a, b in grey:
        (x0, y0), (x1, y1) = coords[a], coords[b]
        ax.plot([x0, x1], [y0, y1], color=MUTED, lw=1.4, ls=(0, (1.5, 1.5)), zorder=2)
    for e in circled or ():
        (x0, y0), (x1, y1) = coords[e[0]], coords[e[1]]
        ax.plot((x0 + x1) / 2, (y0 + y1) / 2, "o", ms=9, mfc="none", mec=INK, mew=1.3, zorder=5)
    ax.scatter([c[0] for c in coords.values()], [c[1] for c in coords.values()], s=3, color=MUTED, zorder=3, lw=0)
    ax.set_aspect("equal")
    ax.axis("off")


def _rank_t(vals, better_high=True) -> np.ndarray:
    """Rank within the set, scaled to [0, 1], 1 = best; ties to the earlier coupler."""
    v = np.asarray(vals, float)
    r = np.argsort(np.argsort(v if better_high else -v, kind="stable"), kind="stable")
    return r / (len(v) - 1)


# --------------------------------------------------------------------------- 8. the whole chip over three days
def diagram_whole_chip_days(out: Path):
    from matplotlib.colors import Normalize

    recs = {dd: archive.load(f"ibm_fez/k35-day{dd}.json") for dd in (1, 2, 3)}
    res = archive.full_chip_persistence(recs)
    a = res["analysis"]
    days = {dd: archive.full_chip_day(r) for dd, r in recs.items()}
    E = [tuple(e) for e in days[1]["edges"]]
    flagged = {tuple(e) for e in a["flagged"]["pairs"]}
    all_edges = [tuple(e) for e in archive.load("ibm_fez/coupling-map.json")["edges"]]
    coords = heavy_hex_coordinates(all_edges)
    keep = [i for i, e in enumerate(E) if e not in flagged]
    rho = {p: v["spearman"] for p, v in a["across"]["raw"].items()}

    fig, axs = plt.subplots(2, 2, figsize=(10, 10.2))
    fig.subplots_adjust(wspace=0.08, hspace=0.16, top=0.83, bottom=0.09, left=0.02, right=0.98)
    panels = [
        (axs[0, 0], 1, None),
        (axs[0, 1], 2, f"rank correlation with day 1: ρ = {_r2(rho['12'])}"),
        (axs[1, 0], 3, f"with day 1: ρ = {_r2(rho['13'])};  with day 2: ρ = {_r2(rho['23'])}"),
    ]
    for ax, dd, sub in panels:
        k = np.array(a["per_day"][str(dd)]["k"])
        _draw_chip(ax, coords, all_edges, dict(zip([E[i] for i in keep], _rank_t(k[keep]))), grey=flagged)
        ax.set_title(f"Day {dd}: the map  ·  {_when(recs[dd]['meta']['utc'])}", loc="left", fontsize=11.5, pad=20)
        if sub:
            ax.text(0.0, 1.01, sub, transform=ax.transAxes, fontsize=9.5, color=INK_2, va="bottom")
    ax = axs[1, 1]
    x1 = np.array(days[1]["x"])
    _draw_chip(
        ax, coords, all_edges, dict(zip([E[i] for i in keep], _rank_t(x1[keep], better_high=False))), grey=flagged
    )
    ax.set_title("Day 1: the published score x, same couplers", loc="left", fontsize=11.5, pad=20)
    rkx = a["per_day"]["1"]["r_k_x"]["spearman"]
    ax.text(
        0.0,
        1.01,
        f"rank correlation with day 1's map: ρ = {_r2(rkx)}, none to speak of",
        transform=ax.transAxes,
        fontsize=9.5,
        color=INK_2,
        va="bottom",
    )

    cax = fig.add_axes([0.30, 0.045, 0.40, 0.014])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(0, 1), cmap=MAP_SEQ), cax=cax, orientation="horizontal")
    cb.set_ticks(
        [0, 1], labels=["lowest rank that day\n(kept least / highest x)", "highest rank\n(kept most / lowest x)"]
    )
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=9, length=0)

    v, vo = a["verdict"], a["original_rule"]
    fig.text(
        0.02,
        0.965,
        f"The whole chip, three days: ibm_fez, all {len(E)} couplers (Kickoff 35)",
        fontsize=13.5,
        weight="bold",
        color=INK,
    )
    fig.text(
        0.02,
        0.945,
        f"Each coupler shaded and sized by its rank within the day (darker and thicker = kept more). "
        f"{recs[1]['meta']['shots_per_circuit']:,} shots per circuit.\n"
        f"Persistence verdict: {vo['verdict']} under the original rule (corrected r, day 1 to day 3 = "
        f"{vo['inputs']['corrected_r_13']:.2f}); {v['verdict']} under Amendment A1.\n"
        f"Dotted grey: the {len(flagged)} couplers IBM listed with a two-qubit error of 1.0, left unshaded here but "
        f"counted in every statistic.",
        fontsize=9.5,
        color=INK_2,
        va="top",
        linespacing=1.4,
    )
    save(fig, out, "whole-chip-days")


# --------------------------------------------------------------------------- 9. how the map works, in one picture
def _circuit_strip(ax, x0, y0, title, box):
    w = 4.4
    for dy in (0.0, -0.7):
        ax.plot([x0, x0 + w], [y0 + dy, y0 + dy], color=MUTED, lw=1.2)
    ax.text(x0 - 0.15, y0, "q₀", ha="right", va="center", color=INK_2, fontsize=9)
    ax.text(x0 - 0.15, y0 - 0.7, "q₁", ha="right", va="center", color=INK_2, fontsize=9)
    for xb in (x0 + 0.35, x0 + 1.5, x0 + 2.65, x0 + 3.8):
        for dy in (0.0, -0.7):
            ax.add_patch(
                FancyBboxPatch(
                    (xb - 0.2, y0 + dy - 0.16),
                    0.4,
                    0.32,
                    boxstyle="round,pad=0.01,rounding_size=0.06",
                    fc=box,
                    ec="none",
                    zorder=3,
                )
            )
    for xc in (x0 + 0.925, x0 + 2.075, x0 + 3.225):
        ax.plot([xc, xc], [y0, y0 - 0.7], color=INK, lw=1.4, zorder=3)
        for dy in (0.0, -0.7):
            ax.plot(xc, y0 + dy, "o", color=INK, ms=4.5, zorder=4)
    ax.text(x0, y0 + 0.38, title, ha="left", va="bottom", fontsize=10, color=INK)


def diagram_map_explainer(out: Path):
    from matplotlib.colors import Normalize

    from manacitra import verdicts as V
    from manacitra.stats import format_p

    run = archive.load("ibm_fez/k31-map.json")
    an = archive.map_from_record(run)
    P = np.asarray(archive.p11_table(run))
    order_lbl = run["order"]
    pno = P[[i for i, lb in enumerate(order_lbl) if lb == "A no"]].mean(axis=0)
    poff = P[[i for i, lb in enumerate(order_lbl) if lb == "A off"]].mean(axis=0)
    kA = np.array(an["kA"])
    assert np.allclose((poff - pno) / GAP["A"], kA, atol=1e-9), "k is the measured gap over the ideal gap"
    pairs = [tuple(p) for p in run["pairs"]]
    ideal = CIRCUITS["A"]
    order = np.argsort(-kA, kind="stable")
    ex = [order[0], order[len(order) // 2], order[-1]]
    ex_names = ["kept most", "median", "kept least"]
    shots_variant = run["meta"]["shots_per_circuit"] * order_lbl.count("A no")

    fig = plt.figure(figsize=(11, 9.2))

    def head(x, y, num, text):
        fig.text(x, y, f"{num}", fontsize=13, weight="bold", color=SERIES_1, va="baseline")
        fig.text(x + 0.025, y, text, fontsize=11.5, weight="bold", color=INK, va="baseline")

    head(0.0, 0.93, "1", "Run two near-identical circuits on every pair at once")
    a1 = fig.add_axes([0.0, 0.56, 0.42, 0.34])
    a1.set_xlim(-0.6, 5.0)
    a1.set_ylim(-2.75, 1.1)
    a1.axis("off")
    _circuit_strip(a1, 0.2, 0.45, "circuit A, no offset", MUTED)
    _circuit_strip(a1, 0.2, -1.35, "circuit A, with the small offset", SERIES_1)
    a1.text(
        0.2,
        -2.35,
        f"Same CZ gates (black); only single-qubit angles differ.\nAn exact model knows the answer: "
        f"P(11) {ideal.ideal_no:.3f} → {ideal.ideal_off:.3f}.",
        fontsize=9,
        color=INK_2,
        va="top",
        linespacing=1.35,
    )

    head(0.52, 0.93, "2", "Each pair moves by some of that gap")
    a2 = fig.add_axes([0.58, 0.58, 0.40, 0.31])
    cols = [("ideal", ideal.ideal_no, ideal.ideal_off, None, INK)] + [
        (f"{pairs[i][0]}-{pairs[i][1]}\n{nm}", pno[i], poff[i], kA[i], SERIES_1) for i, nm in zip(ex, ex_names)
    ]
    for j, (_nm, pn, po, k, c) in enumerate(cols):
        a2.plot([j, j], [pn, po], color=MUTED, lw=2, zorder=1)
        a2.plot(j, pn, "o", ms=8, mfc=SURFACE, mec=INK_2 if k is not None else INK, mew=1.6, zorder=3)
        a2.plot(j, po, "o", ms=8, color=c, mec=SURFACE, mew=1.2, zorder=3)
        lab = f"gap {po - pn:.3f}" if k is None else f"gap {po - pn:.3f}\nk = {k:.2f}"
        a2.text(j + 0.13, (pn + po) / 2, lab, va="center", ha="left", fontsize=8.8, color=INK, linespacing=1.2)
    a2.set_xticks(range(len(cols)), [c[0] for c in cols], fontsize=8.8)
    a2.tick_params(axis="x", length=0)
    a2.set_xlim(-0.3, len(cols) - 0.15)
    a2.set_ylim(min(min(c[1], c[2]) for c in cols) - 0.012, ideal.ideal_off + 0.008)
    a2.set_ylabel("P(11)  (○ no offset, ● offset)", fontsize=9.5)
    a2.yaxis.grid(True, color=GRID, lw=0.8)
    a2.set_axisbelow(True)

    head(0.0, 0.47, "3", f"k = measured gap ÷ ideal gap, for all {len(pairs)} pairs")
    a3 = fig.add_axes([0.03, 0.22, 0.40, 0.19])
    bins = np.floor(kA / 0.05).astype(int)
    stack: dict = {}
    yy = np.zeros(len(kA))
    for i in np.argsort(kA, kind="stable"):
        yy[i] = stack.get(bins[i], 0)
        stack[bins[i]] = yy[i] + 1
    a3.scatter(kA, yy, s=46, color=SERIES_1, edgecolor=SURFACE, linewidth=1.2, zorder=3)
    for i in ex:
        a3.plot(kA[i], yy[i], "o", ms=12, mfc="none", mec=INK, mew=1.3, zorder=4)
        a3.annotate(
            f"{pairs[i][0]}-{pairs[i][1]}",
            (kA[i], yy[i]),
            xytext=(0, 11),
            textcoords="offset points",
            ha="center",
            fontsize=8.5,
            color=INK,
            path_effects=HALO,
        )
    a3.axvline(1.0, color=INK_2, lw=1, ls=(0, (4, 3)), zorder=1)
    a3.text(1.0, max(stack.values()) + 0.6, " k = 1, kept it all", fontsize=8.5, color=INK_2, va="top")
    a3.set_ylim(-0.8, max(stack.values()) + 0.8)
    a3.set_yticks([])
    a3.spines["left"].set_visible(False)
    a3.set_xlabel("kept share k (circuit A)")

    head(0.52, 0.47, "4", "Put every k back on the chip: the map")
    a4 = fig.add_axes([0.52, 0.19, 0.46, 0.245])
    all_edges = [tuple(e) for e in archive.load("ibm_fez/coupling-map.json")["edges"]]
    coords = heavy_hex_coordinates(all_edges)
    lo, hi = kA.min(), kA.max()
    _draw_chip(
        a4,
        coords,
        all_edges,
        {p: (k - lo) / (hi - lo) for p, k in zip(pairs, kA)},
        lw_max=5.0,
        circled=[pairs[i] for i in ex],
    )
    cax = fig.add_axes([0.62, 0.175, 0.26, 0.012])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(lo, hi), cmap=MAP_SEQ), cax=cax, orientation="horizontal")
    cb.set_ticks([lo, hi], labels=[f"k = {lo:.2f}", f"k = {hi:.2f}"])
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=8.5, length=0)
    fig.text(
        0.52,
        0.45,
        "grey: couplers not measured in this run; circles: the three pairs in step 2",
        fontsize=8.5,
        color=INK_2,
        va="top",
    )

    head(0.0, 0.115, "5", "Is the map real, and new? Three checks decide")
    S1, S2, S3 = an["S1"], an["S2"], an["S3"]
    p_ab = format_p(S2["p_one_sided"], an["n_permutations"]).split(" (")[0]
    tiles = [
        ("repeats", [f"half vs half  r = {_r2(S1['r_split_A']['pearson'])}  (needs ≥ {V.MAP_REPEAT_AT_LEAST:g})"]),
        (
            "carries over",
            [
                f"circuit A vs B  r = {_r2(S2['r_AB']['pearson'])}  (needs ≥ {V.MAP_TRANSFER_AT_LEAST:g})",
                f"{p_ab}  (needs p < {V.MAP_P_BELOW:g})",
            ],
        ),
        (
            "not already in x",
            [
                f"k vs x  r = {_r2(S3['r_Ax']['pearson'])}  (needs |r| < {V.MAP_SCORE_EXPLAINS:g})",
                f"A vs B, x removed  r = {_r2(S3['r_AB_given_x'])}  (needs ≥ {V.MAP_PARTIAL_AT_LEAST:g})",
            ],
        ),
    ]
    tw = 0.255
    for j, (name, lines) in enumerate(tiles):
        xx = j * (tw + 0.015)
        fig.patches.append(
            FancyBboxPatch(
                (xx, -0.01),
                tw,
                0.095,
                boxstyle="round,pad=0.004,rounding_size=0.008",
                transform=fig.transFigure,
                fc="#eef4fc",
                ec=MAP_RAMP[1],
                lw=1,
            )
        )
        fig.text(xx + 0.012, 0.062, name, fontsize=10.5, weight="bold", color=INK, va="center")
        for n, line in enumerate(lines):
            fig.text(xx + 0.012, 0.034 - 0.026 * n, line, fontsize=8.8, color=INK_2, va="center")
    vx = 3 * (tw + 0.015)
    fig.text(vx + 0.005, 0.040, "→", fontsize=16, color=INK_2, va="center")
    fig.text(vx + 0.04, 0.040, an["verdict"]["verdict"], fontsize=13, weight="bold", color=INK, va="center")
    for (x_a, y_a), (x_b, y_b) in (((0.43, 0.75), (0.51, 0.75)), ((0.44, 0.31), (0.51, 0.31))):
        fig.patches.append(
            FancyArrowPatch(
                (x_a, y_a),
                (x_b, y_b),
                transform=fig.transFigure,
                arrowstyle="-|>",
                mutation_scale=14,
                color=MUTED,
                lw=1.2,
            )
        )
    fig.text(0.0, 1.0, "How the map works, in one picture", fontsize=14.5, weight="bold", color=INK, va="bottom")
    fig.text(
        0.0,
        0.985,
        f"ibm_fez, Kickoff 31, {_when(run['meta']['utc'])}: {len(pairs)} pairs, "
        f"{shots_variant:,} shots per variant per pair.",
        fontsize=9.5,
        color=INK_2,
        va="top",
    )
    save(fig, out, "map-explainer")


# --------------------------------------------------------------------------- 10. the wait (finding 13)
def _xor5_F(rec: dict, xor5: dict, cell: str) -> float:
    """F for one Part A cell of Kickoff 47: the squared Hellinger overlap of its pooled counts with XOR_5's exact
    ideal, on the classical bits XOR_5 measures (the last listed first), uncorrected."""
    clb, ideal = xor5["measured_clbits"], xor5["ideal"]
    tot, got = 0, {}
    for lab, cts in zip(rec["labels"], rec["counts"]):
        if lab["part"] == "A" and lab["cell"] == cell:
            for key, n in cts.items():
                bits = key.replace(" ", "")[::-1]
                k = "".join(bits[c] for c in reversed(clb))
                got[k] = got.get(k, 0) + n
                tot += n
    return float(sum(np.sqrt(got.get(k, 0) / tot * p) for k, p in ideal.items()) ** 2)


def _p1(rec: dict, qubit: int, variant: str) -> list[float]:
    """P(1) of one Part B qubit of Kickoff 47 at each wait, pooled over the two copies."""
    group = next(g for g, qs in rec["groups"].items() if qubit in qs)
    i = rec["groups"][group].index(qubit)
    out = []
    for tau in rec["taus_us"]:
        ones = tot = 0
        for lab, cts in zip(rec["labels"], rec["counts"]):
            if lab["part"] == "B" and lab["group"] == int(group) and lab["tau_us"] == tau and lab["variant"] == variant:
                ones += sum(n for k, n in cts.items() if k.replace(" ", "")[::-1][i] == "1")
                tot += sum(cts.values())
        out.append(ones / tot)
    return out


def diagram_reuse_wait(out: Path):
    """Finding 13 in two panels: F of XOR_5's reuse circuit on chain A (144-143-142) without and with XY4 refocusing,
    beside the healthy chain C; and qubit 143's Ramsey and echo P(1) against the wait, with the fitted curve of one
    steady offset drawn as a fit. Points are computed here from the counts; the 90% intervals and the fit are the
    run's, as archived, which tests/test_reproduction.py recomputes."""
    rec = archive.load("ibm_fez/k47-wait.json")
    xor5 = archive.load("ibm_fez/k43-reuse.json")["circuits"]["XOR_5"]
    an = rec["archived"]["analysis"]
    cells = an["part_A"]["cells"]
    q143 = an["part_B"]["qubits"]["143"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.6), gridspec_kw={"width_ratios": [1, 1.25], "wspace": 0.32})
    groups = [("A", "chain A, 144-143-142\n143 waits in the middle"), ("C", "chain C, 132-131-138\nthe healthy chain")]
    w = 0.34
    for j, (chain, _label) in enumerate(groups):
        for d, (suffix, colour, name) in enumerate(
            (("0", "#c3c2b7", "no refocusing"), ("1", SERIES_1, "XY4 refocusing"))
        ):
            cell = chain + suffix
            F = _xor5_F(rec, xor5, cell)
            lo, hi = cells[cell]["ci90"]
            x = j + (d - 0.5) * (w + 0.04)
            ax1.bar(x, F, width=w, color=colour, label=name if j == 0 else None, zorder=2)
            ax1.errorbar(x, F, yerr=[[F - lo], [hi - F]], color=INK, lw=1, capsize=3, zorder=3)
            ax1.text(x, F + 0.025, f"{F:.3f}", ha="center", va="bottom", fontsize=9, color=INK)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels([g[1] for g in groups], fontsize=9)
    ax1.set_ylim(0, 1.05)
    ax1.set_ylabel("F, overlap with the exact ideal output")
    ax1.yaxis.grid(True, color=GRID, lw=0.8)
    ax1.set_axisbelow(True)
    ax1.legend(loc="upper right", frameon=False, fontsize=9)
    ax1.set_title("XOR_5 with reuse, without and with refocusing", loc="left", fontsize=10.5, color=INK)

    taus = rec["taus_us"]
    ram, ech = _p1(rec, 143, "R"), _p1(rec, 143, "E")
    for ys, key, colour, name, marker in (
        (ram, "ramsey_ci90", SERIES_1, "Ramsey: H, wait, H", "o"),
        (ech, "echo_ci90", SERIES_2, "echo: one refocusing pulse halfway", "s"),
    ):
        ci = [q143[key][str(t)] for t in taus]
        err = [[y - c[0] for y, c in zip(ys, ci)], [c[1] - y for y, c in zip(ys, ci)]]
        ax2.errorbar(
            taus, ys, yerr=err, fmt=marker, ms=6, color=colour, ecolor=colour, capsize=3, lw=1, label=name, zorder=3
        )
    fit = q143["ramsey_fit"]
    t = np.linspace(0, 8, 200)
    curve = ram[0] + fit["a"] * (1 - np.exp(-t / fit["T_us"]) * np.cos(2 * np.pi * fit["f_MHz"] * t))
    ax2.plot(
        t,
        curve,
        color=INK_2,
        lw=1.2,
        ls=(0, (4, 3)),
        zorder=2,
        label=f"a fit: one steady offset, {1000 * fit['f_MHz']:.1f} ± {1000 * fit['f_err']:.1f} kHz",
    )
    ax2.axvline(3.356, color=MUTED, lw=1, ls=(0, (1, 2)), zorder=1)
    ax2.text(
        4.3, 0.12, "143's waits in chain A:\nthree windows of 3.34 to 3.37 µs", fontsize=8.5, color=INK_2, va="bottom"
    )
    ax2.set_xlim(-0.3, 8.4)
    ax2.set_ylim(-0.02, 0.92)
    ax2.set_xlabel("wait in superposition (µs)")
    ax2.set_ylabel("P(1) on qubit 143 (ideal 0)")
    ax2.yaxis.grid(True, color=GRID, lw=0.8)
    ax2.set_axisbelow(True)
    ax2.legend(loc="upper left", frameon=False, fontsize=8.5)
    ax2.set_title("Qubit 143: the loss during a wait, and its echo", loc="left", fontsize=10.5, color=INK)
    fig.text(
        0.125,
        1.0,
        "ibm_fez, Kickoff 47, 10 October 2026, 10:54 to 10:57 UTC. Bars and points from the counts; "
        "whiskers, 90% bootstrap intervals.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "reuse-wait")


# --------------------------------------------------------------------------- 11. the wait test on hardware (finding 14)
def _wait_test_F(rec: dict, M: int, variant: str) -> float:
    """F for one cell of Kickoff 48's wait test, pooled over its copies: the squared Hellinger overlap of its counts
    with the wait test's exact ideal (manacitra.wait)."""
    from manacitra import wait

    got: dict = {}
    for lab, cts in zip(rec["labels"], rec["counts"]):
        if lab["part"] == "W" and lab["M"] == M and lab["variant"] == variant:
            for key, n in cts.items():
                k = key.replace(" ", "")[-wait.WAIT_TEST_CLBITS :]
                got[k] = got.get(k, 0) + n
    return wait.fidelity(got, wait.wait_test_ideal())


def _ramsey_p1(rec: dict, qubit: int) -> list[float]:
    """Kickoff 48's Ramsey P(1) of one Part B qubit at each wait, pooled over the two copies."""
    out = []
    for tau in rec["meta"]["waits_dt"]:
        ones = tot = 0
        for lab, cts in zip(rec["labels"], rec["counts"]):
            if lab["part"] == "B" and qubit in lab["qubits"] and lab["tau_dt"] == tau and lab["variant"] == "R":
                i = lab["qubits"].index(qubit)
                ones += sum(n for k, n in cts.items() if k.replace(" ", "")[::-1][i] == "1")
                tot += sum(cts.values())
        out.append(ones / tot)
    return out


def diagram_wait_test_hardware(out: Path):
    """Finding 14 in two panels: on each of the five chains, the wait test's F without and with XY4 refocusing, with
    the value predicted from the waiting qubit's Ramsey loss at the circuit's own wait marked; and the Ramsey P(1)
    against the wait of 143, 142, 124 and 144, with guides at Kickoff 47's 3.4 us and at the circuit's wait T_M. Points
    and the prediction are computed here from the counts; the 90% intervals are the run's, as archived, which
    tests/test_reproduction.py recomputes."""
    rec = archive.load("ibm_fez/k48-wait-test.json")
    m, an = rec["meta"], rec["archived"]["analysis"]
    dt_us = m["T_M"]["dt_s"] * 1e6
    waits = m["waits_dt"]
    tm = m["T_M"]["used_dt"][0]
    order = ["143", "142", "124", "144", "131"]  # the informative chains first, as finding 14 lists them

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.9), gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.28})
    w, gap = 0.37, 0.07
    for j, name in enumerate(order):
        M = int(name)
        ram = _ramsey_p1(rec, M)
        loss = ram[waits.index(tm)] - ram[0]
        f = {v: _wait_test_F(rec, M, v) for v in ("no", "refocus")}
        pred = f["refocus"] * (1 - loss)
        for d, (v, colour, label) in enumerate(
            (("no", "#c3c2b7", "no refocusing"), ("refocus", SERIES_1, "XY4 refocusing"))
        ):
            x = j + (d - 0.5) * (w + gap)
            lo, hi = an["part_A"][name][v]["ci90"]
            ax1.bar(x, f[v], width=w, color=colour, label=label if j == 0 else None, zorder=2)
            ax1.errorbar(x, f[v], yerr=[[f[v] - lo], [hi - f[v]]], color=INK, lw=1, capsize=3, zorder=3)
            ax1.text(
                x,
                0.03,
                f"{f[v]:.3f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
                color=INK if v == "no" else SURFACE,
                zorder=3,
            )
        x0 = j - 0.5 * (w + gap)
        ax1.plot(
            [x0 - w / 2 - 0.03, x0 + w / 2 + 0.03],
            [pred, pred],
            color=INK,
            lw=2.2,
            zorder=4,
            solid_capstyle="butt",
            path_effects=HALO,
            label="predicted from M's Ramsey loss at T_M" if j == 0 else None,
        )
    ax1.set_xticks(range(len(order)))
    ax1.set_xticklabels(
        [
            f"{'-'.join(map(str, m['chains'][n]))}\nM = {n}\n"
            + ("informative" if an["prediction"][n]["informative"] else "")
            for n in order
        ],
        fontsize=8.5,
    )
    ax1.set_ylim(0, 1.2)
    ax1.set_ylabel("F, overlap with the exact ideal output")
    ax1.yaxis.grid(True, color=GRID, lw=0.8)
    ax1.set_axisbelow(True)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.5, ncols=2)
    ax1.set_title("The wait test on five chains: measured, and predicted", loc="left", fontsize=10.5, color=INK)

    t = [w_ * dt_us for w_ in waits]
    series = (
        (143, SERIES_1, "o"),
        (142, SERIES_2, "s"),
        (124, "#1baf7a", "D"),
        (144, MUTED, "^"),
    )
    ends = {}
    for q, colour, marker in series:
        ys = _ramsey_p1(rec, q)
        ci = [an["part_B"][str(q)]["ramsey_ci90"][str(w_)] for w_ in waits]
        err = [[y - c[0] for y, c in zip(ys, ci)], [c[1] - y for y, c in zip(ys, ci)]]
        ax2.errorbar(t, ys, yerr=err, fmt=marker, ms=6, color=colour, ecolor=colour, capsize=2.5, lw=1, zorder=3)
        ax2.plot(t, ys, color=colour, lw=1.2, zorder=2)
        ends[q] = ys[-1]
    placed: list[float] = []
    for q in sorted(ends, key=ends.get, reverse=True):  # direct labels at the last wait, kept 0.04 apart
        y = min([ends[q]] + [p - 0.04 for p in placed])
        placed.append(y)
        ax2.text(t[-1] + 0.45, y, str(q), color=INK, fontsize=9, va="center", fontweight="bold")
    ax2.axvline(850 * dt_us, color=MUTED, lw=1, ls=(0, (1, 2)), zorder=1)
    ax2.axvline(tm * dt_us, color=INK_2, lw=1, ls=(0, (4, 3)), zorder=1)
    ax2.text(850 * dt_us + 0.2, 0.87, "3.4 µs:\nKickoff 47's\nreference wait", fontsize=8, color=INK_2, va="top")
    ax2.text(
        tm * dt_us + 0.2,
        0.87,
        f"T_M = {tm * dt_us:.2f} µs:\nthe circuit's\nown wait",
        fontsize=8,
        color=INK_2,
        va="top",
    )
    ax2.set_xlim(-0.4, 17.6)
    ax2.set_ylim(-0.02, 0.9)
    ax2.set_xlabel("wait in superposition (µs)")
    ax2.set_ylabel("Ramsey P(1) (ideal 0)")
    ax2.yaxis.grid(True, color=GRID, lw=0.8)
    ax2.set_axisbelow(True)
    ax2.set_title("The waiting qubits' Ramsey loss, wait by wait", loc="left", fontsize=10.5, color=INK)
    fig.text(
        0.125,
        1.0,
        "ibm_fez, Kickoff 48, 11 October 2026, 02:13 to 02:14 UTC, one job. Bars, points and predictions from the "
        "counts; whiskers, 90% bootstrap intervals.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "wait-test-hardware")


def _sweep_points(rec: dict, M: int) -> dict:
    """Kickoff 52 on one waiting qubit, from the counts, pooled over the two copies: the wait test's F without
    refocusing at each phase (the squared Hellinger overlap with the wait test's exact ideal), and each Ramsey's loss,
    M's P(1) from its own bit minus its P(1) in Z."""
    from manacitra import wait

    ideal = wait.wait_test_ideal()
    pooled: dict = {}
    ones: dict = {}
    for lab, cts in zip(rec["labels"], rec["counts"]):
        if lab["M"] != M:
            continue
        key = (lab["circuit"], lab["phi_deg"])
        if lab["part"] == "W":
            got = pooled.setdefault(key, {})
            for k, n in cts.items():
                kk = k.replace(" ", "")[-wait.WAIT_TEST_CLBITS :]
                got[kk] = got.get(kk, 0) + n
        else:
            o, s = ones.get(key, (0, 0))
            i = lab["m_clbit"]
            got1 = sum(n for k, n in cts.items() if k.replace(" ", "")[::-1][i] == "1")
            ones[key] = (o + got1, s + sum(cts.values()))
    phis = rec["meta"]["phis_deg"]
    z = ones[("Z", 0)][0] / ones[("Z", 0)][1]
    out = {"phis": phis, "W": [wait.fidelity(pooled[("W-no", p)], ideal) for p in phis]}
    for c in ("R0", "R1"):
        out[c] = [ones[(c, p)][0] / ones[(c, p)][1] - z for p in phis]
    return out


def _sweep_fit(phis, y):
    """Kickoff 52's fit, as its rule fixed it: y = c + b cos(phi) + s sin(phi), least squares over the six phases."""
    x = np.radians(phis)
    coef, *_ = np.linalg.lstsq(np.column_stack([np.ones(len(x)), np.cos(x), np.sin(x)]), np.asarray(y), rcond=None)
    return coef


def diagram_phase_sweep(out: Path):
    """Finding 18 on qubit 144: against a known phase phi on the waiting qubit, swept all the way round, the wait test's
    F without refocusing and each Ramsey's kept share, 1 minus its loss, with the neighbours idle and active, each with
    the fit the rule fixed. Each fitted curve peaks at phi = -theta, theta being that instrument's effective offset, so
    the gaps between the peaks are the differences the rule measured. Points and fits are computed here from the
    counts; the 90% intervals are the run's, as archived, which tests/test_reproduction.py recomputes."""
    rec = archive.load("ibm_fez/k52-phase-sweep.json")
    an = rec["archived"]["analysis"]["per_M"]["144"]
    pts = _sweep_points(rec, 144)
    phis = pts["phis"]
    xs = [p if p <= 180 else p - 360 for p in phis]  # 0 to 300 degrees, drawn from -180 to +180 around 0
    grid = np.linspace(-180, 180, 361)
    series = (
        ("W", SERIES_1, "o", "the wait test, F without refocusing", False),
        ("R0", MUTED, "s", "Ramsey, neighbours idle: 1 − loss", True),
        ("R1", SERIES_2, "D", "Ramsey, neighbours active: 1 − loss", True),
    )
    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    peaks = {}
    for name, colour, marker, label, flip in series:
        y = pts[name]
        c, b, s = _sweep_fit(phis, y)
        curve = c + b * np.cos(np.radians(grid)) + s * np.sin(np.radians(grid))
        theta = np.degrees(np.arctan2(-s, b)) if name == "W" else np.degrees(np.arctan2(s, -b))
        peaks[name] = theta
        if name == "W":
            ci = [an["F_no_ci90"][str(p)] for p in phis]
        else:
            ci = [an["loss_ci90"][f"{name}|{p}"] for p in phis]
        if flip:
            y, curve = [1 - v for v in y], 1 - curve
            ci = [[1 - hi, 1 - lo] for lo, hi in ci]
        order = np.argsort(xs)
        xo = [xs[i] for i in order]
        yo = [y[i] for i in order]
        err = [[yo[k] - ci[i][0] for k, i in enumerate(order)], [ci[i][1] - yo[k] for k, i in enumerate(order)]]
        ax.plot(grid, curve, color=colour, lw=1.6, zorder=2)
        ax.errorbar(xo, yo, yerr=err, fmt=marker, ms=6.5, color=colour, ecolor=colour, capsize=2.5, lw=1, zorder=3)
        ax.plot([], [], color=colour, marker=marker, lw=1.6, label=label)
    for name, y_txt in (("W", 1.17), ("R1", 1.105), ("R0", 1.04)):
        x = -peaks[name]
        colour = {"W": SERIES_1, "R0": MUTED, "R1": SERIES_2}[name]
        ax.axvline(x, color=colour, lw=1, ls=(0, (4, 3)), zorder=1)
        sym = {"W": "θ_W", "R0": "θ_R0", "R1": "θ_R1"}[name]
        ax.text(x + 2.5, y_txt, f"{sym} = {_minus(f'{peaks[name]:+.1f}')}°", fontsize=8.5, color=INK, va="center")
    d = an["Delta_W_minus_R0"]["deg"]
    left = an["W_minus_R1"]["deg"]
    ax.text(
        -174,
        1.17,
        f"Δ = θ_W − θ_R0 = {_minus(f'{d:+.1f}')}°\nθ_W − θ_R1 = {_minus(f'{left:+.1f}')}°",
        fontsize=9,
        color=INK,
        va="top",
    )
    ax.set_xlim(-180, 180)
    ax.set_xticks(range(-180, 181, 60))
    ax.set_xticklabels([f"{_minus(str(v))}°" if v else "0°" for v in range(-180, 181, 60)])
    ax.set_ylim(0, 1.22)
    ax.set_xlabel("known phase φ added to the waiting qubit, 144 (each fitted curve peaks at φ = −θ)")
    ax.set_ylabel("F, or 1 − loss (ideal 1 at φ = 0)")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="lower center", frameon=False, fontsize=8.5)
    ax.set_title("Qubit 144: the wait test and two Ramseys against a known phase", loc="left", fontsize=10.5, color=INK)
    fig.text(
        0.125,
        0.995,
        "ibm_fez, Kickoff 52, 13 October 2026, 18:59 to 20:00 UTC, one job. Points and fits from the counts; whiskers, "
        "90% bootstrap intervals.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "phase-sweep")


def diagram_leftover(out: Path):
    """Finding 22 on ibm_kingston's qubit 7: against a known phase phi on the waiting qubit, swept all the way round,
    the wait test's F without refocusing and the active-neighbour Ramsey's kept share, 1 minus its loss, each with the
    fit its rule fixed. Each fitted curve peaks at phi = -theta, so the gap between the two peaks is the leftover the
    rule measured, L = theta_W - theta_R1. Points and fits are computed here from the counts; the 90% intervals are the
    run's, as archived, which tests/test_reproduction.py recomputes."""
    rec = archive.load("ibm_kingston/k56-phase-sweep.json")
    an = rec["archived"]["analysis"]["per_M"]["7"]
    pts = _sweep_points(rec, 7)
    phis = pts["phis"]
    xs = [p if p <= 180 else p - 360 for p in phis]
    grid = np.linspace(-180, 180, 361)
    series = (
        ("W", SERIES_1, "o", "the wait test, F without refocusing", False),
        ("R1", SERIES_2, "D", "Ramsey, neighbours active: 1 − loss", True),
    )
    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    peaks = {}
    for name, colour, marker, label, flip in series:
        y = pts[name]
        c, b, s = _sweep_fit(phis, y)
        curve = c + b * np.cos(np.radians(grid)) + s * np.sin(np.radians(grid))
        theta = np.degrees(np.arctan2(-s, b)) if name == "W" else np.degrees(np.arctan2(s, -b))
        peaks[name] = theta
        ci = [an["F_no_ci90"][str(p)] for p in phis] if name == "W" else [an["loss_ci90"][f"R1|{p}"] for p in phis]
        if flip:
            y, curve = [1 - v for v in y], 1 - curve
            ci = [[1 - hi, 1 - lo] for lo, hi in ci]
        order = np.argsort(xs)
        xo = [xs[i] for i in order]
        yo = [y[i] for i in order]
        err = [[yo[k] - ci[i][0] for k, i in enumerate(order)], [ci[i][1] - yo[k] for k, i in enumerate(order)]]
        ax.plot(grid, curve, color=colour, lw=1.6, zorder=2)
        ax.errorbar(xo, yo, yerr=err, fmt=marker, ms=6.5, color=colour, ecolor=colour, capsize=2.5, lw=1, zorder=3)
        ax.plot([], [], color=colour, marker=marker, lw=1.6, label=label)
    for name, y_txt in (("W", 1.17), ("R1", 1.105)):
        x = -peaks[name]
        colour = {"W": SERIES_1, "R1": SERIES_2}[name]
        ax.axvline(x, color=colour, lw=1, ls=(0, (4, 3)), zorder=1)
        sym = {"W": "θ_W", "R1": "θ_R1"}[name]
        ax.text(x + 2.5, y_txt, f"{sym} = {_minus(f'{peaks[name]:+.1f}')}°", fontsize=8.5, color=INK, va="center")
    L = an["L_W_minus_R1"]["deg"]
    lo, hi = an["L_W_minus_R1"]["ci90"]
    ax.text(
        -174,
        1.17,
        f"the leftover L = θ_W − θ_R1 = {_minus(f'{L:+.1f}')}°\n90% interval {_minus(f'{lo:+.1f}')}° to "
        f"{_minus(f'{hi:+.1f}')}°: LARGE",
        fontsize=9,
        color=INK,
        va="top",
    )
    ax.set_xlim(-180, 180)
    ax.set_xticks(range(-180, 181, 60))
    ax.set_xticklabels([f"{_minus(str(v))}°" if v else "0°" for v in range(-180, 181, 60)])
    ax.set_ylim(0, 1.22)
    ax.set_xlabel("known phase φ added to the waiting qubit, 7 (each fitted curve peaks at φ = −θ)")
    ax.set_ylabel("F, or 1 − loss (ideal 1 at φ = 0)")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="lower center", frameon=False, fontsize=8.5)
    ax.set_title(
        "Qubit 7: the wait test and the active-neighbour Ramsey against a known phase",
        loc="left",
        fontsize=10.5,
        color=INK,
    )
    fig.text(
        0.125,
        0.995,
        "ibm_kingston, Kickoff 56, 14 to 15 October 2026, one job. Points and fits from the counts; whiskers, 90% "
        "bootstrap intervals.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "leftover-sweep")


def diagram_two_lines(out: Path):
    """Finding 28 on ibm_fez's qubit 143: the two-quadrature Ramsey at every wait from 0 to 63 us, X and Y, each with
    the rule's two models as fitted on the even waits, S (one line) and P (two lines with a free weight); and the
    envelope |z|, z = (X - c) + i (Y - c), centred on P's c, with P's own envelope and its nodes at the odd multiples of
    1 / (4 delta). Points are computed here from the counts; the fits' parameters are the run's, as archived, which
    tests/test_reproduction.py recomputes."""
    rec = archive.load("ibm_fez/t7-ramsey-xy.json")
    an = rec["archived"]["analysis"]
    S, P = an["fits"]["S"]["params"], an["fits"]["P"]["params"]
    ones, n = np.zeros((2, 64)), np.zeros((2, 64))
    t = np.zeros((2, 64))
    for lab, cts in zip(rec["labels"], rec["counts"]):
        if lab["circuit"] in ("X", "Y"):
            q, i = "XY".index(lab["circuit"]), int(lab["t_requested_us"])
            ones[q, i] += sum(v for k, v in cts.items() if k[-1] == "1")
            n[q, i] += sum(cts.values())
            t[q, i] = lab["scheduled_wait_us"]
    y = ones / n
    grid = np.linspace(0, 63, 1261)
    ph = (0.0, -np.pi / 2)

    def model_s(tt, phase):
        return S["c"] + S["A"] * np.exp(-tt / S["tau_us"]) * np.cos(
            2 * np.pi * S["Delta_MHz"] * tt + S["phi0_rad"] + phase
        )

    def model_p(tt, phase):
        env = P["A"] * np.exp(-tt / P["tau_prime_us"])
        up = P["b"] * np.cos(2 * np.pi * (P["Delta0_MHz"] + P["delta_MHz"]) * tt + P["phi0_rad"] + phase)
        lo = (1 - P["b"]) * np.cos(2 * np.pi * (P["Delta0_MHz"] - P["delta_MHz"]) * tt + P["phi0_rad"] + phase)
        return P["c"] + env * (up + lo)

    fig, axes = plt.subplots(3, 1, figsize=(8.6, 8.4), sharex=True, gridspec_kw={"height_ratios": [1, 1, 0.9]})
    for k, (ax, name, colour) in enumerate(zip(axes[:2], ("X", "Y"), (SERIES_1, SERIES_2))):
        ax.plot(grid, model_s(grid, ph[k]), color=MUTED, lw=1.1, ls=(0, (4, 3)), zorder=2, label="S, one line")
        ax.plot(grid, model_p(grid, ph[k]), color=colour, lw=1.5, zorder=2, label="P, two lines")
        even, odd = np.arange(0, 64, 2), np.arange(1, 64, 2)
        ax.plot(t[k][even], y[k][even], "o", ms=4.2, color=colour, zorder=3, label="measured, fitted wait")
        ax.plot(
            t[k][odd], y[k][odd], "o", ms=4.2, mfc=SURFACE, mec=colour, mew=1.1, zorder=3, label="measured, held out"
        )
        ax.set_ylim(0, 1)
        ax.set_ylabel(f"P(1), {name} quadrature")
        ax.yaxis.grid(True, color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.legend(loc="upper right", frameon=False, fontsize=8, ncol=2)
    zx, zy = y[0] - P["c"], y[1] - P["c"]
    env = np.sqrt(zx**2 + zy**2)
    b, dl = P["b"], P["delta_MHz"]
    model_env = (
        P["A"]
        * np.exp(-grid / P["tau_prime_us"])
        * np.sqrt(b**2 + (1 - b) ** 2 + 2 * b * (1 - b) * np.cos(4 * np.pi * dl * grid))
    )
    ax = axes[2]
    nodes = [m / (4 * dl) for m in (1, 3, 5, 7, 9, 11) if m / (4 * dl) <= 63]
    for x in nodes:
        ax.axvline(x, color=INK_2, lw=0.9, ls=(0, (1, 2)), zorder=1)
    ax.plot([], [], color=INK_2, lw=0.9, ls=(0, (1, 2)), label="P's nodes, odd multiples of 1 / (4δ)")
    ax.plot(grid, model_env, color=INK, lw=1.4, zorder=2, label="P's envelope")
    ax.plot(t[0], env, "o", ms=4.2, color=RAMP[4], zorder=3, label="measured |z|, centred on P's c")
    ax.axvline(10.45, color=SERIES_2, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.text(10.75, 0.53, "the wait test's own wait, 10.45 µs", fontsize=8, color=INK, va="center")
    ax.set_ylim(0, 0.56)
    ax.set_xlim(-1, 64)
    ax.set_xticks(range(0, 64, 8))
    ax.set_xlabel("wait, µs (as scheduled)")
    ax.set_ylabel("envelope |z|")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=False, fontsize=8)
    d = an["deciding"]
    lo, hi = d["delta_ci90_kHz"]
    blo, bhi = d["b_ci90"]
    axes[0].set_title("Qubit 143: one line or two", loc="left", fontsize=10.5, color=INK, pad=24)
    fig.text(
        0.125,
        0.955,
        f"{an['verdict']}: held-out error {d['held_out_error_S']:.4f} (S) against {d['held_out_error_P']:.4f} (P); "
        f"δ {P['delta_MHz'] * 1e3:.2f} kHz ({lo:.2f} to {hi:.2f}); b {P['b']:.3f} ({blo:.3f} to {bhi:.3f}).\n"
        "ibm_fez, test 7, 16 October 2026, one job; points from the counts, fits on the even waits, as the rule fixed "
        "them.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "two-lines-143")


# --------------------------------------------------------------------------- 15 and 16. finding 30
def _span_rows(job: dict) -> list:
    wd = job["qubits"]["143"]["waits"]["monitor"]
    q = wd["quadrature_of_record"]
    return [(s, s[q]) for s in wd["spans"] if q in s]


def diagram_sweep_series(out: Path):
    """Finding 30, test 17's long job (B1) on ibm_fez's qubit 143: each span's sweep series in its quadrature of record,
    Y, the mean over the span's whole repeats at each returned shot index, with the span's threshold between the two
    states and its duty, correlation time and sharing ratio. The series are the read's, as test 17's record publishes
    them; the times are on the sweep clock."""
    rec = archive.load("ibm_fez/t17-long-monitor.json")
    job = rec["archived"]["per_shot_read"]["jobs"]["B1"]
    rows = _span_rows(job)
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 5.4), sharey=True)
    for ax, (s, r) in zip(axes.flat, rows):
        m = np.asarray(r["sweep_means"])
        idx = np.arange(len(m))
        ax.plot(idx, m, color=SERIES_1, lw=0.55)
        ax.axhline(r["threshold"], color=INK, lw=0.9, ls=(0, (4, 3)))
        ax.set_ylim(0, 1)
        ax.set_xlim(0, len(m))
        ax.set_xticks([0, 250, 500, 750, 1000])
        ax.yaxis.grid(True, color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.set_title(
            f"span {s['span']}: duty {r['duty_b']:.3f}, τ_c {r['tau_c_s']:.2f} s, ratio {r['ratio']:.1f}",
            loc="left",
            fontsize=8.5,
            color=INK,
        )
    for ax in axes[1]:
        ax.set_xlabel("returned shot index in the span")
    for ax in axes[:, 0]:
        ax.set_ylabel("mean over repeats, Y")
    title = "Qubit 143, test 17's long job: the sweep series of each span"
    fig.suptitle(title, x=0.07, y=0.99, ha="left", fontsize=10.5)
    fig.text(
        0.07,
        0.945,
        "ibm_fez, 19 October 2026, one job of 600 positions, six execution spans, every span SHARED. Each point is the "
        "mean of the span's\n48 to 50 whole repeats at one returned index; dashed, the span's threshold between the "
        "two states.",
        fontsize=8.5,
        color=INK_2,
        va="top",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.87))
    save(fig, out, "sweep-series-143")


def diagram_duties_by_span(out: Path):
    """Finding 30: the duty of every monitor span of test 11's third day (jobs 2 and 3) and of test 17's long job, on
    the weight's branch, each with its error as a time average, and each run's mean over its six spans. The numbers are
    the reads', as tests 16's and 17's records publish them."""
    d3 = archive.load("ibm_fez/t16-day3-per-shot-read.json")["archived"]["analysis"]["jobs"]
    t17 = archive.load("ibm_fez/t17-long-monitor.json")["archived"]["per_shot_read"]["jobs"]["B1"]
    runs = [
        (
            "test 11, day 3, 19 October, about 04:15 UTC",
            [s for k in ("d3-job2", "d3-job3") for s in _span_rows(d3[k])],
            SERIES_1,
            ["job 2, span 0", "span 1", "span 2", "job 3, span 0", "span 1", "span 2"],
        ),
        (
            "test 17, the long job, 19 October, about 17:10 UTC",
            _span_rows(t17),
            SERIES_2,
            [f"span {i}" for i in range(6)],
        ),
    ]
    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    x0, ticks, labels = 0, [], []
    for name, rows, colour, lab in runs:
        x = np.arange(x0, x0 + len(rows))
        w = [s["w_duty"] for s, _ in rows]
        sd = [r["telegraph_sd"] for _, r in rows]
        ax.errorbar(x, w, yerr=sd, fmt="o", ms=5, color=colour, ecolor=colour, elinewidth=1.1, capsize=3, label=name)
        mean = float(np.mean(w))
        ax.plot([x[0] - 0.3, x[-1] + 0.3], [mean, mean], color=colour, lw=1.2, ls=(0, (4, 3)))
        ax.text(x[-1] + 0.4, mean, f"mean {mean:.3f}", fontsize=8, color=INK, va="center")
        ticks += list(x)
        labels += lab
        x0 += len(rows) + 1.5
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_ylim(0.1, 0.55)
    ax.set_ylabel("duty on the weight's branch")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=False, fontsize=8)
    ax.set_title(
        "Qubit 143: the duty of each monitor span, with its error as a time average",
        loc="left",
        fontsize=10.5,
        color=INK,
        pad=22,
    )
    fig.text(
        0.125,
        0.905,
        "ibm_fez; bars, each span's error as a time average; dashed, each run's mean over its six spans. NO CHANGE at "
        "every boundary of both runs.",
        fontsize=8.5,
        color=INK_2,
    )
    save(fig, out, "duties-by-span-143")


# --------------------------------------------------------------------------- 17 and 18. finding 31
def _scan_split(job1: dict) -> tuple:
    """A scan's δ in kHz, from P's fit, with the 90% interval of its deciding bootstrap."""
    a = job1["analysis"] if "analysis" in job1 else job1
    lo, hi = a["deciding"]["delta_ci90_kHz"]
    return a["fits"]["P"]["params"]["delta_MHz"] * 1e3, lo, hi


def diagram_split_by_date(out: Path):
    """Finding 31: qubit 143's split δ on the four dates its scan ran (test 7, test 11 on days 2 and 3, test 20), each
    from its own record, with the 90% interval of its deciding bootstrap. The dates are categories, not to scale."""
    scans = [
        ("16 October\ntest 7", archive.load("ibm_fez/t7-ramsey-xy.json")["archived"]["analysis"]),
        (
            "17 October\ntest 11, day 2",
            archive.load("ibm_fez/t11-day2-monitor.json")["archived"]["analysis"]["jobs"]["1"],
        ),
        (
            "19 October\ntest 11, day 3",
            archive.load("ibm_fez/t11-day3-monitor.json")["archived"]["analysis"]["jobs"]["1"],
        ),
        ("17 November\ntest 20", archive.load("ibm_fez/t20-fifth-date.json")["archived"]["analysis"]["jobs"]["1"]),
    ]
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    for i, (_name, rec) in enumerate(scans):
        d, lo, hi = _scan_split(rec)
        colour = SERIES_2 if i == len(scans) - 1 else SERIES_1
        ax.errorbar(
            [i], [d], yerr=[[d - lo], [hi - d]], fmt="o", ms=6, color=colour, ecolor=colour, elinewidth=1.3, capsize=4
        )
        ax.text(i + 0.12, d, f"{d:.2f} kHz\n({lo:.2f} to {hi:.2f})", fontsize=8, color=INK, va="center")
    ax.set_xticks(range(len(scans)))
    ax.set_xticklabels([n for n, _ in scans], fontsize=8.5)
    ax.set_xlim(-0.4, len(scans) - 0.1)
    ax.set_ylim(44.5, 45.2)
    ax.set_ylabel("δ, half the split (kHz)")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title(
        "Qubit 143: the split on four dates, with its 90% interval", loc="left", fontsize=10.5, color=INK, pad=38
    )
    ax.text(
        0.0,
        1.02,
        "ibm_fez; each point is P's δ from test 7's analysis of that date's scan, each bar its bootstrap's 90% "
        "interval.\nThe dates are not to scale.",
        fontsize=8.5,
        color=INK_2,
        va="bottom",
        transform=ax.transAxes,
    )
    save(fig, out, "split-by-date-143")


def diagram_duties_by_span_t20(out: Path):
    """Finding 31: the duty of each monitor span of test 20 (jobs 2 and 3, 17 November 2026), on the weight's branch,
    each with its error as a time average, and the run's mean over its six spans. The numbers are the read's, as test
    20's record publishes them."""
    t20 = archive.load("ibm_fez/t20-fifth-date.json")["archived"]["per_shot_read"]["jobs"]
    rows = [s for k in ("job2", "job3") for s in _span_rows(t20[k])]
    labels = ["job 2, span 0", "span 1", "span 2", "job 3, span 0", "span 1", "span 2"]
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = np.arange(len(rows))
    w = [s["w_duty"] for s, _ in rows]
    sd = [r["telegraph_sd"] for _, r in rows]
    ax.errorbar(x, w, yerr=sd, fmt="o", ms=5, color=SERIES_1, ecolor=SERIES_1, elinewidth=1.1, capsize=3)
    mean = float(np.mean(w))
    ax.plot([x[0] - 0.3, x[-1] + 0.3], [mean, mean], color=SERIES_1, lw=1.2, ls=(0, (4, 3)))
    ax.text(x[-1] + 0.4, mean, f"mean {mean:.3f}", fontsize=8, color=INK, va="center")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_xlim(-0.5, len(rows) + 0.6)
    ax.set_ylim(0.1, 0.6)
    ax.set_ylabel("duty on the weight's branch")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title(
        "Qubit 143 on 17 November 2026: the duty of each monitor span, with its error as a time average",
        loc="left",
        fontsize=10.5,
        color=INK,
        pad=38,
    )
    ax.text(
        0.0,
        1.02,
        "ibm_fez, test 20's jobs 2 and 3; bars, each span's error as a time average; dashed, the run's mean over "
        "its six spans.\nNO CHANGE at every boundary of both jobs.",
        fontsize=8.5,
        color=INK_2,
        va="bottom",
        transform=ax.transAxes,
    )
    save(fig, out, "duties-by-span-143-t20")


def diagram_split_by_date_t22(out: Path):
    """Finding 34: qubit 143's split δ on the five dates its scan ran (test 7, test 11 on days 2 and 3, tests 20 and
    22), each from its own record, with the 90% interval of its deciding bootstrap. The dates are categories, not to
    scale. Finding 31's figure of four dates is left as it was published."""
    scans = [
        ("16 October\ntest 7", archive.load("ibm_fez/t7-ramsey-xy.json")["archived"]["analysis"]),
        (
            "17 October\ntest 11, day 2",
            archive.load("ibm_fez/t11-day2-monitor.json")["archived"]["analysis"]["jobs"]["1"],
        ),
        (
            "19 October\ntest 11, day 3",
            archive.load("ibm_fez/t11-day3-monitor.json")["archived"]["analysis"]["jobs"]["1"],
        ),
        ("17 November\ntest 20", archive.load("ibm_fez/t20-fifth-date.json")["archived"]["analysis"]["jobs"]["1"]),
        ("17 December\ntest 22", archive.load("ibm_fez/t22-sixth-date.json")["archived"]["analysis"]["jobs"]["2"]),
    ]
    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    for i, (_name, rec) in enumerate(scans):
        d, lo, hi = _scan_split(rec)
        colour = SERIES_2 if i == len(scans) - 1 else SERIES_1
        ax.errorbar(
            [i], [d], yerr=[[d - lo], [hi - d]], fmt="o", ms=6, color=colour, ecolor=colour, elinewidth=1.3, capsize=4
        )
        ax.text(i + 0.12, d, f"{d:.2f} kHz\n({lo:.2f} to {hi:.2f})", fontsize=8, color=INK, va="center")
    ax.set_xticks(range(len(scans)))
    ax.set_xticklabels([n for n, _ in scans], fontsize=8.5)
    ax.set_xlim(-0.4, len(scans) - 0.1)
    ax.set_ylim(44.5, 45.2)
    ax.set_ylabel("δ, half the split (kHz)")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title(
        "Qubit 143: the split on five dates, with its 90% interval", loc="left", fontsize=10.5, color=INK, pad=38
    )
    ax.text(
        0.0,
        1.02,
        "ibm_fez; each point is P's δ from test 7's analysis of that date's scan, each bar its bootstrap's 90% "
        "interval.\nThe dates are not to scale.",
        fontsize=8.5,
        color=INK_2,
        va="bottom",
        transform=ax.transAxes,
    )
    save(fig, out, "split-by-date-143-t22")


def diagram_duties_by_span_t22(out: Path):
    """Finding 34: the duty of each monitor span of test 22 (17 December 2026) as Sandhi version 5's card reads it,
    with the sd the card prints beside each: M0 before the scan, then M1 and M2. The span that was not read is drawn
    open; the duty bet's bounds for a span are dotted, and the mean of the five read spans of M1 and M2 is dashed."""
    import json

    card = json.loads((archive.data_dir() / "desk" / "sandhi" / "v5" / "sandhi-v5-card-t22.json").read_text())
    rows = card["m0_spans"] + card["monitor_spans"]
    labels = [("" if s["span"] else f"{s['job']}, ") + f"span {s['span']}" for s in rows]
    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    lo, hi = (float(v) for v in card["rules"]["SPAN_DUTY"])
    for y in (lo, hi):
        ax.plot([-0.5, len(rows) - 0.5], [y, y], color=MUTED, lw=1.0, ls=(0, (1, 2)))
    ax.text(len(rows) - 0.45, hi, f"span bounds\n{lo:.2f} to {hi:.2f}", fontsize=7.5, color=INK_2, va="center")
    for i, s in enumerate(rows):
        colour = SERIES_2 if s["job"] == "M0" else SERIES_1
        face = colour if s["read"] else "white"
        ax.errorbar(
            [i],
            [s["duty"]],
            yerr=[s["duty_sd"]],
            fmt="o",
            ms=5,
            color=colour,
            mfc=face,
            ecolor=colour,
            elinewidth=1.1,
            capsize=3,
        )
    read = [s["duty"] for s in card["monitor_spans"] if s["read"]]
    mean = float(np.mean(read))
    ax.plot([2.7, len(rows) - 0.7], [mean, mean], color=SERIES_1, lw=1.2, ls=(0, (4, 3)))
    ax.text(len(rows) - 0.45, mean, f"mean of the\nfive read, {mean:.3f}", fontsize=7.5, color=INK, va="center")
    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_xlim(-0.5, len(rows) + 1.2)
    ax.set_ylim(0.1, 0.6)
    ax.set_ylabel("duty in the high state")
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title(
        "Qubit 143 on 17 December 2026: the duty of each monitor span, as version 5's card reads it",
        loc="left",
        fontsize=10.5,
        color=INK,
        pad=38,
    )
    ax.text(
        0.0,
        1.02,
        "ibm_fez, test 22; M0 before the scan, M1 and M2 after it; bars, the sd the card prints beside each duty;"
        "\nopen, the span that was not read, which enters no bet.",
        fontsize=8.5,
        color=INK_2,
        va="bottom",
        transform=ax.transAxes,
    )
    save(fig, out, "duties-by-span-143-t22")


def diagram_bias_against_asymmetry_t23(out: Path):
    """Finding 35: each of the 156 qubits of ibm_fez in test 23's job A (17 December 2026), its bias b after a Hadamard
    against its readout asymmetry a measured in the same job, as the job's card gives them, with the line b = a that the
    formula draws, of slope one, and the constant the words compare it with. The left panel has every qubit; the right,
    the same axes drawn close, with the qubits beyond it left to the left panel."""
    rec = archive.load("ibm_fez/t23-asymmetry-and-hadamard.json")
    card = rec["archived"]["cards"]["A"]
    rows = card["per_qubit"]
    a = np.array([r["a"] for r in rows])
    b = np.array([r["b"] for r in rows])
    c = card["measured"]["all"]["constant"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.3))
    for ax, lim in ((ax1, (-0.22, 0.05)), (ax2, (-0.03, 0.03))):
        ax.plot(lim, lim, color=INK_2, lw=1.0, ls=(0, (4, 3)), zorder=1)
        ax.plot(lim, [c, c], color=SERIES_2, lw=1.0, ls=(0, (1, 2)), zorder=1)
        inside = (a >= lim[0]) & (a <= lim[1]) & (b >= lim[0]) & (b <= lim[1])
        ax.scatter(a[inside], b[inside], s=12, color=SERIES_1, alpha=0.75, lw=0, zorder=2)
        ax.set_xlim(*lim)
        ax.set_ylim(*lim)
        ax.set_aspect("equal")
        ax.set_xlabel("measured asymmetry a = (e01 − e10) / 2")
        ax.grid(True, color=GRID, lw=0.8)
        ax.set_axisbelow(True)
    ax1.set_ylabel("bias b after the Hadamard")
    for r in rows:
        if r["qubit"] in (72, 149):
            ax1.annotate(
                f"qubit {r['qubit']}",
                (r["a"], r["b"]),
                xytext=(8, -4 if r["qubit"] == 149 else 4),
                textcoords="offset points",
                fontsize=8,
                color=INK,
            )
    ax1.text(-0.07, -0.08, "b = a", fontsize=8, color=INK_2, ha="left", va="top")
    ax2.text(0.028, 0.021, "b = a", fontsize=8, color=INK_2, ha="right", va="top")
    ax2.text(0.029, c + 0.001, f"the constant, {c:.4f}", fontsize=8, color=INK, ha="right", va="bottom")
    n_out = int(np.sum(~((a >= -0.03) & (a <= 0.03) & (b >= -0.03) & (b <= 0.03))))
    ax2.set_title(f"drawn close; {n_out} qubits lie beyond these axes", fontsize=9, color=INK_2, loc="left")
    ax1.set_title("every qubit read", fontsize=9, color=INK_2, loc="left")
    fig.suptitle(
        "ibm_fez on 17 December 2026, test 23's job A: each qubit's bias after a Hadamard "
        "against its measured asymmetry",
        x=0.06,
        ha="left",
        fontsize=10.5,
        color=INK,
    )
    save(fig, out, "bias-against-asymmetry-t23")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "diagrams")
    a = ap.parse_args(argv)
    diagram_kept_share(a.out)
    diagram_chip_map(a.out)
    diagram_three_checks(a.out)
    diagram_pipeline(a.out)
    diagram_payoff(a.out)
    diagram_seal(a.out)
    diagram_kickoff(a.out)
    diagram_whole_chip_days(a.out)
    diagram_map_explainer(a.out)
    diagram_reuse_wait(a.out)
    diagram_wait_test_hardware(a.out)
    diagram_phase_sweep(a.out)
    diagram_leftover(a.out)
    diagram_two_lines(a.out)
    diagram_sweep_series(a.out)
    diagram_duties_by_span(a.out)
    diagram_split_by_date(a.out)
    diagram_duties_by_span_t20(a.out)
    diagram_split_by_date_t22(a.out)
    diagram_duties_by_span_t22(a.out)
    diagram_bias_against_asymmetry_t23(a.out)
    print(f"wrote 18 diagrams (SVG and PNG) to {a.out}")


if __name__ == "__main__":
    main()
