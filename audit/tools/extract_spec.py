#!/usr/bin/env python3
"""Extract atomic requirements from a specification (Markdown) into a CSV.

The specifications are not versioned (they are prompts pasted in working
sessions). This script turns one into `audit/sources/<CODE>.csv`: one line
per bullet or numbered item, with its section. `build_registry.py` reads
these CSV files.

    python audit/tools/extract_spec.py SPEC.md CODE > audit/sources/CODE.csv

CODE is a short stable prefix (MP = Master Plan, UA = Ultimate Analytics,
VU = Visual Upgrade). Ids are `<CODE>-<section>-<n>`: stable as long as the
specification text does not change.
"""
import csv
import re
import sys


def main() -> None:
    path, code = sys.argv[1], sys.argv[2]
    section, title, n = "0", "", 0
    w = csv.writer(sys.stdout, delimiter=";", lineterminator="\n")
    w.writerow(["id", "spec", "section", "section_title", "requirement"])
    in_code = False
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^#{1,3}\s+(\d+)(?:\.(\d+))?\.?\s+(.*)$", line)
        if m:
            section = m.group(1)
            title, n = m.group(3).strip(), 0 if m.group(2) is None else n
            continue
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*\S)\s*$", line)
        if m and len(m.group(1)) > 2:
            n += 1
            w.writerow([f"{code}-{int(section):02d}-{n:03d}", code, section, title, m.group(1)])


if __name__ == "__main__":
    main()
