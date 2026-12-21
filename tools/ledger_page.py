"""ledger_page.py -- write NUMBERS.md, the website's table of printed numbers, from NUMBER_LEDGER.csv.

Every row of the ledger becomes one table row: the printed value, where the paper prints it, the script and
output that produce it, the tolerance and the status that tools/check_ledger.py recorded. Producer files are
linked on github.com. Pipes in cells are escaped so that no row splits.

Author:  James M. Hyman (written by Claude at the author's direction)
Date:    2026-12-20   Version v1_0_0
Usage:   python3 -I tools/ledger_page.py NUMBER_LEDGER.csv NUMBERS.md
"""
import csv
import re
import sys

REPO = "https://github.com/machyman/hyman2026closed/blob/main/"


def cell(s):
    return (s or "").replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ").strip()


def producer(s):
    parts = []
    for piece in (s or "").split(";"):
        piece = piece.strip()
        m = re.match(r"((?:scripts|tools|records|data|paper)/[^\s#(]+)(.*)", piece)
        if m and not m.group(1).startswith("paper/"):
            rest = m.group(2).strip()
            if rest.startswith("#"):
                rest = f"`{rest}`"  # an output key, shown as code so its underscores stay literal
            parts.append(f"[`{m.group(1)}`]({REPO}{m.group(1)})" + (f" {cell(rest)}" if rest else ""))
        else:
            parts.append(f"`{cell(piece)}`" if piece.startswith("paper/") else cell(piece))
    return "; ".join(parts)


def main():
    src, out = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    lines = [
        "# Where each printed number comes from",
        "",
        f"This table lists all {len(rows)} rows of `NUMBER_LEDGER.csv`. Each row ties numbers printed in the paper "
        "to the script and output that produce them. `tools/check_ledger.py` reads the outputs and compares each "
        "printed value within the stated tolerance; it rewrote the ledger for this release. Status counts: "
        + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ". Rows marked `unchecked` are figures, "
        "checked by eye.",
        "",
        "| Row | Printed | Where | Producer | Tolerance | Status |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {cell(r['id'])} | {cell(r['printed_value'])} | {cell(r['where_printed'])} | "
                     f"{producer(r['producer'])} | {cell(r['tolerance'])} | {cell(r['status'])} |")
    lines += ["", "Regenerate this page with `python3 -I tools/ledger_page.py NUMBER_LEDGER.csv NUMBERS.md`.", ""]
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"{out}: {len(rows)} rows")


if __name__ == "__main__":
    main()
