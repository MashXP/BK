#!/usr/bin/env python3
"""Plots the beta-amylase report figures from the CSVs in this directory.

Four figures, in the order the report uses them:
    Figures/curve.pdf          --- glucose standard curve, standards in 3.0 mL tubes, plus
                                    the least-squares line on the five standards
    Figures/bradford.pdf       --- Bradford BSA curve, the line on the five standards,
                                    and the four precipitation cuts read on that line
    Figures/elution_long.pdf   --- long column, 37 fractions, A280 read at 5 fold
    Figures/elution_short.pdf  --- short column, 70 fractions, A280 read at 3 fold

The standard curve x is the standard tube's own concentration: 0, 0.2, 0.4, 0.6,
0.8, 1.0 mg/mL from 0, 0.06, 0.12, 0.18, 0.24, 0.30 mL of the 1 % (w/v) glucose
stock (10 mg/mL), each standard in a 3.0 mL tube with 1.25 mL of 1x PBS, 0.25 mL
of 1 % starch and 0.5 mL DNS, boiled 15 min, the same tube the samples run in. The
blank tube has no glucose and no recorded reading: the machine is zeroed with it, so it
is not plotted and not a fit point. The fit stays on the five standards, so the fitted
range is x_lo = 0.2 to x_hi = 1.0 mg/mL.

The elution figures are line graphs of the recorded A280 against the fraction number.
The volume per fraction was not recorded, so the x axis is the fraction number. Nothing
is filtered, shaded, annotated, faceted or converted: every recorded reading is plotted
as recorded, and a negative reading stays negative on the axis. The activity chain, the
fitted range and the dilution factor live in procedural_calc.py, which computes the
numbers the report quotes; this script draws the recorded readings only. The DNS
screening readings on the fractions are drawn nowhere: 13 of the 107 collected tubes
carry a screening reading, so a trace over the whole run cannot be drawn from them.

The Bradford figure draws the fitted band 2000--10000 µg, the line on the five standards,
and the four precipitation cuts read on that line: cuts 2, 3 and 4 land above the top
standard, and a single Bradford run has no in-range re-run, so the figure shows them as
points outside the band. The extrapolation is visible in the plot, not implied by the caption.

Refuses to draw on empty data, so a figure in the report is never a placeholder
that silently looks like a result. --demo plots the course notes' assumed values,
labelled as assumed, to prove the plotting path end to end.

matplotlib is not in the system python, so run it as:
    cd Scripts
    uv run --with matplotlib,numpy python generate_plots.py
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIGURES = os.path.abspath(os.path.join(HERE, "..", "Figures"))

DEMO_STANDARDS = [(0.0, 0.0), (0.2, 0.168), (0.4, 0.340), (0.6, 0.500),
                  (0.8, 0.666), (1.0, 0.832)]


def read_rows(fname, keys):
    path = os.path.join(HERE, fname)
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, newline="") as f:
        for raw in csv.DictReader(f):
            row = {}
            for k in keys:
                v = (raw.get(k) or "").strip()
                if v == "":
                    row[k] = None
                else:
                    try:
                        row[k] = float(v)
                    except ValueError:
                        row[k] = v
            rows.append(row)
    return rows


def least_squares(points):
    n = len(points)
    mx = sum(p[0] for p in points) / n
    my = sum(p[1] for p in points) / n
    sxx = sum((p[0] - mx) ** 2 for p in points)
    sxy = sum((p[0] - mx) * (p[1] - my) for p in points)
    a = sxy / sxx
    return a, my - a * mx


def r_squared(points, a, b):
    ys = [p[1] for p in points]
    mean = sum(ys) / len(ys)
    sse = sum((p[1] - (a * p[0] + b)) ** 2 for p in points)
    sst = sum((y - mean) ** 2 for y in ys)
    return 1.0 - sse / sst


def fit_string(a, b, r2):
    """Legend text in mathtext, the slope written on one significant power of ten, so the
    printed coefficients are the ones the report quotes: a_B = 5.2350e-5, b_B = 0.9665."""
    s = "%.4e" % a
    mant, exp = s.split("e")
    e = int(exp)
    mant = mant.replace(".", "")
    mant = mant[0] + "." + mant[1:]
    return r"$A_{595} = %s \times 10^{%d}\,x + %.4f$, $R^2 = %.5f$" % (mant, e, b, r2)


def bradford(plt, demo):
    """Bradford BSA curve as run, with the four precipitation cuts read on the same fit.

    The cuts land above the fitted series, so the band 2000--10000 µg is drawn and the
    above-band points are marked: the extrapolation shows up in the figure, not in the caption.
    Refuses to draw on empty data."""
    std = read_rows("bradford.csv", ["tube", "ug_BSA", "A595"])
    pts = [(r["ug_BSA"], r["A595"]) for r in std
           if isinstance(r["ug_BSA"], float) and isinstance(r["A595"], float)]
    if len(pts) < 3:
        print("NO DATA: bradford.csv carries no standards with readings")
        return
    a, b = least_squares(pts)
    r2 = r_squared(pts, a, b)
    x_lo = min(p[0] for p in pts)
    x_hi = max(p[0] for p in pts)
    cuts = []
    for r in read_rows("bradford_samples.csv", ["sample", "df", "sample_uL", "A595"]):
        if isinstance(r["A595"], float) and isinstance(r["sample_uL"], float) and r["sample_uL"] > 0:
            ug = (r["A595"] - b) / a
            cuts.append((r["sample"], ug, r["A595"], x_lo <= ug <= x_hi))
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.axvspan(x_lo, x_hi, color="grey", alpha=0.18, linewidth=0)
    ax.plot([x_lo, x_hi], [a * x_lo + b, a * x_hi + b], "-", label=fit_string(a, b, r2))
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "o",
            label="BSA standards, %d--%d $\\mu$g in the tube" % (x_lo, x_hi))
    if cuts:
        ax.plot([c[1] for c in cuts], [c[2] for c in cuts], "s",
                label="precipitation cuts")
    ax.axvline(x_hi, color="k", linestyle="--", linewidth=0.7)
    ax.set_xlabel("BSA in the tube ($\\mu$g)")
    ax.set_ylabel("$A_{595}$")
    ax.set_xlim(0, max(x_hi, max([c[1] for c in cuts], default=x_hi)) + 800)
    ax.legend(loc="lower right", fontsize=7)
    if demo:
        ax.set_title("course notes' assumed values", fontsize=9, color="darkred")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, "bradford.pdf"))
    plt.close(fig)
    print("Bradford fit: a_B = %.10f, b_B = %.7f, R2 = %.8f, fitted %d--%d ug" % (a, b, r2, x_lo, x_hi))
    for name, ug, a595, ok in cuts:
        print("  %s: A595 %.3f -> %.4f ug, %s" % (name, a595, ug, "in range" if ok else "OUTSIDE"))


def main():
    # matplotlib is not in the system python on this machine; the script is run as
    # `uv run --with matplotlib,numpy python generate_plots.py`. Import failure is
    # reported as that instruction, not as a traceback.
    try:
        import matplotlib
    except ImportError:
        print("matplotlib is not installed. Run: uv run --with matplotlib,numpy python generate_plots.py")
        return
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    demo = "--demo" in sys.argv
    os.makedirs(FIGURES, exist_ok=True)

    # standard curve
    if demo:
        pts = DEMO_STANDARDS
    else:
        rows = read_rows("standard_curve.csv", ["tube", "x_mg_per_mL", "A540"])
        pts = [(r["x_mg_per_mL"], r["A540"]) for r in rows
               if r["x_mg_per_mL"] is not None and r["A540"] is not None]
    if len(pts) < 3:
        print("NO DATA: standard curve needs at least 3 points")
        return
    fit_pts = [p for p in pts if p[0] > 0.0]
    a, b = least_squares(fit_pts)
    r2 = r_squared(fit_pts, a, b)
    x_lo = min(p[0] for p in fit_pts)
    x_hi = max(p[0] for p in fit_pts)
    a_lo, a_hi = a * x_lo + b, a * x_hi + b
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(xs, ys, "o", label="glucose standards, 3.0 mL tubes")
    ax.plot([x_lo, x_hi], [a_lo, a_hi], "-",
            label="$A_{540} = %.4f\\,x %+.4f$, $R^2 = %.5f$" % (a, b, r2))
    ax.set_xlabel("glucose in the standard's own 3.0 mL tube (mg/mL)")
    ax.set_ylabel("$A_{540}$")
    ax.set_xlim(-0.04, x_hi + 0.04)
    ax.legend(loc="lower right", fontsize=8)
    if demo:
        ax.set_title("course notes' assumed values, their 10 mL basis",
                     fontsize=9, color="darkred")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, "curve.pdf"))
    plt.close(fig)

    bradford(plt, demo)

    def elution(fname, outfile, header):
        rows = read_rows(fname, ["fraction", "A280", "screen_A540"])
        read = [(int(r["fraction"]), r["A280"]) for r in rows
                if isinstance(r["A280"], float)]
        screened = {int(r["fraction"]) for r in rows if isinstance(r["screen_A540"], float)}
        if not read:
            print("NO DATA: %s carries no screening readings" % fname)
            return
        last = max(f for f, v in read)
        fig, ax = plt.subplots(figsize=(7, 3.2))
        ax.plot([f for f, v in read], [v for f, v in read], "-", linewidth=1.0)
        ax.axhline(0.0, color="k", linewidth=0.6)
        ax.set_xlabel("fraction number")
        ax.set_ylabel("A$_{280}$")
        ax.set_xlim(1, last)
        ax.set_title(header, fontsize=9)
        ax.set_xticks(range(1, last + 1))
        ax.set_xticklabels([str(f) for f in range(1, last + 1)])
        for lab in ax.get_xticklabels():
            if int(lab.get_text()) in screened:
                lab.set_fontweight("bold")
        ax.tick_params(axis="x", labelsize=6, rotation=90, length=2)
        ax.tick_params(axis="y", labelsize=7)
        if last > 40:
            # 70 labels on one row overlap: stagger every second label down so each
            # number has its own column, and the bold marks stay readable.
            for lab in ax.get_xticklabels():
                if int(lab.get_text()) % 2 == 0:
                    x, y = lab.get_position()
                    lab.set_position((x, y - 0.13))
        fig.tight_layout()
        fig.savefig(os.path.join(FIGURES, outfile))
        plt.close(fig)

    if demo:
        print("demo mode has no fraction data; elution figures need the recorded CSVs")
        return
    elution("fractions_run2.csv", "elution_long.pdf",
            "long column, 37 fractions, read at 5 fold dilution")
    elution("fractions_run1.csv", "elution_short.pdf",
            "short column, 70 fractions, read at 3 fold dilution")
    print("FINISHED", file=sys.stderr)


if __name__ == "__main__":
    main()
