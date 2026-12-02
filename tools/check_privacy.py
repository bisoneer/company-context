#!/usr/bin/env python3
"""Fail if text holds a forbidden term (.local/forbidden.txt) or a machine-specific string.

Usage:
  python3 tools/check_privacy.py [--require-forbidden]            scan every tracked file
  python3 tools/check_privacy.py [--require-forbidden] --staged   scan staged blobs (pre-commit)
  python3 tools/check_privacy.py [--require-forbidden] --message FILE   scan a commit message
Output names file:line and the kind of hit, never the matched text.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORBIDDEN_FILE = ROOT / ".local" / "forbidden.txt"
SKIP = {"LICENSE"}
GENERIC = [
    ("email", re.compile(r"[\w.+-]+@(?!example\.)[\w-]+\.[\w.-]+")),
    ("private-ip", re.compile(
        r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+"
        r"|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+)\b")),
    ("machine-path", re.compile(r"/(?:home|mnt|Users|Volumes)/[\w.-]+")),
    ("token", re.compile(r"\b(?:gh[pousr]_|sk-|xox[bp]-)[A-Za-z0-9_-]{16,}")),
]


def load_forbidden(path=FORBIDDEN_FILE):
    if not path.is_file():
        return None
    lines = path.read_text().splitlines()
    return [ln.strip().lower() for ln in lines if ln.strip() and not ln.startswith("#")]


def scan_text(text, forbidden):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        if any(term in low for term in forbidden or []):
            hits.append((n, "forbidden-term"))
        for kind, rx in GENERIC:
            if rx.search(line):
                hits.append((n, kind))
    return hits


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          errors="replace", check=True).stdout


def main(argv):
    forbidden = load_forbidden()
    if forbidden is None:
        if "--require-forbidden" in argv:
            print(f"privacy guard: {FORBIDDEN_FILE} missing, refusing", file=sys.stderr)
            return 1
        print("privacy guard: no forbidden list, generic checks only", file=sys.stderr)
    if "--message" in argv:
        items = [("commit-message", pathlib.Path(argv[argv.index("--message") + 1]).read_text())]
    elif "--staged" in argv:
        names = _git("diff", "--cached", "--name-only", "--diff-filter=ACM").split("\n")
        items = [(f, _git("show", f":{f}")) for f in names if f and f not in SKIP]
    else:
        items = [(f, (ROOT / f).read_text(errors="replace"))
                 for f in _git("ls-files").split("\n") if f and f not in SKIP]
    bad = 0
    for name, text in items:
        for _, kind in scan_text(name, forbidden):
            print(f"{name}:0: {kind} (file name)", file=sys.stderr)
            bad += 1
        for lineno, kind in scan_text(text, forbidden):
            print(f"{name}:{lineno}: {kind}", file=sys.stderr)
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
