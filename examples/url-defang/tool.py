#!/usr/bin/env python3
"""URL Defang: make links safe to paste into an incident report."""
import argparse
import re
import sys

VERSION = "1.0.0"


def analyse(text):
    """Return every URL in the text, rewritten so it cannot be clicked."""
    urls = re.findall(r"https?://[^\s\"'<>]+", text)
    return [u.replace("http", "hxxp", 1).replace(".", "[.]") for u in urls]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="input file to check")
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args(argv)
    with open(args.file, encoding="utf-8", errors="replace") as handle:
        findings = analyse(handle.read())
    for item in findings:
        print(item)
    print(f"{len(findings)} finding(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
