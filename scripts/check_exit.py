"""check_exit.py -- exit status for the checking scripts (S44, round-9 finding I10).

A checking script writes a JSON report whose verdicts are strings "PASS"/"FAIL" (any key) or booleans under keys
named "pass", "ok", "all_pass" or ending in "_ok"/"_pass".  finish() reads the report the script just wrote and
returns the exit status:
  normal run:   0 if no verdict failed, 1 otherwise;
  --plant run:  0 if at least one verdict failed (the planted fault was caught), 1 if every verdict passed.
So a genuine failure stops `set -e` in regen_all.sh, and a planted fault that goes unnoticed does too.

Usage (at the end of a script):  import check_exit; sys.exit(check_exit.finish(sys.argv))
"""
import json

BOOL_KEYS = ("pass", "ok", "all_pass")


def verdicts(x, key=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from verdicts(v, str(k))
    elif isinstance(x, list):
        for v in x:
            yield from verdicts(v, key)
    elif isinstance(x, str) and x.strip().upper() in ("PASS", "FAIL"):
        yield key, x.strip().upper() == "PASS"
    elif isinstance(x, bool) and (key in BOOL_KEYS or key.endswith("_ok") or key.endswith("_pass")):
        yield key, x


def status(report, plant):
    v = list(verdicts(report))
    failed = [k for k, ok in v if not ok]
    if plant:
        return (0 if failed else 1), v, failed
    return (1 if failed else 0), v, failed


def finish(argv):
    plant = "--plant" in argv
    out = [a for a in argv[1:] if a.endswith(".json") and not a.startswith("--")][-1]
    code, v, failed = status(json.load(open(out)), plant)
    print(f"check_exit: {len(v)} verdicts, {len(failed)} failed, mode {'plant' if plant else 'normal'} -> exit {code}")
    return code


if __name__ == "__main__":
    import sys
    rep = json.load(open(sys.argv[1]))
    code, v, failed = status(rep, "--plant" in sys.argv)
    print(len(v), "verdicts; failed:", failed[:20], "-> exit", code)
