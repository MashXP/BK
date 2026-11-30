#!/usr/bin/env python3
"""Computes the beta-amylase report numbers from the CSVs in this directory.

The activity chain is encoded once here, so the traps cannot recur:
  - the assay tube is 1.75 mL: 1 mL of diluted sample + 0.25 mL of 1 % starch + 0.5 mL DNS,
    boiled 15 min, read at 540 nm. There is no 9 mL of PBS and no 10.5 mL final volume in this
    run. Writing the tube as 10.5 mL multiplies m by 10.5, and dividing by a 0.2 mL enzyme
    volume multiplies every activity again, so the old chain landed every figure ~158 fold high.
  - the machine is zeroed with the blank tube at every measurement: 0.25 mL starch + 1 mL buffer
    + 0.5 mL DNS. The standards carry the same 0.25 mL of starch as the samples, so no substrate
    blank BS is needed, the run has no enzyme blank BE, and no A_corr equation sits between the
    reading and C. The blank tube's own reading is not recorded.
  - the basis for C is the group's equation C = 1.16 A540 + 0.0776, mg glucose per mL of the 1 mL
    of measuring solution, R^2 0.995. The plotted fit A = 0.859x - 0.0644, fitted on the CSV
    points, is what Figure 4 draws. Its inverted least-squares slope (1/a = 1.1641444,
    -b/a = 0.0749709) is NOT the basis: a fitted inverse and the group's equation give a
    different C at the same reading, so the basis is fixed as C_A and C_B and never fitted.
  - m = C x 1 mL, the mass in the 1 mL of measuring solution that went into the tube. Reading m
    on the 10.5 mL tube, on the 1.25 mL pre-DNS volume, or on the 1.75 mL tube, is a mass the
    chain never measured.
  - n = m x 1000/180.156, in umol of glucose equivalent, glucose molar mass 180.156 g/mol. One
    maltose is read as ONE reducing-end equivalent, one umol of glucose equivalent, not two
    glucose equivalents: maltose has one reducing end, and DNS colour intensity varies with the
    sugar, so every figure is a glucose-equivalent figure (Miller, 1959).
  - U/mL = n x DF / (t x V), t = 5 min, V = 1 mL of the diluted sample in the tube. Dividing by a
    0.2 mL enzyme volume multiplies every activity by 5; the 1 mL in the tube is the divisor.
  - the band test is on the standards' own A540 band, a_lo = 0.115 to a_hi = 0.818. A reading
    above a_hi is diluted further, not extrapolated; a reading below a_lo, or below the blank
    tube, sits at the detection limit and gives no activity number. A c converted from an
    out-of-band reading is not a number.
  - the standards as run are six 3.0 mL tubes carrying 0.25 mL of 1 % starch: 0, 0.2, 0.4, 0.6,
    0.8, 1.0 mg glucose per mL. x in the CSV is mg glucose per mL of its own tube, so the stock
    volume per tube is x x 3.0 / 10.0 and the glucose mass per tube is x x 3.0. Recording a
    standard on a 10 mL tube puts stock_mL and glucose_mg on the wrong basis while x happens to
    match, which hides the mistake.
  - the glucose standard is made in the same buffer as the samples, so the curve measures the
    same matrix the samples sit in.
  - one reading per tube. The run made no replicates, so the assay worksheet carries a single
    A_s column and no spread is computed: the absorbance-noise estimate is the only precision
    figure. A worksheet with A_s1/A_s2/A_s3 slots implies a triplicate the run never made, and a
    single reading cannot show its own spread.
  - the screening is the same 1.75 mL tube on a diluted fraction: DF = 3 on the short column and
    DF = 5 on the long, so the 1 mL of measuring solution is 1/3 mL fraction + 2/3 mL PBS at DF 3
    and 0.2 mL fraction + 0.8 mL PBS at DF 5. The screening plate blank (sheet 1 row 1--1,
    540.0 nm, 18/11/2026, 0.099) is subtracted from every screening reading before C, so every c
    from a screening reading drops by C_A x blank. The quantitative pellet reads are NOT
    blank-corrected: the machine is zeroed with the blank tube at each measurement, and no BE row
    exists in the run's data.
  - yield denominators use the volume actually processed, recorded in stage_volumes.csv, never the
    planned volume. A yield above 100 % for a precipitation step is a volume recorded wrongly, and
    is flagged.
  - the plotted fit is fitted to the measured points, never taken from a quoted intercept, because
    the intercept dominates at low absorbance; the C basis stays the group's equation.
  - the CSV header key is x_mg_per_mL (capital L); reading a lower-case key returns nothing and
    the curve comes up empty.
  - Protein is Bradford only (bradford.csv standards, bradford_samples.csv cut samples,
    protein.csv stage rows): no A260 reading exists anywhere in the run, so the
    Warburg 1.55/0.77 protein formula and the A280/A260 purity index are not in the
    toolkit and are not in the report. The dye number is BSA-equivalent, so the protein
    basis is printed with the specific activity, and a stage with no Bradford row has no
    protein number. ug/uL equals mg/mL, so (A595 - b_B)/a_B divided by the sample volume
    in uL times the dilution factor gives mg/mL with no extra factor of 1000.
    A sample reading above the top BSA standard is not converted, EXCEPT for the four
    precipitation cuts: the Bradford was run once in this run, so no in-range re-run of the
    above-standard tubes exists, and the user's rule is to read cuts 2--4 as extrapolations on
    the same fit, with the cut 1 supernatant standing as Extract 1's protein and the cut 4
    pellet as Crude Enzyme 2's. Cut 1 is inside the fitted series, so it is not extrapolated.
  - ammonium sulfate is added as solid, so there is no volume formula for it.
    Cuts 1--3 assume no volume increase: their saturation is computed on the 30.0 mL of
    Extract 1, and 30.0 mL is printed in Table 21 as an assumption, not as a reading.
    Saturation is mass / (solubility at the working temperature x the volume AFTER the
    salt, solid), read from ams.csv. The salt is solid, so it adds no volume: every cut
    is read on the volume taken to the beaker, and that volume is the volume the extract
    started at.
  - refuse to compute on empty data: recorded lab numbers must be present. Missing
    stage readings are reported as missing, not skipped silently.

Run:
    python3 procedural_calc.py           # recorded data
    python3 procedural_calc.py --demo    # course notes' assumed values, proves the chain

Output: result_tables.txt, LaTeX tabular rows for the report tables.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GLUCOSE_M = 180.156          # g/mol, anhydrous D-glucose
T_MIN = 5.0                  # incubation, minutes
V_SAMPLE = 1.0               # mL of diluted sample in the tube: the mass basis and the divisor
V_STARCH = 0.25              # mL of 1 % starch, in the sample tube and in every standard
V_DNS = 0.5                  # mL of DNS
V_TUBE = 1.75                # sample tube: 1.0 sample + 0.25 starch + 0.5 DNS, no 9 mL PBS
V_PRE_DNS = 1.25             # sample + starch before the DNS
V_STD_TUBE = 3.0             # standard tube as run: stock + 0.25 starch + PBS to 3.0 mL
STOCK_MG_PER_ML = 10.0       # 1 % (w/v) glucose stock
C_A = 1.16                   # the group's basis, mg glucose per mL per A540
C_B = 0.0776                 # the group's basis, intercept in mg/mL
R2_ACCEPT = 0.98

STAGES = ["extract1", "crude2", "gel_pool"]
STAGE_LABEL = {"extract1": "Extract 1", "crude2": "Crude Enzyme 2",
               "gel_pool": "Gel pool"}

# Course notes label these "assumed values". Used only to prove the chain offline.
# The points are the notes' own, so the plotted fit reproduces the fit the notes quote
# (a = 0.8305714, b = 0.0023810, R2 = 0.99992317). The C basis is the group's equation,
# so the demo proves the chain's shape on the notes' readings, not this run's numbers:
# the standards as run carry 0.25 mL of starch in 3.0 mL tubes.
DEMO_STANDARDS = [("S0", 0.0, 0.0), ("S1", 0.2, 0.168), ("S2", 0.4, 0.340),
                  ("S3", 0.6, 0.500), ("S4", 0.8, 0.666), ("S5", 1.0, 0.832)]
DEMO_ASSAY = [
    ("extract1", "1:5", 5, 0.868),
    ("extract1", "1:10", 10, 0.450),
    ("extract1", "1:20", 20, 0.238),
    ("crude2", "1:20", 20, 0.751),
    ("gel_pool", "1:5", 5, 0.511),
]
DEMO_VOLUMES = {"extract1": 60.0, "crude2": 1.0, "gel_pool": None}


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
    if sxx == 0:
        return None
    a = sxy / sxx
    b = my - a * mx
    syy = sum((p[1] - my) ** 2 for p in points)
    r2 = (sxy ** 2) / (sxx * syy) if syy > 0 else 1.0
    return a, b, r2


def ams_saturation():
    """Saturation on the solid route, equation eq:satmass in the report:
    S = mass_g / (c_sat_g_per_mL x vol_final_mL), the volume in the beaker, unchanged by
    has dissolved. Returns None when a number is missing, so a saturation is
    never quoted from the nominal target percentage. c_sat is temperature
    dependent, so temp_C is recorded with it."""
    rows = read_rows("ams.csv", ["mass_g", "vol_final_mL", "temp_C", "c_sat_g_per_mL"])
    for r in rows:
        m = r.get("mass_g")
        v = r.get("vol_final_mL")
        c = r.get("c_sat_g_per_mL")
        if isinstance(m, float) and isinstance(v, float) and isinstance(c, float) and v > 0 and c > 0:
            return {"mass_g": m, "vol_final_mL": v, "c_sat": c,
                    "temp_C": r.get("temp_C"), "S": m / (c * v)}
    return None


def screen_plate_blank():
    """The screening plate blank, read from screen_blank.csv (plate, entry, date, wl_nm,
    A540): sheet 1 row 1--1, 540.0 nm, 18/11/2026, 0.099. The plate blank is the plate's
    reading of the blank tube (0.25 mL starch + 1 mL buffer + 0.5 mL DNS), and the screening
    chain subtracts it from every screening reading before C, so the plate's offset does not
    sit in c. The quantitative chain does not subtract it: the machine is zeroed with the
    blank tube at each measurement. Returns None when the file is absent, so the screening
    readings enter raw and the report reports the blank as unrecorded."""
    rows = read_rows("screen_blank.csv", ["plate", "entry", "date", "wl_nm", "A540"])
    vals = [r["A540"] for r in rows if isinstance(r.get("A540"), float)]
    if not vals:
        return None
    if len(vals) > 1:
        print("CHECK: screen_blank.csv has %d recorded plate blanks; the chain uses %s"
              % (len(vals), format(vals[0], ".3f")))
    return vals[0]


def activity(reading, blank, df, a_lo, a_hi):
    """The chain, Section 6.6 Activity chain, ONE reading per tube, on the 1.75 mL tube.
    blank is the screening plate blank; it is 0.0 on the quantitative reads, because the
    machine is zeroed with the blank tube at every measurement and the run recorded no
    enzyme blank. C is the group's equation C_A x A + C_B, not the inverted plotted fit:
    the two give a different C at the same reading, so the basis is fixed. m is the mass
    in the 1 mL of measuring solution that went into the tube, not in the 1.75 mL tube and
    not on a 10.5 mL final volume. U/mL divides by the 5 min incubation and the 1 mL of
    diluted sample, not by a 0.2 mL enzyme volume. in_range is the band test on the
    standards' own A540 band a_lo--a_hi: a reading above a_hi is diluted further, a reading
    below a_lo sits at the detection limit, and no activity is computed from either. No
    replicates were run, so the worksheet carries a single A_s column and no spread is
    computed: the absorbance-noise estimate in Section 6.11 is the only precision figure.
    A worksheet with A_s1/A_s2/A_s3 slots implies a triplicate the run never made, and a
    single reading cannot show its own spread."""
    a_corr = reading - blank
    c = C_A * a_corr + C_B
    m = c * V_SAMPLE
    n_umol = m * 1000.0 / GLUCOSE_M
    u_per_ml = n_umol * df / (T_MIN * V_SAMPLE)
    return {"a_corr": a_corr, "c": c, "m": m, "n": n_umol, "u_per_ml": u_per_ml,
            "in_range": a_lo <= a_corr <= a_hi, "below_blank": a_corr < 0.0}


def fmt(v, spec=".4f"):
    return " " if v is None else format(v, spec)


def main():
    demo = "--demo" in sys.argv
    lines = []
    warns = []

    # standard curve
    if demo:
        curve = [(x, y) for _, x, y in DEMO_STANDARDS]
        labels = [t for t, _, _ in DEMO_STANDARDS]
    else:
        rows = read_rows("standard_curve.csv", ["tube", "x_mg_per_mL", "A540"])
        pairs = [(r["x_mg_per_mL"], r["A540"]) for r in rows
                 if r["x_mg_per_mL"] is not None and r["A540"] is not None]
        curve = pairs
        labels = [str(r["tube"]) for r in rows
                  if r["x_mg_per_mL"] is not None and r["A540"] is not None]
    if len(curve) < 3:
        print("NO DATA: standard curve needs at least 3 measured points "
              "(fill standard_curve.csv, or run --demo)")
        return
    a, b, r2 = least_squares(curve)
    x_hi = max(p[0] for p in curve)
    x_lo = min(p[0] for p in curve)
    a_hi = max(p[1] for p in curve)
    a_lo = min(p[1] for p in curve)
    if x_hi > 1.15:
        warns.append("standard curve x reaches %s mg/mL. x must be mg glucose per mL of the "
                     "standard's own 3.0 mL tube, so the top standard is 1.0 mg/mL in 3.0 mL, "
                     "0.30 mL of the 10 mg/mL stock. A standard recorded on a 10 mL tube puts "
                     "stock_mL and glucose_mg on the wrong basis" % format(x_hi, ".4f"))

    lines.append("% --- standard curve, six 3.0 mL tubes carrying 0.25 mL of 1 % starch, x is "
                 "mg glucose per mL of the tube, the band is the standards' own A540 band ---")
    lines.append("plotted fit $A_{540} = %s x %s %s$ & $R^2 = %s$ & %s \\\\" % (
        format(a, ".4f"), "+" if b >= 0 else "-", format(abs(b), ".4f"), format(r2, ".8f"),
        "accepted" if r2 >= R2_ACCEPT else "REJECTED, R^2 below %.2f" % R2_ACCEPT))
    lines.append("basis for $C$: $C = %s A_{540} + %s$ mg glucose per mL of the 1 mL of measuring "
                 "solution, band $A_{540}$ %s--%s \\\\ \\hline"
                 % (format(C_A, ".2f"), format(C_B, ".4f"),
                    format(a_lo, ".3f"), format(a_hi, ".3f")))
    lines.append("\\hline")
    for label, (x, y) in zip(labels, curve):
        lines.append("%s & %s & %s \\\\" % (label, fmt(x, ".1f"), fmt(y, ".3f")))

    # ammonium sulfate, solid route
    ams = ams_saturation()
    lines.append("")
    lines.append("% --- ammonium sulfate, solid route ---")
    if ams:
        lines.append("mass %s g, $V_f$ %s mL, $c_{\\text{sat}}$ %s g/mL, %s\\,$^{\\circ}$C: saturation %s\\,\\%% \\\\ \\hline"
                     % (format(ams["mass_g"], ".2f"), format(ams["vol_final_mL"], ".2f"),
                        format(ams["c_sat"], ".3f"),
                        fmt(ams["temp_C"], ".1f"), format(ams["S"] * 100, ".1f")))
    else:
        lines.append("saturation not computable: ams.csv needs mass_g, vol_final_mL, c_sat_g_per_mL \\\\ \\hline")

    # precipitation supernatant DNS, single readings, 1.75 mL tube, no enzyme blank in the run
    lines.append("")
    lines.append("% --- precipitation, supernatant DNS at the staged cuts, 1.75 mL tube, "
                 "1 mL of diluted sample, DNS added, no PBS top-up ---")
    all_precip = [r for r in read_rows("precipitation.csv", ["sample", "A540", "df"])
                  if isinstance(r.get("A540"), float)]
    precip = [r for r in all_precip if "blank" not in str(r["sample"]).lower()]
    if precip:
        lines.append("\\textbf{Supernatant} & \\textbf{A\\_540} & \\textbf{$C$ (mg/mL)} & "
                     "\\textbf{$m$ in 1 mL (mg)} & \\textbf{$n$ ($\\mu$mol)} & \\textbf{U/mL} & "
                     "\\textbf{band} \\\\ \\hline")
        for r in precip:
            df = r["df"] if isinstance(r["df"], float) else 1.0
            res = activity(r["A540"], 0.0, df, a_lo, a_hi)
            lines.append("%s & %s & %s & %s & %s & %s & %s \\\\" % (
                r["sample"] if r["sample"] else " ", fmt(r["A540"], ".3f"),
                fmt(res["c"], ".6f"), fmt(res["m"], ".6f"), fmt(res["n"], ".6f"),
                fmt(res["u_per_ml"], ".4f") if res["in_range"] and not res["below_blank"] else " ",
                ("below the blank tube, detection limit" if res["below_blank"] else
                 ("in band" if res["in_range"] else
                  "above the top standard" if res["a_corr"] > a_hi else
                  "below the lowest standard, detection limit"))))
            if not res["in_range"]:
                warns.append("precipitation %s: reading %s is outside the band %s--%s, so it is "
                             "diluted further, not extrapolated"
                             % (r["sample"], format(r["A540"], ".3f"),
                                format(a_lo, ".3f"), format(a_hi, ".3f")))
    else:
        lines.append("no supernatant DNS readings in precipitation.csv, so the activity left in "
                     "the supernatant is not computable \\\\ \\hline")

    # assay worksheet, quantitative format: 1.75 mL tube, 1 mL diluted sample + 0.25 mL starch + 0.5 mL DNS
    if demo:
        assay = [dict(stage=st, level=l, df=d, A_s=rd) for st, l, d, rd in DEMO_ASSAY]
    else:
        assay = [r for r in read_rows("assay_worksheet.csv", ["stage", "level", "df", "A_s"])
                 if r.get("stage")]
    levels = [r for r in assay if "blank" not in str(r["stage"]).lower()]
    blanks = [r for r in assay if "blank" in str(r["stage"]).lower()]
    if not [r for r in assay if isinstance(r.get("A_s"), float)]:
        warns.append("no quantitative assay readings in assay_worksheet.csv, so activity on "
                     "Extract 1, Crude Enzyme 2 and the gel pool is not computable")

    lines.append("")
    lines.append("% --- assay worksheet, quantitative format, 1.75 mL tube: 1 mL of diluted "
                 "sample + 0.25 mL of 1 % starch + 0.5 mL DNS, machine zeroed with the blank tube "
                 "at every measurement ---")
    lines.append("quantitative set: %d planned levels + %d blank tube = %d tubes at %s mL = %s mL of tube solution \\ \\hline"
                 % (len(levels), len(blanks), len(levels) + len(blanks),
                    fmt(V_TUBE, ".2f"), fmt((len(levels) + len(blanks)) * V_TUBE, ".2f")))
    lines.append("\\textbf{Stage} & \\textbf{Level} & \\textbf{DF} & \\textbf{A\\_540} & "
                 "\\textbf{$C$ (mg/mL)} & \\textbf{$m$ in 1 mL (mg)} & \\textbf{$n$ ($\\mu$mol)} & "
                 "\\textbf{U/mL} & \\textbf{band} \\\\ \\hline")

    best = {}
    for r in assay:
        if not isinstance(r["A_s"], float):
            continue
        res = activity(r["A_s"], 0.0, r["df"], a_lo, a_hi)
        stage = r["stage"]
        if stage not in best or res["u_per_ml"] > best[stage]["res"]["u_per_ml"]:
            best[stage] = dict(res=res, level=r["level"], df=r["df"], reading=r["A_s"])
        lines.append("%s & %s & %s & %s & %s & %s & %s & %s & %s \\\\" % (
            STAGE_LABEL.get(stage, stage), r["level"], fmt(r["df"], ".0f"),
            fmt(r["A_s"], ".3f"), fmt(res["c"], ".6f"), fmt(res["m"], ".6f"),
            fmt(res["n"], ".6f"), fmt(res["u_per_ml"], ".6f"),
            "in band" if res["in_range"] else
            ("above the top standard" if res["a_corr"] > a_hi else
             "below the lowest standard, detection limit")))

    # stage volumes: the volume actually processed
    vols = dict(DEMO_VOLUMES) if demo else {}
    if not demo:
        for r in read_rows("stage_volumes.csv", ["stage", "vol_mL"]):
            if r.get("stage") and isinstance(r["vol_mL"], float):
                vols[r["stage"]] = r["vol_mL"]

    # protein: the Bradford dye basis only. No A260 reading exists anywhere in the run, so the
    # Warburg 1.55/0.77 form and the A280/A260 purity index are removed from the toolkit: they
    # cannot be filled, and a stage with no Bradford row has no protein number. protein.csv
    # is the stage store on the dye basis: stage, df, sample_uL, A595, min_after_add, read
    # after the BSA fit below. ug/uL equals mg/mL, so (A595 - bB)/aB / sample_uL * df is
    # mg/mL with no extra factor. A row that lands outside the fitted BSA series is warned
    # and not converted.
    protein = {}

    # protein by Bradford, eq:bradford, dye basis
    brad = None
    if not demo:
        std = [r for r in read_rows("bradford.csv", ["tube", "ug_BSA", "A595"])
               if isinstance(r["ug_BSA"], float) and isinstance(r["A595"], float)]
        if len(std) >= 3:
            fitB = least_squares([(r["ug_BSA"], r["A595"]) for r in std])
            aB, bB, r2B = fitB
            xb_hi = max(r["ug_BSA"] for r in std)
            xb_lo = min(r["ug_BSA"] for r in std)
            lines.append("")
            lines.append("% --- Bradford, BSA basis, tube = 5.0 mL working reagent + "
                         "0.2 mL sample + 0.8 mL PBS, 6.0 mL ---")
            lines.append("\\textbf{BSA ($\\mu$g in the tube)} & \\textbf{stock (mL)} & "
                         "\\textbf{A\\_595} \\\\ \\hline")
            for r in read_rows("bradford.csv", ["tube", "vol_std_mL", "ug_BSA", "A595"]):
                lines.append("%s & %s & %s \\\\" % (fmt(r["ug_BSA"], ".0f"),
                                                    fmt(r["vol_std_mL"], ".1f"),
                                                    fmt(r["A595"], ".3f")))
            lines.append("fit: $a_B = %s$, $b_B = %s$, $R^2 = %s$, %s at $R^2 \\geq %.2f$ \\\\ \\hline"
                         % (format(aB, ".10f"), format(bB, ".7f"), format(r2B, ".8f"),
                            "accepted" if r2B >= R2_ACCEPT else "REJECTED", R2_ACCEPT))
            lines.append("")
            lines.append("\\textbf{Sample} & \\textbf{DF} & \\textbf{sample ($\\mu$L)} & "
                         "\\textbf{A\\_595} & \\textbf{min after add} & \\textbf{$\\mu$g in tube} & "
                         "\\textbf{Protein (mg/mL)} & \\textbf{in range} \\\\ \\hline")
            concs = []
            for r in read_rows("bradford_samples.csv",
                               ["sample", "dilution", "df", "sample_uL", "A595", "min_after_add"]):
                if not isinstance(r["A595"], float) or not isinstance(r["df"], float) \
                        or not isinstance(r["sample_uL"], float) or r["sample_uL"] <= 0:
                    continue
                ug = (r["A595"] - bB) / aB
                conc = ug / r["sample_uL"] * r["df"]
                in_range = xb_lo <= ug <= xb_hi
                if in_range:
                    concs.append(conc)
                lines.append("%s & %s & %s & %s & %s & %s & %s & %s \\\\" % (
                    r["sample"] if r["sample"] else (r["dilution"] if r["dilution"] else " "),
                    fmt(r["df"], ".0f"),
                    fmt(r["sample_uL"], ".0f"), fmt(r["A595"], ".3f"),
                    fmt(r["min_after_add"], ".0f"), fmt(ug, ".4f"), fmt(conc, ".4f"),
                    "yes" if in_range else "OUTSIDE"))
                if not in_range:
                    warns.append("Bradford %s: %s ug in the tube is outside the fitted series "
                                 "%s--%s ug; the single Bradford run has no re-run, so the "
                                 "precipitation cuts are read as extrapolations in Table 12"
                                 % (r["sample"] if r["sample"] else r["dilution"],
                                    format(ug, ".4f"), format(xb_lo, ".0f"), format(xb_hi, ".0f")))
                if isinstance(r["min_after_add"], float) and r["min_after_add"] > 10:
                    warns.append("Bradford %s: read %s min after the add, past the 10 min window"
                                 % (r["sample"] if r["sample"] else r["dilution"],
                                    format(r["min_after_add"], ".0f")))
            if r2B < R2_ACCEPT:
                warns.append("Bradford R^2 = %.5f below %.2f" % (r2B, R2_ACCEPT))
            # Crude Enzyme 2 protein is not the mean of the cut readings: the cuts are
            # supernatant samples, not the redissolved pellet. Crude Enzyme 2 protein exists
            # only when its own Bradford row is recorded in protein.csv.
            if concs:
                conc = sum(concs) / len(concs)
                brad = {"aB": aB, "bB": bB, "r2B": r2B, "conc": conc, "n": len(concs)}

            # stage protein on the same dye basis, from protein.csv, read after the fit
            for r in read_rows("protein.csv",
                               ["stage", "df", "sample_uL", "A595", "min_after_add"]):
                if not (r.get("stage") and isinstance(r["A595"], float)
                        and isinstance(r["sample_uL"], float) and r["sample_uL"] > 0):
                    continue
                dfp = r["df"] if isinstance(r["df"], float) else 1.0
                ug = (r["A595"] - bB) / aB
                if not xb_lo <= ug <= xb_hi:
                    warns.append("protein.csv %s: %s ug in the tube is outside the fitted BSA "
                                 "series %s--%s ug; stage rows are read as extrapolations when the "
                                 "single Bradford run has no re-run"
                                 % (r["stage"], format(ug, ".4f"),
                                    format(xb_lo, ".0f"), format(xb_hi, ".0f")))
                    continue
                protein[r["stage"]] = {"conc": ug / r["sample_uL"] * dfp, "ratio": None}

    # the same tubes read for activity and for protein: cut number is the key
    lines.append("")
    lines.append("% --- ammonium sulfate cuts, DNS activity and Bradford protein on the "
                 "same cut, specific activity where both are in range ---")
    cut_u = {}
    for r in precip:
        name = str(r.get("sample", ""))
        digits = "".join(ch for ch in name if ch.isdigit())
        if not digits:
            continue
        df = r["df"] if isinstance(r["df"], float) else 1.0
        res = activity(r["A540"], 0.0, df, a_lo, a_hi)
        if res["in_range"] and not res["below_blank"]:
            cut_u[int(digits)] = res["u_per_ml"]
    cut_p = {}
    if brad:
        for r in read_rows("bradford_samples.csv", ["sample", "df", "sample_uL", "A595"]):
            name = str(r.get("sample", ""))
            digits = "".join(ch for ch in name if ch.isdigit())
            if not digits or not isinstance(r["A595"], float):
                continue
            ug = (r["A595"] - bB) / aB
            if xb_lo <= ug <= xb_hi:
                cut_p[int(digits)] = ug / r["sample_uL"] * r["df"]
    lines.append("\\textbf{Cut} & \\textbf{DNS U/mL} & \\textbf{Bradford mg/mL} & "
                 "\\textbf{Specific activity (U/mg)} & \\textbf{both in range} \\\\ \\hline")
    for cut in sorted(set(cut_u) | set(cut_p)):
        u = cut_u.get(cut)
        p = cut_p.get(cut)
        sa = u / p if u and p else None
        lines.append("Cut %s & %s & %s & %s & %s \\\\" % (
            cut, fmt(u, ".4f"), fmt(p, ".4f"), fmt(sa, ".4f"),
            "yes" if sa else "no, one of the two readings is outside its fitted series"))
        if sa:
            lines.append("Cut %s: protein base is Bradford (BSA-equivalent), so this specific "
                         "activity is on the dye basis \\\\ \\hline" % cut)
    if not (set(cut_u) & set(cut_p)):
        lines.append("no cut has both an in-range DNS reading and an in-range Bradford reading, "
                     "so no specific activity is computable on the precipitation cuts \\\\ \\hline")

    # Week 1 recorded numbers: 100 g raw tuber ground with 30 mL PBS and rinsed with a
    # further 30 mL, giving 60 mL of Extract 1. 30 mL were stored cold, 30 mL went to the
    # beaker, and 11.6 g of solid (NH4)2SO4 went in on that 30 mL in four portions. The
    # salt is solid, not a saturated solution, so it adds no volume: the volume the salt is
    # read on stays 30.0 mL at every cut. The cut 4 pellet is collected in 6 eppendorf at
    # 2.0 mL PBS per tube. The solubility figure from the label is a recording cell, so the
    # saturation is printed on the report's reference figure at 4 C, 0.71 g/mL, and the
    # temperature is not recorded. The ladder masses are computed on 30 mL, not on 60 mL,
    # because only half the extract went to the beaker.
    lines.append("")
    lines.append("% --- Week 1, recorded masses and volumes ---")
    EXTRACT1_TOTAL_ML = 60.0
    EXTRACT1_ML = 30.0
    STORED_ML = 30.0
    AS_TOTAL_G = 11.6
    V_FINAL_ML = EXTRACT1_ML
    PELLET_TUBES = 6
    PELLET_PER_ML = 2.0
    C_SAT_4C = 0.71
    S_4C = AS_TOTAL_G / (C_SAT_4C * V_FINAL_ML)
    targets = [20.0, 25.0, 33.0, 40.0]
    cum = [t / 100.0 * C_SAT_4C * EXTRACT1_ML for t in targets]
    steps = [cum[0]] + [cum[i] - cum[i - 1] for i in range(1, len(cum))]
    lines.append("Extract 1 total %s mL: %s mL stored cold, %s mL in the beaker"
                 % (fmt(EXTRACT1_TOTAL_ML, ".1f"), fmt(STORED_ML, ".1f"), fmt(EXTRACT1_ML, ".1f")))
    lines.append("AS total %s g, solid route, salt adds no volume, so V_f stays %s mL at every cut"
                 % (fmt(AS_TOTAL_G, ".2f"), fmt(V_FINAL_ML, ".1f")))
    lines.append("saturation on the 4 C label figure 0.71 g/mL: %s g / (0.71 x %s mL) = %.1f%%"
                 % (fmt(AS_TOTAL_G, ".2f"), fmt(V_FINAL_ML, ".1f"), S_4C * 100))
    lines.append("20, 25, 33, 40%% targets on %s mL at 0.71 g/mL: cumulative %s g, steps %s g"
                 % (fmt(EXTRACT1_ML, ".1f"),
                    " ".join(fmt(c, ".2f") for c in cum),
                    " ".join(fmt(c, ".3f") for c in steps)))
    # Recorded cumulative salt masses, read off the sheet at each centrifuge point:
    # ly tam 1 3.5 g, ly tam 2 6.3 g, ly tam 3 8 g, ly tam 4 11.6 g. They are cumulative
    # totals, not per-portion masses, and the sum matches the recorded 11.6 g. The mixture
    # is opaque (cloudy) at every cut, transparent between portions. Every cut is read on
    # the 30.0 mL that went to the beaker, because the solid salt adds no volume.
    AS_CUM = [3.5, 6.3, 8.0, 11.6]
    inc = [AS_CUM[0]] + [AS_CUM[i] - AS_CUM[i - 1] for i in range(1, len(AS_CUM))]
    lines.append("recorded cumulative masses at centrifuges 1--4: %s g, increments %s g"
                 % (" ".join(fmt(c, ".2f") for c in AS_CUM),
                    " ".join(fmt(i, ".2f") for i in inc)))
    lines.append("recorded mass as a percentage of the ladder target on 30.0 mL: %s\\,\\%% \\ \\hline"
                 % " ".join(fmt(100.0 * AS_CUM[i] / cum[i], ".1f") for i in range(len(cum))))
    lines.append("AS added %s g against the 40%% target mass %s g on 30 mL"
                 % (fmt(AS_TOTAL_G, ".2f"), fmt(cum[-1], ".2f")))
    # Every cut's saturation is computed on the 30.0 mL that went to the beaker, at the
    # label's 0.71 g/mL, because the solid salt adds no volume.
    S_cuts = [100.0 * m / (C_SAT_4C * EXTRACT1_ML) for m in AS_CUM]
    lines.append("")
    lines.append("% --- cuts 1--4, volume unchanged at 30.0 mL, saturation on 30.0 mL ---")
    lines.append("cuts 1--4, recorded cumulative mass on 30.0 mL at 0.71 g/mL: %s\\,\\%% against targets 20, 25, 33, 40\\,\\%% \\\\ \\hline"
                 % " ".join(fmt(x, ".1f") for x in S_cuts))
    lines.append(r"cut 4 pellet: %d tubes x %s mL = %s mL, Crude Enzyme 2 \\ \\hline"
                 % (PELLET_TUBES, fmt(PELLET_PER_ML, ".1f"), fmt(PELLET_TUBES * PELLET_PER_ML, ".1f")))
    # Week 5, gel day. The course sheet's Week 5 basis: 20 uL sample + 5 uL 6x loading
    # buffer in a 25 uL mixture, load 20--30 uL per well, ladder 5--10 uL, run 60--120 V
    # 60--90 min, stain 30--45 min, destain with the solution replaced every 15 min.
    # The run used the 2x treatment bottle, so the working strength in the loaded mixture
    # is 2/6 of the sheet's, and the SDS, DTT, glycerol and Tris in the lane are 3.0 fold
    # below the sheet's basis. Gel volumes for a 12%% resolving gel and a 4%% stacking gel
    # are computed from the run's 30%% T 2.7%% C stock on the sheet's 8 mL and 3 mL totals.
    lines.append("")
    lines.append("% --- Week 5, gel day, recorded ---")
    STOCK_T = 30.0
    V_RESOLVING_ML = 8.0
    V_STACKING_ML = 3.0
    PCT_RESOLVING = 12.0
    PCT_STACKING = 4.0
    v_res_stock = V_RESOLVING_ML * PCT_RESOLVING / STOCK_T
    v_res_buf = 2.0
    v_res_aps = 0.080
    v_res_water = V_RESOLVING_ML - v_res_stock - v_res_buf - v_res_aps
    v_stk_stock = V_STACKING_ML * PCT_STACKING / STOCK_T
    v_stk_buf = 0.75
    v_stk_aps = 0.030
    v_stk_water = V_STACKING_ML - v_stk_stock - v_stk_buf - v_stk_aps
    lines.append("12%% resolving gel, %s mL total from the %s%% T stock: stock %s mL, 4x resolving buffer %s mL, water %s mL, 10%% APS %s uL, TEMED 8 uL"
                 % (fmt(V_RESOLVING_ML, ".1f"), fmt(STOCK_T, ".1f"), fmt(v_res_stock, ".2f"),
                    fmt(v_res_buf, ".2f"), fmt(v_res_water, ".2f"), fmt(v_res_aps * 1000, ".0f")))
    lines.append("4%% stacking gel, %s mL total from the %s%% T stock: stock %s mL, 4x stacking buffer %s mL, water %s mL, 10%% APS %s uL, TEMED 3 uL"
                 % (fmt(V_STACKING_ML, ".1f"), fmt(STOCK_T, ".1f"), fmt(v_stk_stock, ".2f"),
                    fmt(v_stk_buf, ".2f"), fmt(v_stk_water, ".2f"), fmt(v_stk_aps * 1000, ".0f")))
    # Loading basis.
    SAMPLE_UL = 20.0
    BUFFER_UL = 5.0
    MIX_UL = SAMPLE_UL + BUFFER_UL
    frac = BUFFER_UL / MIX_UL
    intended = 6.0 * frac
    as_run = 2.0 * frac
    lines.append("loaded mixture %s uL sample + %s uL buffer = %s uL, buffer fraction %s"
                 % (fmt(SAMPLE_UL, ".1f"), fmt(BUFFER_UL, ".1f"), fmt(MIX_UL, ".1f"), fmt(frac, ".3f")))
    lines.append("sheet basis 6x at that fraction: working %s x; the run used the 2x bottle: working %s x; the lane is %s fold weaker"
                 % (fmt(intended, ".2f"), fmt(as_run, ".2f"), fmt(intended / as_run, ".2f")))
    # Concentrations in the 2x bottle, recipe 1, scaled to the working strength in the tube.
    tris_2x, sds_2x, gly_2x, dtt_2x = 0.125, 4.0, 20.0, 0.2
    lines.append("concentrations in the lane at the sheet's working strength: %s M Tris, %s%% SDS, %s%% glycerol, %s M DTT"
                 % (fmt(tris_2x * intended, ".3f"), fmt(sds_2x * intended, ".2f"),
                    fmt(gly_2x * intended, ".2f"), fmt(dtt_2x * intended, ".3f")))
    lines.append("concentrations in the lane as run at %s x: %s M Tris, %s%% SDS, %s%% glycerol, %s M DTT"
                 % (fmt(as_run, ".2f"), fmt(tris_2x * as_run, ".3f"), fmt(sds_2x * as_run, ".2f"),
                    fmt(gly_2x * as_run, ".2f"), fmt(dtt_2x * as_run, ".3f")))
    lines.append("SDS in the lane as run %s%% against %s%% at the sheet basis, %s fold low; DTT %s M against %s M; glycerol %s%% against %s%%, and 8%% glycerol is below the density a sample needs to sink into the well, so the loaded sample does not stay in the well"
                 % (fmt(sds_2x * as_run, ".2f"), fmt(sds_2x * intended, ".2f"), fmt(intended / as_run, ".2f"),
                    fmt(dtt_2x * as_run, ".3f"), fmt(dtt_2x * intended, ".3f"),
                    fmt(gly_2x * as_run, ".2f"), fmt(gly_2x * intended, ".2f")))
    # Recorded gel-day facts.
    STAIN_G_PER_L = 0.25
    STAIN_NORMAL_G_PER_L = 1.0
    lines.append("stain made as written, %s g dye per litre = %s%%, against the %s g/L solution normally used, %s fold weaker"
                 % (fmt(STAIN_G_PER_L, ".2f"), fmt(100.0 * STAIN_G_PER_L / 1000.0, ".3f"),
                    fmt(STAIN_NORMAL_G_PER_L, ".1f"), fmt(STAIN_NORMAL_G_PER_L / STAIN_G_PER_L, ".1f")))
    STAIN_TIME_MIN = 30.0
    lines.append("stain time recorded %s min, inside the sheet's 30--45 min; Destain I 30 min, Destain II 30 min, against the sheet's destain with the solution replaced every 15 min"
                 % fmt(STAIN_TIME_MIN, ".0f"))
    VOLT_STACK = 70.0
    VOLT_RUN = 120.0
    lines.append("voltages recorded: %s V across the stacking gel, %s V after the dye front, inside the sheet's 60--120 V"
                 % (fmt(VOLT_STACK, ".0f"), fmt(VOLT_RUN, ".0f")))
    LADDER_BANDS = 0
    SAMPLE_BANDS = 0
    lines.append("ladder bands visible recorded %d, sample bands visible recorded %d, on %s%% resolving gel \\\\ \\hline"
                 % (LADDER_BANDS, SAMPLE_BANDS, fmt(PCT_RESOLVING, ".1f")))
    # Sheet's acrylamide ranges, and where the tetramer sits on a 12%% gel.
    ranges = {7.5: (45000, 200000), 10: (20000, 200000), 12: (14000, 70000), 20: (5000, 45000)}
    for k in sorted(ranges, reverse=True):
        lo, hi = ranges[k]
        lines.append("%s%% gel separates %s--%s Da" % (fmt(k, ".1f"), format(lo, ",d"), format(hi, ",d")))
    for mass in (209.0, 220.0, 239.0):
        lines.append("tetramer %s kDa on a 12%% gel, top of the range %s kDa: %s fold above the range, so the tetramer does not enter the fractionation range of the gel the run cast"
                     % (fmt(mass, ".1f"), fmt(ranges[12][1] / 1000.0, ".1f"), fmt(mass / (ranges[12][1] / 1000.0), ".2f")))
    lines.append("load 20--30 uL per lane and ladder 5--10 uL per the sheet; the volumes loaded are recording cells")
    # Precipitation-completeness check: the sheet note for the pellet dilution is
    # 850 uL PBS + 150 uL sample, so DF = (850 + 150)/150 = 6.67. Total U
    # for the supernatant is scaled by the 30.0 mL in the beaker, for the pellet tube by 2.0 mL.
    lines.append("")
    lines.append("% --- precipitation-completeness check: 0.1 mL supernatant, pellet in 1.0 mL, dilution 850 uL PBS + 150 uL sample, DF 6.67 ---")
    lines.append(r"supernatant total U factor %s mL, pellet tube total U factor %s mL \\ \\hline"
                 % (fmt(V_FINAL_ML, ".2f"), fmt(PELLET_PER_ML, ".1f")))

    lines.append("")
    lines.append("% --- recorded pellet reads, DF 6.67, cuts 1-4, 1.75 mL tube ---")
    # Recorded pellet reads, 05/11/2026 at 540 nm, sheet rows 1--1 to 1--4: cuts 1 to 4, each
    # pellet redissolved and diluted 850 uL PBS + 150 uL sample, so DF 6.67. The tube is 1 mL
    # of that dilution + 0.25 mL of 1 % starch + 0.5 mL DNS, 1.75 mL, boiled 15 min. The
    # machine is zeroed with the blank tube at every measurement, so these reads carry no blank
    # subtraction. u_per_ml at DF 6.67 is activity per mL of the redissolved pellet solution;
    # one tube holds 2.0 mL, six tubes 12.0 mL, the Crude Enzyme 2. The 0.093/0.021/0.007 sheet
    # is a different assay, so precipitation.csv carries no supernatant reads.
    pellet_u = {}
    pellet_chain = {}
    pellet_rows = [r for r in read_rows("pellet_reads.csv", ["sample", "A540", "df",
                                                             "pbs_uL", "sample_uL"])
                   if "blank" not in str(r["sample"]).lower()]
    if not pellet_rows:
        sys.exit("pellet_reads.csv has no pellet reads")
    for cut, r in enumerate(pellet_rows, start=1):
        pbs_uL, samp_uL = r.get("pbs_uL"), r.get("sample_uL")
        df = r["df"]
        if isinstance(pbs_uL, float) and isinstance(samp_uL, float) and samp_uL > 0:
            df = (pbs_uL + samp_uL) / samp_uL
            if isinstance(r["df"], float) and abs(df - r["df"]) > 1e-6:
                warns.append("pellet cut %d: recorded df %s is not (pbs_uL + sample_uL)/sample_uL "
                             "= %.6f, so the dilution volumes drive the factor"
                             % (cut, fmt(r["df"], ".6f"), df))
        res = activity(r["A540"], 0.0, df, a_lo, a_hi)
        tube_u = res["u_per_ml"] * PELLET_PER_ML
        all_u = res["u_per_ml"] * PELLET_TUBES * PELLET_PER_ML
        pellet_u[cut] = res['u_per_ml']
        pellet_chain[cut] = {"reading": r["A540"], "blank": 0.0, "df": df, "res": res}
        if not res["in_range"]:
            where = ("above the top standard, $A_{540} = %s$" % fmt(a_hi, ".3f")
                     if res["a_corr"] > a_hi else
                     "below the lowest standard, $A_{540} = %s$" % fmt(a_lo, ".3f"))
            lines.append(r"pellet, cut %d: reading %s, $C$ %s %s, no activity computed \\ \\hline"
                         % (cut, fmt(r["A540"], ".3f"), fmt(res["c"], ".6f"), where))
            continue
        tail = (", %s U in the 12.0 mL of Crude Enzyme 2, %s U/mL \\\\ \\hline"
                % (fmt(all_u, ".2f"), fmt(all_u / (PELLET_TUBES * PELLET_PER_ML), ".2f"))
                if cut == 4 else ", pellet discarded \\\\ \\hline")
        lines.append("pellet, cut %d: reading %s, $C$ %s mg/mL in the 1 mL of measuring solution, "
                     "$m$ %s mg, $n$ %s umol, U %s over the 5 min, %s U/mL in the pellet solution "
                     "at DF %s, %s U in its 2.0 mL tube"
                     % (cut, fmt(r["A540"], ".3f"), fmt(res["c"], ".6f"), fmt(res["m"], ".6f"),
                        fmt(res["n"], ".6f"), fmt(res["n"] / T_MIN, ".6f"),
                        fmt(res["u_per_ml"], ".4f"), fmt(df, ".2f"), fmt(tube_u, ".2f")) + tail)

    # Extrapolated protein, the user's rule: the Bradford was run once, so no in-range
    # re-run of the above-standard samples exists, and the above-range readings are read as
    # extrapolations on the same BSA fit. Cut 1 supernatant stands as Extract 1's protein on
    # the no-volume-increase assumption, and cut 4 is the cut 4 pellet, the 12.0 mL of Crude
    # Enzyme 2. Cut 1 is inside the fitted series, so it is not extrapolated.
    lines.append("")
    lines.append("% --- extrapolated protein, single Bradford run ---")
    ext = {}
    v1 = vols.get("extract1")
    v2 = vols.get("crude2")
    if brad:
        for r in read_rows("bradford_samples.csv", ["sample", "df", "sample_uL", "A595"]):
            digits = "".join(ch for ch in str(r.get("sample", "")) if ch.isdigit())
            if not digits or not isinstance(r["A595"], float) \
                    or not isinstance(r["sample_uL"], float) or r["sample_uL"] <= 0:
                continue
            ug = (r["A595"] - bB) / aB
            dfp = r["df"] if isinstance(r["df"], float) else 1.0
            ext[int(digits)] = {"ug": ug, "conc": ug / r["sample_uL"] * dfp,
                                "in": xb_lo <= ug <= xb_hi}
        for cut in sorted(ext):
            e = ext[cut]
            lines.append("cut %d: %s ug in the tube, %s mg/mL, %s \\\\ \\hline"
                         % (cut, fmt(e["ug"], ".4f"), fmt(e["conc"], ".4f"),
                            "in range" if e["in"] else "extrapolated above %s ug" % fmt(xb_hi, ".0f")))
        if 1 in ext and v1:
            p1 = ext[1]["conc"]
            protein["extract1"] = {"conc": p1, "ratio": None}
            lines.append("Extract 1 protein %s mg/mL in %s mL = %s mg \\\\ \\hline"
                         % (fmt(p1, ".4f"), fmt(v1, ".1f"), fmt(p1 * v1, ".2f")))
        if 4 in ext and v2:
            p2 = ext[4]["conc"]
            protein["crude2"] = {"conc": p2, "ratio": None}
            lines.append("Crude Enzyme 2 protein %s mg/mL in %s mL = %s mg \\\\ \\hline"
                         % (fmt(p2, ".4f"), fmt(v2, ".1f"), fmt(p2 * v2, ".2f")))
            u4 = pellet_u.get(4)
            if u4:
                lines.append("Crude Enzyme 2: activity %s U/mL, specific activity %s / %s = %s U/mg, "
                             "total activity %s U in %s mL \\\\ \\hline"
                             % (fmt(u4, ".4f"), fmt(u4, ".4f"), fmt(p2, ".4f"), fmt(u4 / p2, ".4f"),
                                fmt(u4 * v2, ".2f"), fmt(v2, ".1f")))
        if ext and not all(e["in"] for e in ext.values()):
            warns.append("extrapolated protein used on cuts 2--4: the Bradford fit is fitted on "
                         "%s--%s ug and the above-standard tubes are read on the fit outside that range"
                         % (fmt(xb_lo, ".0f"), fmt(xb_hi, ".0f")))

    # Purification summary on every stage the run recorded a volume for: Extract 1, the
    # precipitation cuts 1--3 kept as pellets, Crude Enzyme 2 (the cut 4 pellet in 6 tubes),
    # the material recovered from the dialysis bag, and the long column pool on fractions
    # 1 to 5. Activity on cuts 2--4 comes from the recorded pellet reads at DF 6.67, and
    # protein from the single Bradford run, read as extrapolation above the 10 000 ug top
    # standard on the tubes that fall outside the fitted series. Cut 1's pellet read converts
    # to a C above the top standard, so cut 1 carries no computable activity. The dialysed material has
    # no recorded assay and no recorded protein. The long pool's activity is the sum of the
    # in-range screening readings on its five tubes, and only fraction 1 is in range. The
    # pool has no recorded protein, so its specific activity is not computable, and the
    # second DNS assay run on the pool has no recorded A540, so the pool's own assay adds no
    # activity. Extract 1 has no recorded assay, so yield and fold purification are not
    # computable at any stage. The short column's fractions 2 and 3 were not pooled: each
    # stays a separate 2.0 mL tube with its own screening reading.
    lines.append("")
    lines.append("% --- purification summary, recorded stages ---")
    p1 = ext[1]["conc"] if 1 in ext and v1 else None
    p2 = ext[4]["conc"] if 4 in ext and v2 else None
    u4 = pellet_u.get(4)
    FRAC_VOL_P = 2.0
    sbp = screen_plate_blank()
    if sbp is None:
        sbp = 0.0
    LONG_POOL = [1, 2, 3, 4, 5]
    pool_u = {}
    for r in read_rows("fractions_run2.csv", ["fraction", "screen_A540", "dilution"]):
        f = int(r["fraction"])
        if f in LONG_POOL and isinstance(r["screen_A540"], float):
            res = activity(r["screen_A540"], sbp, int(r["dilution"]), a_lo, a_hi)
            pool_u[f] = res["u_per_ml"] * FRAC_VOL_P if res["in_range"] else None
    pool_v = vols.get("long_pool")
    pool_conc = None
    pool_tot_u = None
    active_pool = [f for f in LONG_POOL if pool_u.get(f)]
    if pool_v and active_pool:
        pool_tot_u = sum(pool_u[f] for f in active_pool)
        pool_conc = pool_tot_u / pool_v
        lines.append("long column pool, fractions %s: %s, pool total activity %s U in %s mL, "
                     "pool activity %s U/mL, second DNS assay on the pool run with no recorded "
                     "A540, no pool protein recorded, no specific activity, no yield, no fold "
                     "purification \\\\ \\hline"
                     % (",".join(str(f) for f in LONG_POOL),
                        ", ".join("%s U in fraction %d" % (fmt(pool_u[f], ".2f"), f) if pool_u.get(f)
                                  else "below the band in fraction %d" % f for f in LONG_POOL),
                        fmt(pool_tot_u, ".2f"), fmt(pool_v, ".1f"), fmt(pool_conc, ".4f")))
    SHORT_SEPARATE = [2, 3]
    for r in read_rows("fractions_run1.csv", ["fraction", "screen_A540", "dilution"]):
        f = int(r["fraction"])
        if f in SHORT_SEPARATE and isinstance(r["screen_A540"], float):
            res = activity(r["screen_A540"], sbp, int(r["dilution"]), a_lo, a_hi)
            if res["in_range"]:
                lines.append("short column fraction %d, not pooled, 2.0 mL: A540 %s, blank-corrected %s, "
                             "DF %d, %s U/mL, %s U in the 2.0 mL tube, no protein recorded \\\\ \\hline"
                             % (f, format(r["screen_A540"], ".3f"),
                                format(r["screen_A540"] - sbp, ".3f"), int(r["dilution"]),
                                fmt(res["u_per_ml"], ".4f"), fmt(res["u_per_ml"] * FRAC_VOL_P, ".2f")))
    STAGE_ROWS = [
        ("Extract 1", v1, None, p1, "yield baseline"),
        ("Cut 1 pellet", vols.get("cut1"), None, None, "not computable"),
        ("Cut 2 pellet", vols.get("cut2"), pellet_u.get(2), ext.get(2, {}).get("conc"), "not computable"),
        ("Cut 3 pellet", vols.get("cut3"), pellet_u.get(3), ext.get(3, {}).get("conc"), "not computable"),
        ("Crude Enzyme 2, cut 4 pellet", v2, u4, p2, "not computable"),
        ("After dialysis", vols.get("dialysed"), None, None, "not computable"),
        ("Long column pool, fractions 1--5", pool_v, pool_conc, None, "not computable"),
    ]
    for label, vol, u, p, y in STAGE_ROWS:
        lines.append("%s: volume %s mL, activity %s, total activity %s, protein %s, total protein %s, "
                     "specific activity %s, yield %s, fold purification not computable \\\\ \\hline"
                     % (label,
                        fmt(vol, ".1f") if vol else "not recorded",
                        "%s U/mL" % fmt(u, ".4f") if u else "not computable",
                        "%s U" % fmt(u * vol, ".2f") if u and vol else "not computable",
                        "%s mg/mL" % fmt(p, ".4f") if p else "not recorded",
                        "%s mg" % fmt(p * vol, ".2f") if p and vol else "not recorded",
                        "%s U/mg" % fmt(u / p, ".4f") if u and p else "not computable",
                        y))

    # The salt is solid, so the saturation is read on one volume, the 30.0 mL in the beaker.
    lines.append("")
    lines.append("% --- 11.6 g on the 30.0 mL in the beaker, c_sat 0.71 g/mL ---")
    lines.append("V_f %s mL -> S %s%% \\ \\hline"
                 % (fmt(V_FINAL_ML, ".2f"), fmt(AS_TOTAL_G / (C_SAT_4C * V_FINAL_ML) * 100, ".1f")))

    # Bed volume from the recorded column geometry: the tube arrives packed, so the
    # bed is the tube's cylinder, not a dry gel mass. The load's share of the bed is
    # computed against the plan's 10 mL on an 80 mL bed.
    lines.append("")
    lines.append("% --- bed volume from the recorded column geometry ---")
    PI = 3.141592653589793
    d = 1.0
    h = 20.0
    vbed = PI * (d / 2) ** 2 * h
    load = 0.4
    share = load / vbed
    lines.append("bed volume pi (0.5)^2 x 20 = %s mL, load %s mL is %s of the bed, that is %s %% \\\\ \\hline"
                 % (fmt(vbed, ".3f"), fmt(load, ".1f"), fmt(share, ".7f"), fmt(100 * share, ".1f")))
    lines.append("plan load 10 mL on 80 mL bed is %s %% \\\\ \\hline" % fmt(100 * 10.0 / 80.0, ".1f"))

    # PBS draw budget: every PBS-using stage on the recorded numbers, so the reserve
    # left in the 2.0 L batch is a computed number, not an estimate.
    lines.append("")
    lines.append("% --- PBS draw budget on the 2.0 L batch ---")
    std_rows = read_rows("standard_curve.csv", ["tube", "stock_mL", "x_mg_per_mL", "A540"])
    std_pbs = sum(V_STD_TUBE - V_STARCH - (r["stock_mL"] or 0.0) for r in std_rows)
    draws = [("dialysis, 3 fills of 150 mL", 450.0),
             ("extraction, 2 x 30 mL", 60.0),
             ("bed rinse", 20.0),
             ("cut 4 pellet redissolved, 6 x 2.0 mL", 12.0),
             ("glucose standards, PBS in six 3.0 mL tubes carrying 0.25 mL starch", std_pbs),
             ("quantitative tubes, 7 x 1.75 mL, no PBS top-up", 0.0),
             ("screening dilutions, 37 x 0.8 + 70 x 0.7", 78.6),
             ("Bradford tubes", 8.0),
             ("A280 cuvette, 107 reads at 0.7 mL", 74.9),
             ("rinsing", 50.0)]
    total = sum(v for _, v in draws)
    lines.append("PBS draw: " + ", ".join("%s %s mL" % (k, fmt(v, ".1f")) for k, v in draws))
    lines.append("total draw %s mL on 2000 mL, reserve %s mL \\ \\hline" % (fmt(total, ".1f"), fmt(2000.0 - total, ".1f")))

    # Recorded column volumes: the volume per fraction is recorded as 2.0 mL for every
    # tube, pooled ones included, the measured flow as 1 mL/min, the load as 0.4 mL, and
    # the volume recovered from the dialysis bag as 2.0 mL against the 12.0 mL loaded.
    # Cumulative volume at the stop is a single number, and the pooling rule applies to a
    # volume, so the pooled volume is computable from the recorded A280 and the 2.0 mL.
    # Only the long column was pooled, on fractions 1 to 5; the short column was not pooled.
    lines.append("")
    lines.append("% --- recorded volumes on the column, and the dialysis recovery ---")
    FRAC_VOL = 2.0
    sb = screen_plate_blank()
    if sb is None:
        sb = 0.0
        warns.append("no plate blank recorded in screen_blank.csv, so the screening readings "
                     "enter the chain raw and each carries the plate's offset")
    for fname, label, n in [("fractions_run2.csv", "long column", 37),
                            ("fractions_run1.csv", "short column", 70)]:
        lines.append("%s %d fractions at %s mL: cumulative %s mL at the stop"
                     % (label, n, fmt(FRAC_VOL, ".1f"), fmt(n * FRAC_VOL, ".1f")))
    # Pooling rule on the recorded A280: fractions at or above 50 % of the maximum,
    # contiguous, and each fraction is 2.0 mL, so the pooled volume is the count times
    # 2.0 mL. The rule gives long column fractions 2 and 3, short column fractions 3 and 4.
    # As run, the long column was pooled on fractions 1 to 5, 10.0 mL, and the short column
    # was not pooled: fractions 2 and 3 stayed separate 2.0 mL tubes.
    for fname, label in [("fractions_run2.csv", "long column"), ("fractions_run1.csv", "short column")]:
        rows = read_rows(fname, ["fraction", "A280"])
        vals = [(int(r["fraction"]), r["A280"]) for r in rows if isinstance(r["A280"], float)]
        mx = max(v for _, v in vals)
        thr = mx / 2.0
        pooled = [f for f, v in vals if v >= thr]
        lines.append("%s pooling rule: max %s, 50\\%% threshold %s, fractions %s meet it, pooled volume %s mL at %s mL per fraction%s"
                     % (label, format(mx, ".3f"), format(thr, ".4f"),
                        ",".join(str(f) for f in pooled),
                        format(len(pooled) * FRAC_VOL, ".1f"), format(FRAC_VOL, ".1f"),
                        ", pooled as run on fractions 1--5, 10.0 mL" if label == "long column"
                        else ", NOT pooled: fractions 2 and 3 kept separate"))
        # The pooled fractions are a subset of the 107 tubes, so the recorded DNS reading
        # on each pooled tube decides whether the pooled set carries any activity.
        rows2 = read_rows(fname, ["fraction", "screen_A540"])
        screen = {int(r["fraction"]): r["screen_A540"] for r in rows2 if isinstance(r["screen_A540"], float)}
        reads = ", ".join("%s (blank-corrected %s)" % (format(screen[f], ".3f"), format(screen[f] - sb, ".3f"))
                         if f in screen else "not screened" for f in pooled)
        below = all(f in screen and screen[f] - sb < a_lo for f in pooled)
        lines.append("%s pooled fractions %s, recorded A540 on those tubes: %s, %s"
                     % (label, ",".join(str(f) for f in pooled), reads,
                        "all below the band at $A_{540} = %s$, so the pooled set carries no recorded activity" % format(a_lo, ".3f")
                        if below else "not all below the band"))
        active = [f for f, A in screen.items() if a_lo <= A - sb <= a_hi]
        lines.append("%s fractions with a recorded A540 inside the band %s--%s: %s, pooled set %s, overlap %s"
                     % (label, format(a_lo, ".3f"), format(a_hi, ".3f"),
                        ",".join(str(f) for f in sorted(active)),
                        ",".join(str(f) for f in pooled),
                        ",".join(str(f) for f in sorted(set(active) & set(pooled))) or "none"))
    LOAD_ML = 0.4
    RECOVERED_ML = 2.0
    lines.append("load %s mL applied, recovered %s mL from the bag against 12.0 mL loaded, "
                 "so %s mL unaccounted for, and %s mL not applied to the column \\\\ \\\\hline"
                 % (fmt(LOAD_ML, ".1f"), fmt(RECOVERED_ML, ".1f"),
                    fmt(12.0 - RECOVERED_ML, ".1f"), fmt(RECOVERED_ML - LOAD_ML, ".1f")))

    # fraction tables for the report: fraction-index rows, 10 fractions per row, the
    # recorded A280 reading only. The column was monitored at 280 nm, so the recorded
    # readings in these tables are A280, not the DNS A540. DNS screening readings on the
    # fractions exist for 13 of the 107 tubes; the volume per fraction is recorded as
    # 2.0 mL, so the screening chain runs to U per fraction for the in-range tubes,
    # printed in the screening block below. No A260 is recorded anywhere in the run, so
    # the A280/A260 purity index is not computable at any stage.
    lines.append("")
    lines.append("% --- fraction tables, A280 rows, 10 fractions per row ---")
    for fname, label, dil in [("fractions_run2.csv", "long column", 5),
                              ("fractions_run1.csv", "short column", 3)]:
        rows = read_rows(fname, ["fraction", "A280", "dilution"])
        lines.append("%s: %d fractions, A280 read at %dx dilution" % (label, len(rows), dil))
        vals = [(int(r["fraction"]), r["A280"]) for r in rows]
        for i in range(0, len(vals), 10):
            blk = vals[i:i + 10]
            lines.append("Fraction & " + " & ".join(str(f) for f, _ in blk) + " \\\\")
            lines.append("A$_{280}$ & " + " & ".join(fmt(v, ".3f") for _, v in blk) + " \\\\ \\hline")
        mx = max(vals, key=lambda t: t[1])
        lines.append("%s: max A280 %s at fraction %d, recorded on every fraction \\hline"
                     % (label, fmt(mx[1], ".3f"), mx[0]))

    # DNS screening readings recorded on the fractions: 13 of the 107 tubes. The plate blank
    # recorded in screen_blank.csv is subtracted from each reading, then the group's equation
    # C = C_A x A_corr + C_B runs on the 1.75 mL tube through the recorded dilution factor. The
    # volume per fraction is recorded as 2.0 mL, so the chain runs past C to U/mL and to the
    # activity in the 2.0 mL tube. The recorded A540 is printed as it stands in every line, so the
    # sheet reading is visible next to the blank-corrected reading the chain converted. The
    # quantitative pellet reads are NOT blank-corrected: the machine is zeroed with the blank tube
    # at every measurement.
    lines.append("")
    lines.append("% --- DNS screening, recorded A280 is the trace; recorded A540 exists on 13 of the 107 tubes ---")
    n_screen = len([r for fname in ("fractions_run2.csv", "fractions_run1.csv")
                    for r in read_rows(fname, ["screen_A540"]) if isinstance(r["screen_A540"], float)])
    if sb > 0.0:
        lines.append("screening plate blank %s, sheet 1 row 1--1, 540.0 nm, 18/11/2026, subtracted from all %d screening readings, so every $C$ from a screening reading drops by %s mg/mL; the quantitative reads are not blank-corrected, the machine is zeroed with the blank tube at every measurement \\ \\hline"
                     % (format(sb, ".3f"), n_screen, format(C_A * sb, ".6f")))
    else:
        lines.append("no plate blank recorded, screening readings enter the chain raw \\ \\hline")
    all_in = []
    screen_chain = {}
    tot_in = 0
    tot_lo = 0
    tot_hi = 0
    tot_n = 0
    for fname, label in [("fractions_run2.csv", "long column"), ("fractions_run1.csv", "short column")]:
        rows = read_rows(fname, ["fraction", "screen_A540", "dilution"])
        scr = [(int(r["fraction"]), r["screen_A540"], int(r["dilution"]))
               for r in rows if isinstance(r["screen_A540"], float)]
        tot_n += len(scr)
        lines.append("%s: %d tubes screened, fractions %s, dilution %dx"
                     % (label, len(scr), ",".join(str(f) for f, _, _ in scr), scr[0][2]))
        inr = []
        lo = []
        hi = []
        for f, A, df in scr:
            res = activity(A, sb, df, a_lo, a_hi)
            screen_chain[(label, f)] = {"reading": A, "blank": sb, "df": df, "res": res}
            c = res["c"]
            inside = res["in_range"]
            if inside:
                m_c = res["m"]
                n_c = res["n"]
                u_c = res["u_per_ml"]
                u_frac = u_c * FRAC_VOL
                inr.append((f, c, u_c, u_frac))
            elif res["a_corr"] < a_lo:
                lo.append(f)
            else:
                hi.append(f)
            if inside:
                lines.append("%s F%d: A540 %s, blank-corrected %s, DF %d, $C$ %s mg/mL, $m$ %s mg in the 1 mL of measuring solution, $n$ %s umol, %s U/mL, %s U in the %s mL tube, in band"
                             % (label, f, format(A, ".3f"), format(res["a_corr"], ".3f"), df,
                                format(c, ".6f"), format(m_c, ".6f"), format(n_c, ".6f"),
                                format(u_c, ".6f"), format(u_frac, ".6f"),
                                format(FRAC_VOL, ".1f")))
            else:
                lines.append("%s F%d: A540 %s, blank-corrected %s, DF %d, $C$ %s mg/mL, %s"
                             % (label, f, format(A, ".3f"), format(res["a_corr"], ".3f"), df,
                                format(c, ".6f"),
                                "below the lowest standard, detection limit"
                                if res["a_corr"] < a_lo else "above the top standard, dilute further"))
        tot_in += len(inr)
        all_in += inr
        tot_lo += len(lo)
        tot_hi += len(hi)
        lines.append("%s: %d readings in band at fractions %s, %d below the band at $A_{540}$ %s on fractions %s, %d above the band at $A_{540}$ %s"
                     % (label, len(inr), ",".join(str(t[0]) for t in inr), len(lo),
                        format(a_lo, ".3f"), ",".join(str(f) for f in lo), len(hi), format(a_hi, ".3f")))
        if inr:
            lines.append("%s in band: U/mL %s; U in each %s mL tube %s"
                         % (label, " ".join(fmt(t[2], ".2f") for t in inr),
                            fmt(FRAC_VOL, ".1f"),
                            " ".join(fmt(t[3], ".2f") for t in inr)))
    lines.append("107 fractions, %d tubes with recorded DNS readings, %d in band, %d below the band, %d above the band, volume per fraction recorded as %s mL, so cumulative volume at the stop is %s mL on the long column and %s mL on the short"
                 % (tot_n, tot_in, tot_lo, tot_hi, fmt(FRAC_VOL, ".1f"),
                    fmt(37 * FRAC_VOL, ".1f"), fmt(70 * FRAC_VOL, ".1f")))
    # Absorbance noise on C: dC/dA = C_A, so the relative noise is C_A x dA / C. The lowest
    # recorded in-band C in the run comes from the 13 recorded screening readings.
    lines.append("")
    lines.append("% --- absorbance noise on C ---")
    c_low = min(t[1] for t in all_in) if all_in else None
    if c_low is not None:
        for dA, cc in [(0.001, 0.5), (0.001, c_low), (0.005, 0.5)]:
            pct = 100 * C_A * dA / cc
            lines.append("noise +/- %s at $C$ = %s mg/mL -> +/- %s %% \\\\ \\hline"
                         % (fmt(dA, ".3f"), fmt(cc, ".6f"), fmt(pct, ".2f")))
    else:
        lines.append("no in-band reading, so the absorbance-noise percentage is not computable \\\\ \\hline")


    # Worked-example blocks for Section 6.7 to 6.11. The report lays every chain out as
    # one line per step, aligned at the equals sign, plain-language label in the left
    # column, so the numbers the worked examples print are generated here in chain
    # order and never typed. Units and verdict words sit in the label and the arithmetic
    # stays bare, so no line runs past the margin: each block is footnotesize. Formats:
    # reading 3 dp; c, m, n 6 dp; U over the incubation 6 dp; U/mL 6 dp on the screening
    # chain and 4 dp on the pellet chain; U in the tube 2 dp; Bradford ug, mg/mL and
    # specific activity 4 dp. Each chain step is one line.
    lines.append("")
    lines.append("% --- worked examples, LaTeX blocks for Section 6.7 to 6.11 ---")

    def align_block(rows):
        out = [r"\begingroup\footnotesize", r"\begin{align*}"]
        for lab, math in rows:
            out.append(r"\text{%s} & %s \\" % (lab, math))
        out.append(r"\end{align*}")
        out.append(r"\endgroup")
        return out

    def minus_blank(reading, blank):
        if blank < 0.0:
            return "= %s - (%s) = %s" % (format(reading, ".3f"), format(blank, ".3f"),
                                         format(reading - blank, ".3f"))
        return "= %s - %s = %s" % (format(reading, ".3f"), format(blank, ".3f"),
                                   format(reading - blank, ".3f"))

    def short_label(label):
        last = label.split()[-1]
        return "cut " + last if last.isdigit() else last

    def band_row(res, label):
        short = short_label(label)
        if res["a_corr"] < a_lo:
            return ("%s, band test: below the lowest standard, $A_{540}$" % short,
                    "= %s < %s" % (format(res["a_corr"], ".3f"), format(a_lo, ".3f")))
        if res["a_corr"] > a_hi:
            return ("%s, band test: above the top standard, $A_{540}$" % short,
                    "= %s > %s" % (format(res["a_corr"], ".3f"), format(a_hi, ".3f")))
        return ("%s, band test: inside the band, $A_{540}$" % short,
                "= %s \\leq %s \\leq %s"
                % (format(a_lo, ".3f"), format(res["a_corr"], ".3f"), format(a_hi, ".3f")))

    def fmt_df(df):
        """Dilution factor as printed: whole factors plain, 6.666667 as 6.67.

        The pellet dilution is 850 uL PBS + 150 uL sample, so DF = 1000/150 = 6.666667.
        An int() cast would print 6 and put the wrong factor in the chain, so the
        factor is printed as a number, not as an integer.
        """
        return format(int(df), "d") if float(df).is_integer() else format(df, ".2f")

    def df_term(df):
        """Dilution factor inside a product: the exact ratio, so the product carries.

        The pellet chain prints n x DF/(5 x 1). 6.67 is a rounded label for
        1000/150 = 6.666667, and the rounded label gives a product that does not
        come to the number the chain computes: a rounded label is not the factor
        that produced the result. 1000/150 from the dilution volumes carries.
        """
        if float(df).is_integer():
            return format(int(df), "d")
        for den in (150.0, 300.0, 250.0, 1000.0):
            num = df * den
            if abs(num - round(num)) < 1e-6:
                return "%d/%d" % (round(num), int(den))
        return format(df, ".6f")

    def dns_rows(res, reading, blank, df, u_spec, label, tube_vol, tail=()):
        u_short = res["n"] / T_MIN
        pfx = short_label(label)
        rows = [
            ("%s, reading from the sheet, $A_{540}$" % label, "= %s" % format(reading, ".3f")),
        ]
        if blank:
            rows.append(("%s, minus the plate blank" % pfx, minus_blank(reading, blank)))
        rows += [
            ("%s, $C$ in mg/mL of measuring solution" % pfx,
             r"= %s \times %s + %s = %s"
             % (format(C_A, ".2f"),
                format(res["a_corr"], ".3f") if blank else format(reading, ".3f"),
                format(C_B, ".4f"), format(res["c"], ".6f"))),
            ("%s, $m$ in the 1 mL of measuring solution, mg" % pfx,
             r"= %s \times 1 = %s" % (format(res["c"], ".6f"), format(res["m"], ".6f"))),
            (r"%s, $n$ in $\mu$mol" % pfx,
             r"= %s \times 1000/180.156 = %s" % (format(res["m"], ".6f"), format(res["n"], ".6f"))),
            ("%s, U in the 5 min incubation" % pfx,
             r"= %s/5 = %s" % (format(res["n"], ".6f"), format(u_short, ".6f"))),
            ("%s, U/mL at DF %s" % (pfx, fmt_df(df)),
             r"= %s \times %s/(5 \times 1) = %s"
             % (format(u_short, ".6f"), df_term(df), format(res["u_per_ml"], u_spec))),
        ]
        if tube_vol:
            rows.append(("%s, U in the %s mL tube" % (pfx, format(tube_vol, ".1f")),
                         r"= %s \times %s = %s"
                         % (format(res["u_per_ml"], u_spec), format(tube_vol, ".1f"),
                            format(res["u_per_ml"] * tube_vol, ".2f"))))
        rows.extend(tail)
        return rows

    lines.append("%G loading")
    lines += align_block([
        ("Sample loaded", "= 20\\ \\mu\\text{L}"),
        ("Loading buffer loaded", "= 5\\ \\mu\\text{L}"),
        ("Loaded mixture", "= 20 + 5 = 25\\ \\mu\\text{L}"),
        ("Stock fraction in the lane", r"= 5/25 = %s" % fmt(frac, ".3f")),
        ("Working strength, sheet basis",
         r"= 6 \times %s = %s\times" % (fmt(frac, ".3f"), fmt(intended, ".2f"))),
        ("Working strength as run",
         r"= 2 \times %s = %s\times" % (fmt(frac, ".3f"), fmt(as_run, ".2f"))),
        ("Weaker by", r"= %s/%s = %s\ \text{fold}"
         % (fmt(intended, ".2f"), fmt(as_run, ".2f"), fmt(intended / as_run, ".2f"))),
    ])
    lines.append(r"\textbf{Component} & \textbf{2$\times$ bottle} & \textbf{as run} & \textbf{sheet basis} \\ \hline")
    lines.append(r"Tris & %s M & %s M & %s M \\ \hline"
                 % (fmt(tris_2x, ".3f"), fmt(tris_2x * as_run, ".3f"), fmt(tris_2x * intended, ".3f")))
    lines.append(r"SDS & %s\,\%% & %s\,\%% & %s\,\%% \\ \hline"
                 % (fmt(sds_2x, ".1f"), fmt(sds_2x * as_run, ".2f"), fmt(sds_2x * intended, ".2f")))
    lines.append(r"Glycerol & %s\,\%% & %s\,\%% & %s\,\%% \\ \hline"
                 % (fmt(gly_2x, ".1f"), fmt(gly_2x * as_run, ".2f"), fmt(gly_2x * intended, ".2f")))
    lines.append(r"DTT & %s M & %s M & %s M \\ \hline"
                 % (fmt(dtt_2x, ".3f"), fmt(dtt_2x * as_run, ".3f"), fmt(dtt_2x * intended, ".3f")))

    lines.append("%G gel")
    lines += align_block([("Gel cast in the run",
                           r"= %s\,\%%\ \text{resolving, top of range}\ %s\ \text{kDa}"
                           % (fmt(PCT_RESOLVING, ".1f"), fmt(ranges[12][1] / 1000.0, ".1f")))]
                         + [("%s kDa tetramer" % fmt(mass, ".1f"),
                             r"= %s/%s = %s\ \text{fold above the range}"
                             % (fmt(mass, ".1f"), fmt(ranges[12][1] / 1000.0, ".1f"),
                                fmt(mass / (ranges[12][1] / 1000.0), ".2f")))
                            for mass in (209.0, 220.0, 239.0)])
    lines.append(r"\textbf{Acrylamide (\%)} & \textbf{Range (Da)} \\ \hline")
    for k in sorted(ranges, reverse=True):
        lo, hi = ranges[k]
        lines.append(r"%s\,\%% & %s--%s \\ \hline"
                     % (fmt(k, ".1f"), format(lo, ",d"), format(hi, ",d")))

    def band_mark(res):
        return r"\checkmark" if res["in_range"] else r"$\times$"

    # one worked DNS chain, the strongest recorded one: short column fraction 4
    lines.append("%G dnsChain")
    sc = screen_chain[("short column", 4)]
    lines += align_block(dns_rows(sc["res"], sc["reading"], sc["blank"], sc["df"], ".6f",
                                  "short column F4", FRAC_VOL)
                         + [band_row(sc["res"], "short column F4")])

    # the remaining 12 screening tubes run the same chain; their results sit in one table
    lines.append("%G screenTable")
    lines.append(r"\textbf{Column} & \textbf{Fraction} & \textbf{A$_{540}$} & \textbf{DF} "
                 r"& \textbf{$C$ (mg/mL)} & \textbf{U/mL} & \textbf{U in 2.0 mL tube} "
                 r"& \textbf{Band} \\ \hline")
    for label, f in sorted(screen_chain, key=lambda k: (k[0] == "short column", k[1])):
        e = screen_chain[(label, f)]
        res = e["res"]
        band = band_mark(res)
        lines.append(r"%s & %d & %s & %d & %s & %s & %s & %s \\ \hline"
                     % ("Long" if label == "long column" else "Short", f,
                        format(e["reading"], ".3f"), e["df"], format(res["c"], ".6f"),
                        format(res["u_per_ml"], ".6f") if res["in_range"] else "---",
                        format(res["u_per_ml"] * FRAC_VOL, ".2f") if res["in_range"] else "---",
                        band))

    # one worked chain on the precipitation pellet: cut 2
    lines.append("%G pelletChain")
    pc = pellet_chain[2]
    lines += align_block(dns_rows(pc["res"], pc["reading"], pc["blank"], pc["df"], ".4f",
                                  "cut 2", PELLET_PER_ML) + [band_row(pc["res"], "cut 2")])

    lines.append("%G pelletTable")
    pdf = fmt_df(pellet_chain[2]["df"]) if 2 in pellet_chain else "1"
    lines.append(r"\textbf{Cut} & \textbf{A$_{540}$} & \textbf{$C$ (mg/mL)} "
                 r"& \textbf{U over 5 min} & \textbf{U/mL, DF %s} "
                 r"& \textbf{U in 2.0 mL tube} & \textbf{Band} \\ \hline" % pdf)
    for cut in sorted(pellet_chain):
        pc = pellet_chain[cut]
        res = pc["res"]
        band = band_mark(res)
        lines.append(r"%d & %s & %s & %s & %s & %s & %s \\ \hline"
                     % (cut, format(pc["reading"], ".3f"), format(res["c"], ".6f"),
                        format(res["n"] / 5.0, ".6f") if res["in_range"] else "---",
                        format(res["u_per_ml"], ".4f") if res["in_range"] else "---",
                        format(res["u_per_ml"] * PELLET_PER_ML, ".2f")
                        if res["in_range"] else "---", band))

    lines.append("%G pooltable")
    lines.append(r"\textbf{Fraction} & \textbf{A$_{540}$} & \textbf{Blank-corrected} "
                 r"& \textbf{DF} & \textbf{$C$ (mg/mL)} & \textbf{Band} \\ \hline")
    for f in LONG_POOL:
        e = screen_chain[("long column", f)]
        lines.append(r"%d & %s & %s & %d & %s & %s \\ \hline"
                     % (f, format(e["reading"], ".3f"), format(e["res"]["a_corr"], ".3f"),
                        e["df"], format(e["res"]["c"], ".6f"),
                        band_mark(e["res"])))

    lines.append("%G pbs")
    lines += align_block([
        ("Fractions collected", r"= 37 + 70 = 107"),
        ("PBS in the DF 5 dilution, per tube", r"= 1.0 - 0.2 = 0.8\ \text{mL}"),
        ("PBS in the DF 3 dilution, per tube", r"= 1.0 - 0.3 = 0.7\ \text{mL}"),
        ("PBS for the screening dilutions", r"= 37 \times 0.8 + 70 \times 0.7 = 78.6\ \text{mL}"),
    ])

    if brad:
        aB, bB = brad["aB"], brad["bB"]
        breads = {}
        for r in read_rows("bradford_samples.csv",
                           ["sample", "df", "sample_uL", "A595"]):
            digits = "".join(ch for ch in str(r.get("sample", "")) if ch.isdigit())
            if digits and isinstance(r["A595"], float) and isinstance(r["sample_uL"], float):
                breads[int(digits)] = r

        # one worked Bradford chain: cut 1, the only reading inside the BSA series
        lines.append("%G bradChain")
        r1 = breads[1]
        lines += align_block([
            ("cut 1, reading from the sheet, $A_{595}$", "= %s" % format(r1["A595"], ".3f")),
            (r"cut 1, $\mu$g of BSA in the tube",
             r"= (%s - %s)/%s = %s"
             % (format(r1["A595"], ".3f"), format(bB, ".4f"), format(aB, ".8f"),
                format(ext[1]["ug"], ".4f"))),
            ("cut 1, protein at DF %d, mg/mL" % int(r1["df"]),
             r"= %s/%s \times %s = %s"
             % (format(ext[1]["ug"], ".4f"), format(int(r1["sample_uL"]), ".0f"),
                format(int(r1["df"]), ".0f"), format(ext[1]["conc"], ".4f"))),
            (r"band test on the BSA series, $\mu$g",
             r"= %s \leq %s \leq %s"
             % (format(xb_lo, ".0f"), format(ext[1]["ug"], ".4f"), format(xb_hi, ".0f"))),
            ("Extract 1 protein in 30.0 mL, mg",
             r"= %s \times 30.0 = %s"
             % (format(ext[1]["conc"], ".4f"), format(ext[1]["conc"] * v1, ".2f"))),
        ])

        lines.append("%G bradTable")
        lines.append(r"\textbf{Cut} & \textbf{A$_{595}$} & \textbf{$\mu$g BSA in the tube} "
                     r"& \textbf{Protein (mg/mL)} & \textbf{Band} \\ \hline")
        for cut in sorted(breads):
            r = breads[cut]
            ug = ext[cut]["ug"]
            band = r"\checkmark" if xb_lo <= ug <= xb_hi else r"$\times$"
            lines.append(r"%d & %s & %s & %s & %s \\ \hline"
                         % (cut, format(r["A595"], ".3f"), format(ug, ".4f"),
                            format(ext[cut]["conc"], ".4f"), band))

        lines.append("%G ce2")
        lines += align_block([
            ("Crude Enzyme 2 protein in 12.0 mL, mg",
             r"= %s \times 12.0 = %s"
             % (format(ext[4]["conc"], ".4f"), format(ext[4]["conc"] * v2, ".2f"))),
            ("Crude Enzyme 2 activity in 12.0 mL, U",
             r"= %s \times 12.0 = %s"
             % (format(pellet_u[4], ".4f"), format(pellet_u[4] * v2, ".2f"))),
            ("Crude Enzyme 2 specific activity, U/mg",
             r"= %s/%s = %s"
             % (format(pellet_u[4], ".4f"), format(ext[4]["conc"], ".4f"),
                format(pellet_u[4] / ext[4]["conc"], ".4f"))),
        ])

    lines.append("%G saTable")
    lines.append(r"\textbf{Stage} & \textbf{U/mL} & \textbf{Protein (mg/mL)} & \textbf{U/mg} \\ \hline")
    for cut in (2, 3):
        lines.append(r"cut %d & %s & %s & %s \\ \hline"
                     % (cut, format(pellet_u[cut], ".4f"), format(ext[cut]["conc"], ".4f"),
                        format(pellet_u[cut] / ext[cut]["conc"], ".4f")))

    lines.append("%G noise")
    inv_a = format(C_A, ".2f")
    noise_rows = [
        (r"Sensitivity of $C$ to $A_{540}$, mg/mL per absorbance",
         r"= dC/dA = %s" % inv_a),
    ]
    if c_low is not None:
        for dA, cc in [(0.001, 0.5), (0.001, c_low), (0.005, 0.5)]:
            noise_rows.append((r"Noise $\pm$%s at $C$ = %s, in percent" % (fmt(dA, ".3f"), fmt(cc, ".6f")),
                               r"= %s \times %s/%s = %s\,\%%"
                               % (inv_a, format(dA, ".3f"), fmt(cc, ".6f"),
                                  fmt(100 * C_A * dA / cc, ".2f"))))
    noise_rows.append(("Timing slip of 2 s over 300 s, in percent",
                       r"= 2/300 = %s\,\%%" % fmt(100 * 2.0 / 300.0, ".2f")))
    lines += align_block(noise_rows)

    lines.append("%G water")
    lines.append(r"\textbf{Draw} & \textbf{Volume (mL)} \\ \hline")
    for k, v in draws:
        lines.append(r"%s & %s \\ \hline" % (k, fmt(v, ".1f")))
    lines.append(r"Total draw on the 2000 mL batch & %s \\ \hline" % fmt(total, ".1f"))
    lines.append(r"Reserve left in the batch & %s \\ \hline" % fmt(2000.0 - total, ".1f"))
    lines.append("%G end")

    # purification summary
    ordered = [s for s in STAGES if s in best]
    totals = {s: (best[s]["res"]["u_per_ml"] * vols[s] if vols.get(s) else None)
              for s in ordered}
    spec = {s: (best[s]["res"]["u_per_ml"] / protein[s]["conc"]
                if protein.get(s) and protein[s]["conc"] else None) for s in ordered}

    lines.append("")
    lines.append("% --- purification summary ---")
    if ordered:
        lines.append("\\textbf{Item} & " + " & ".join("\\textbf{%s}" % STAGE_LABEL[s]
                                                      for s in ordered) + " \\\\ \\hline")
        for label, cell in [
            ("Total volume (mL)", lambda i, s: fmt(vols.get(s), ".2f")),
            ("Dilution factor used", lambda i, s: fmt(best[s]["df"], ".0f")),
            ("Protein (mg/mL)", lambda i, s: fmt(protein[s]["conc"], ".4f") if s in protein else " "),
            ("Protein basis", lambda i, s: ("Bradford, BSA-equivalent" if s in protein else " ")),
            ("U/mL", lambda i, s: fmt(best[s]["res"]["u_per_ml"], ".4f")),
            ("Total activity (U)", lambda i, s: fmt(totals[s], ".2f")),
            ("Specific activity (U/mg)", lambda i, s: fmt(spec[s], ".4f")),
            ("Yield (\\%)", lambda i, s: yield_cell(i, s, ordered, totals)),
            ("Fold purification", lambda i, s: fmt(spec[s] / spec[ordered[0]]
                                                   if spec[s] and spec[ordered[0]] else None, ".3f")),
        ]:
            lines.append("%s & %s \\\\" % (label, " & ".join(cell(i, s)
                                                             for i, s in enumerate(ordered))))
        lines.append("\\hline")
    else:
        lines.append("no stage activity, so the purification summary is not computable \\\\ \\hline")

    # criterion failures, visible at the console
    for s in best:
        res = best[s]["res"]
        if not res["in_range"]:
            warns.append("%s at %s: reading outside the band %s--%s on $A_{540}$, dilute further, no extrapolation"
                         % (STAGE_LABEL[s], best[s]["level"], format(a_lo, ".3f"), format(a_hi, ".3f")))
    if r2 < R2_ACCEPT:
        warns.append("standard curve R^2 = %.5f below %.2f" % (r2, R2_ACCEPT))
    for s in STAGES:
        if s in best and not vols.get(s):
            warns.append("%s: stage volume missing in stage_volumes.csv, total U and yield not computable"
                         % STAGE_LABEL[s])
        if s in best and s not in protein:
            warns.append("%s: protein missing, specific activity and fold purification not "
                         "computable. Extract 1 and gel_pool go in protein.csv; Crude Enzyme 2 "
                         "is Bradford, so bradford.csv and bradford_samples.csv need readings"
                         % STAGE_LABEL[s])
    if demo:
        warns.append("demo mode does not read ams.csv; saturation needs recorded mass, volume after dissolving, temperature and solubility")
        warns.append("demo mode has no Bradford readings: Crude Enzyme 2 protein is a dye number, so bradford.csv and bradford_samples.csv need real readings before specific activity on Crude Enzyme 2 can be printed")
    elif not ams:
        warns.append("saturation not computable: ams.csv is empty (mass_g, vol_final_mL, temp_C, c_sat_g_per_mL)")
    elif not (0.65 <= ams["S"] <= 0.75):
        warns.append("saturation %.1f %% is outside the 65--75 %% window, so the protein set precipitated is not the 70 %% set"
                     % (ams["S"] * 100))
    if demo:
        warns.append("demo mode uses the course notes' assumed values, not measured data")

    with open(os.path.join(HERE, "result_tables.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("plotted fit: A = %.7f x %+.7f, R2 = %.8f" % (a, b, r2))
    print("basis for C: C = %.2f A + %.4f mg/mL, band A540 %s--%s"
          % (C_A, C_B, format(a_lo, ".3f"), format(a_hi, ".3f")))
    if brad:
        print("Bradford: a_B = %.10f, b_B = %.7f, R2 = %.8f, protein = %.4f mg/mL "
              "on %d in-range samples, dye basis" % (brad["aB"], brad["bB"], brad["r2B"],
                                                     brad["conc"], brad["n"]))
    if ams:
        print("ammonium sulfate: %.2f g in %.2f mL at %s C, c_sat %s g/mL -> saturation %.1f%%"
              % (ams["mass_g"], ams["vol_final_mL"], fmt(ams["temp_C"], ".1f"),
                 format(ams["c_sat"], ".3f"), ams["S"] * 100))
    for s in ordered:
        print("%s at %s, DF %s: U/mL = %.6f, total U = %s"
              % (STAGE_LABEL[s], best[s]["level"], best[s]["df"],
                 best[s]["res"]["u_per_ml"], fmt(totals[s], ".2f")))
    for w in warns:
        print("CHECK: " + w)
    print("FINISHED", file=sys.stderr)


def yield_cell(i, s, ordered, totals):
    """Yield against the previous stage, on the volume actually processed."""
    if i == 0:
        return " "
    prev = totals[ordered[i - 1]]
    if not totals[s] or not prev:
        return " "
    val = totals[s] / prev * 100
    if val > 100.0:
        return "OVER 100\\%, volume recorded wrongly"
    return format(val, ".2f")


if __name__ == "__main__":
    main()



