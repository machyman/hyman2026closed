#!/usr/bin/env python3
"""Verify that the ESM cross-reference numbers hard-coded in main.tex still
match the auto-numbered labels actually produced by esm.tex.

The main paper and the ESM are compiled as independent files, so the main
paper cannot resolve \\ref into the ESM without risking "??" output in a
standalone production compile. Instead, the ESM numbers live in a macro block
in main.tex's preamble (single source of truth). This script parses esm.aux
and asserts every paired macro still equals the ESM's real label number; it
exits non-zero on any drift, turning a previously-silent failure into a loud,
build-breaking one.

Usage:
    python check_esm_refs.py [--main MAIN_TEX] [--aux ESM_AUX] [--tag TAG]

Defaults: main.tex in CWD, esm.aux in CWD (run after compiling esm.tex once).

The same check runs in the other direction (the ESM's hard-coded main-paper
numbers against main.aux) with --tag "main label":
    python check_esm_refs.py --main esm.tex --aux main.aux --tag "main label"
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Macro definitions in main.tex are annotated:  \newcommand{\macro}{value}% esm label: <label>
def macro_re(tag: str) -> re.Pattern:
    return re.compile(
        r"\\newcommand\{\\(?P<macro>\w+)\}\{(?P<value>[^}]*)\}\s*%\s*" + re.escape(tag)
        + r":\s*(?P<label>[\w:]+)"
    )


MACRO_RE = macro_re("esm label")
# esm.aux entries:  \newlabel{<label>}{{<number>}{<page>}...}
AUX_RE = re.compile(r"\\newlabel\{(?P<label>[^}]+)\}\{\{(?P<number>[^}]*)\}")


def load_macro_pairs(main_tex: Path, pattern: re.Pattern = MACRO_RE) -> dict[str, tuple[str, str]]:
    """Return {label: (macro_name, declared_value)} for paired macros only."""
    text = main_tex.read_text(encoding="utf-8")
    pairs: dict[str, tuple[str, str]] = {}
    for m in pattern.finditer(text):
        pairs[m["label"]] = (m["macro"], m["value"])
    return pairs


def load_aux_numbers(esm_aux: Path) -> dict[str, str]:
    text = esm_aux.read_text(encoding="utf-8", errors="ignore")
    return {m["label"]: m["number"] for m in AUX_RE.finditer(text)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--main", default="main.tex", type=Path)
    ap.add_argument("--aux", default="esm.aux", type=Path)
    ap.add_argument("--tag", default="esm label")
    args = ap.parse_args()

    if not args.main.exists():
        print(f"ERROR: {args.main} not found", file=sys.stderr)
        return 2
    if not args.aux.exists():
        print(f"ERROR: {args.aux} not found (compile esm.tex first)", file=sys.stderr)
        return 2

    pairs = load_macro_pairs(args.main, macro_re(args.tag))
    aux = load_aux_numbers(args.aux)
    if not pairs:
        print("ERROR: no paired ESM-reference macros found in main.tex", file=sys.stderr)
        return 2

    mismatches, missing, ok = [], [], []
    for label, (macro, declared) in sorted(pairs.items()):
        actual = aux.get(label)
        if actual is None:
            missing.append((macro, label))
        elif actual != declared:
            mismatches.append((macro, label, declared, actual))
        else:
            ok.append((macro, label, declared))

    for macro, label, declared in ok:
        print(f"  OK    \\{macro:<20} = {declared:<5} (esm label {label})")
    for macro, label in missing:
        print(f"  MISS  \\{macro:<20} -> label '{label}' not in esm.aux")
    for macro, label, declared, actual in mismatches:
        print(f"  DRIFT \\{macro:<20} declares {declared} but esm.aux has {actual} ({label})")

    if mismatches or missing:
        print(f"\nFAIL: {len(mismatches)} drifted, {len(missing)} missing.", file=sys.stderr)
        return 1
    print(f"\nPASS: {len(ok)} ESM cross-references verified against esm.aux.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
