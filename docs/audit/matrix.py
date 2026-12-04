"""Builds the requirements matrix of the audit from the specification.

Usage: python docs/audit/matrix.py SPEC.md [--check]

SPEC.md is the « Advanced Intelligence, Replay & Smart Lineup Engine »
specification (not versioned here). Each bullet or numbered item of a
section « ## N. Title » is one atomic requirement (AL-NN-MMM); a section with
no item counts as one requirement. The status of every requirement is the
status of its section in sections.csv: the audit was made per section, and
the matrix says so (column `granularite`). With --check, fails if the
written matrix differs from the one built.
"""

import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITEM = re.compile(r"^\s*(?:[-*]|\d+\.)\s+(.*)")
SECTION = re.compile(r"^## (\d+)\.\s*(.*)")
STATUSES = [
    "MISSING", "PLACEHOLDER", "PARTIAL", "IMPLEMENTED", "TESTED", "VALIDATED",
    "EXPERIMENTAL", "DATA_REQUIRED", "BLOCKED", "NOT_APPLICABLE", "METHOD",
]


def sections():
    with open(HERE / "sections.csv", encoding="utf-8", newline="") as f:
        rows = {int(r["section"]): r for r in csv.DictReader(f, delimiter=";")}
    for r in rows.values():
        if r["statut"] not in STATUSES:
            raise SystemExit(f"section {r['section']}: statut inconnu {r['statut']}")
    return rows


def requirements(spec, rows):
    out, cur, items = [], None, []

    def flush():
        if cur is None:
            return
        n, title = cur
        texts = items or [title]
        for i, t in enumerate(texts, 1):
            r = rows[n]
            out.append({
                "id": f"AL-{n:02d}-{i:03d}",
                "section": n,
                "titre_section": title,
                "exigence": t[:160],
                "granularite": "section" if items else "section (sans sous-item)",
                "statut": r["statut"],
                "confiance": r["confiance"],
                "depots": r["depots"],
                "preuve": r["preuve"],
                "ecart": r["ecart"],
            })

    for line in spec.splitlines():
        m = SECTION.match(line)
        if m:
            flush()
            cur, items = (int(m.group(1)), m.group(2).strip()), []
            continue
        m = ITEM.match(line)
        if cur is not None and m:
            items.append(m.group(1).strip())
    flush()
    return out


def render(reqs):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(reqs[0]), delimiter=";", lineterminator="\n")
    w.writeheader()
    w.writerows(reqs)
    return buf.getvalue()


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    spec = Path(sys.argv[1]).read_text(encoding="utf-8")
    rows = sections()
    reqs = requirements(spec, rows)
    missing = {r["section"] for r in reqs} ^ set(rows)
    if missing:
        raise SystemExit(f"sections sans statut ou absentes de la spécification : {sorted(missing)}")
    text = render(reqs)
    target = HERE / "requirements-matrix.csv"
    if "--check" in sys.argv:
        if target.read_text(encoding="utf-8") != text:
            raise SystemExit("requirements-matrix.csv n'est pas à jour")
    else:
        target.write_text(text, encoding="utf-8", newline="\n")

    applicable = [r for r in reqs if r["statut"] not in ("METHOD", "NOT_APPLICABLE")]
    by = Counter(r["statut"] for r in applicable)
    n = len(applicable)
    done = lambda *s: sum(by[x] for x in s)
    print(f"exigences atomiques : {len(reqs)}, applicables : {n}, méthode : {len(reqs) - n}")
    for s in STATUSES:
        if by[s]:
            print(f"  {s:<14} {by[s]:>5}  {by[s] / n:6.1%}")
    print(f"taux d'implémentation (IMPLEMENTED, TESTED, VALIDATED, EXPERIMENTAL) : {done('IMPLEMENTED', 'TESTED', 'VALIDATED', 'EXPERIMENTAL') / n:.1%}")
    print(f"taux de test (TESTED, VALIDATED) : {done('TESTED', 'VALIDATED') / n:.1%}")
    print(f"taux de validation (VALIDATED) : {done('VALIDATED') / n:.1%}")


if __name__ == "__main__":
    main()
