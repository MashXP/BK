#!/usr/bin/env python3
"""Reverse-check the report against the source .docx files.

Convert report.tex to plain text with pandoc, dump each .docx to plain text,
then fuzzy-match every docx paragraph against the report paragraphs.

Usage: .venv/bin/python check_missing.py [options]
  --tex PATH      LaTeX master file   (default: report.tex next to this script)
  --src  DIR      directory with .docx (default: parent dir of --tex)
  --threshold N   similarity ratio to count as present (default 0.80)
  --exclude P     skip .docx whose name contains P (repeatable)
  --list-missing  print every missing paragraph in full
"""

import argparse
import difflib
import os
import re
import subprocess
import sys
import unicodedata

from docx import Document


def norm(s: str) -> str:
    """Lowercase, strip accents, keep letters and digits only."""
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c for c in s.lower() if c.isalnum())


def report_text(tex_path: str) -> list:
    """report.tex -> list of plain-text paragraphs via pandoc."""
    out = subprocess.run(
        ["pandoc", "-t", "plain", "--wrap=none", tex_path],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    # pandoc hard-wraps nothing, footnotes are emitted as paragraphs; split on blank lines
    paras = [p.strip() for p in re.split(r"\n\s*\n", out)]
    return [p for p in paras if p]


def docx_text(path: str) -> list:
    doc = Document(path)
    return [p.text.strip() for p in doc.paragraphs if p.text.strip()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--tex", default=os.path.join(here, "report.tex"))
    ap.add_argument("--src", default=os.path.dirname(os.path.abspath(ap.get_default("tex"))))
    ap.add_argument("--threshold", type=float, default=0.80)
    ap.add_argument("--exclude", action="append", default=[])
    ap.add_argument("--list-missing", action="store_true")
    a = ap.parse_args()

    rep = [norm(p) for p in report_text(a.tex)]
    files = sorted(
        f
        for f in os.listdir(a.src)
        if f.lower().endswith(".docx")
        and not f.startswith("~$")
        and not f.startswith(".~lock")
        and not any(x in f for x in a.exclude)
    )
    if not files:
        print(f"no .docx files in {a.src}", file=sys.stderr)
        return 2

    print(f"tex      : {a.tex}  ({len(rep)} paragraphs of plain text)")
    print(f"src      : {a.src}")
    print(f"threshold: {a.threshold}")
    if a.exclude:
        print(f"excluded : {', '.join(a.exclude)}")
    print()

    missing_all = []
    total = 0
    for fname in files:
        paras = docx_text(os.path.join(a.src, fname))
        hits = 0
        missing = []
        for i, raw in enumerate(paras, start=1):
            t = norm(raw)
            if len(t) < 6:
                continue
            total += 1
            best = max((difflib.SequenceMatcher(None, t, r).ratio() for r in rep), default=0.0)
            if best >= a.threshold:
                hits += 1
            else:
                missing.append((i, raw, best))
        cov = 100.0 * hits / len(paras) if paras else 0.0
        print(f"{fname}: {len(paras)} paragraphs, {hits} present, {len(missing)} missing, coverage {cov:.1f}%")
        missing_all.extend((fname, m) for m in missing)

    print()
    print(f"TOTAL: {total} paragraphs checked, {len(missing_all)} below threshold")
    print()

    if a.list_missing and missing_all:
        print("MISSING:")
        for fname, (idx, raw, r) in missing_all:
            print(f"  {fname} #{idx} ratio {r:.2f}: {raw[:120]}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
