#!/usr/bin/env python3
"""Suivi des performances CI des dépôts SforSkill (docs/ci-performance.md).

    python tools/ci_metrics.py                     # tous les dépôts Rust, 14 + 28 jours
    python tools/ci_metrics.py --repos Project-s --recent-days 7 --json out.json

Lit l'API GitHub Actions (jetons : GITHUB_TOKEN ou GH_TOKEN, lecture seule ; les
dépôts publics se lisent aussi sans jeton, avec une limite de débit plus basse).
Écrit un rapport Markdown sur la sortie standard (et dans $GITHUB_STEP_SUMMARY
s'il existe) :

- durée médiane / p90 de chaque workflow et de chaque job, par événement ;
- durée des étapes les plus lentes de chaque job (chemin critique) ;
- taux d'échec, temps d'attente des runners, minutes consommées ;
- taille et nombre des caches Actions de chaque dépôt (limite : 10 Gio) ;
- régressions : médiane récente comparée à la médiane de référence, signalée
  seulement si elle dépasse à la fois +25 % et +60 s, avec au moins 3 exécutions
  de chaque côté (les runners GitHub varient de ±10–15 % et un cache froid isolé
  ne doit pas déclencher d'alerte : la médiane l'absorbe).

Code de sortie 0 même en cas de régression : c'est un rapport, pas une barrière.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import statistics
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict

ORG = "SforSkill"
REPOS = [
    "Project-s",
    "Project-s-engine",
    "Project-s-simulation",
    "Project-s-netcode",
    "Project-s-protocol",
    "Project-s-server",
    "Project-s-content",
    "Project-s-docs",
]
REL_THRESHOLD = 0.25
ABS_THRESHOLD_S = 60
MIN_RUNS = 3


def api(path: str):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    req = urllib.request.Request(f"https://api.github.com/{path}")
    req.add_header("Accept", "application/vnd.github+json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 500, 502, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise


def ts(s: str | None):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def secs(a, b):
    return (ts(b) - ts(a)).total_seconds() if a and b else None


def collect(repo: str, since: dt.datetime):
    runs, page = [], 1
    while True:
        d = api(f"repos/{ORG}/{repo}/actions/runs?per_page=100&page={page}&status=completed&created=>={since.date().isoformat()}")
        batch = d.get("workflow_runs", [])
        runs += batch
        if len(batch) < 100:
            break
        page += 1
    out = []
    for run in runs:
        if run["event"] == "dynamic":  # Dependabot, hors CI du projet
            continue
        jobs = api(f"repos/{ORG}/{repo}/actions/runs/{run['id']}/jobs?per_page=100").get("jobs", [])
        out.append(
            {
                "workflow": run["name"],
                "event": run["event"],
                "conclusion": run["conclusion"],
                "created": run["created_at"],
                "wall": secs(run["run_started_at"], run["updated_at"]),
                "jobs": [
                    {
                        "name": j["name"],
                        "conclusion": j["conclusion"],
                        "queue": secs(j["created_at"], j["started_at"]),
                        "duration": secs(j["started_at"], j["completed_at"]),
                        "windows": any("windows" in (lbl or "") for lbl in j.get("labels", [])),
                        "steps": [(s["name"], secs(s.get("started_at"), s.get("completed_at"))) for s in j.get("steps", []) if s.get("conclusion") == "success"],
                    }
                    for j in jobs
                    if j.get("started_at") and j.get("completed_at")
                ],
            }
        )
    caches = api(f"repos/{ORG}/{repo}/actions/cache/usage")
    return out, caches


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def p90(xs):
    xs = sorted(x for x in xs if x is not None)
    return xs[min(len(xs) - 1, int(0.9 * len(xs)))] if xs else None


def fmt(x):
    return "—" if x is None else f"{x:.0f}"


def report(data, recent_since: dt.datetime):
    lines, regressions = [], []
    total_minutes = 0.0
    lines.append(f"# Performances CI — {dt.date.today().isoformat()}\n")
    for repo, (runs, caches) in data.items():
        size = caches.get("active_caches_size_in_bytes", 0) / 2**30
        lines.append(f"\n## {repo}\n")
        lines.append(f"Caches Actions : {caches.get('active_caches_count', 0)} entrées, {size:.2f} Gio sur 10 Gio" + (" — **au-delà de la limite : évictions**" if size > 10 else ""))
        lines.append("")
        lines.append("| workflow / événement | n | échecs | médiane (s) | p90 (s) | réf. médiane (s) | écart |")
        lines.append("|---|---|---|---|---|---|---|")
        groups = defaultdict(list)
        for r in runs:
            groups[(r["workflow"], r["event"])].append(r)
            for j in r["jobs"]:
                # Minutes facturables : arrondi à la minute par job, Windows ×2 (dépôts privés).
                total_minutes += max(1, -(-(j["duration"] or 0) // 60)) * (2 if j["windows"] else 1)
        for (wf, ev), rs in sorted(groups.items()):
            ok = [r for r in rs if r["conclusion"] == "success"]
            fails = sum(r["conclusion"] == "failure" for r in rs)
            recent = [r["wall"] for r in ok if ts(r["created"]) >= recent_since]
            ref = [r["wall"] for r in ok if ts(r["created"]) < recent_since]
            m, mr = med(recent), med(ref)
            delta = ""
            if m is not None and mr:
                delta = f"{(m - mr) / mr:+.0%}"
                if len(recent) >= MIN_RUNS and len(ref) >= MIN_RUNS and m - mr > ABS_THRESHOLD_S and (m - mr) / mr > REL_THRESHOLD:
                    regressions.append(f"{repo} / {wf} / {ev} : {mr:.0f} s → {m:.0f} s ({delta})")
                    delta = f"**{delta} ⚠**"
            lines.append(f"| {wf} / {ev} | {len(rs)} | {fails} | {fmt(m)} | {fmt(p90(recent))} | {fmt(mr)} | {delta} |")
        # Détail des jobs du workflow CI (le plus fréquent), fenêtre récente.
        jobs = defaultdict(list)
        for r in runs:
            if r["conclusion"] == "success" and ts(r["created"]) >= recent_since:
                for j in r["jobs"]:
                    if j["conclusion"] == "success":
                        jobs[(r["workflow"], j["name"])].append(j)
        if jobs:
            lines.append("")
            lines.append("| job | n | attente méd. (s) | durée méd. (s) | p90 (s) | étapes les plus lentes (médiane, s) |")
            lines.append("|---|---|---|---|---|---|")
            for (wf, jn), js in sorted(jobs.items()):
                steps = defaultdict(list)
                for j in js:
                    for name, d in j["steps"]:
                        steps[name].append(d)
                top = sorted(((med(v) or 0, k) for k, v in steps.items()), reverse=True)[:3]
                top_s = ", ".join(f"{k[:40]} {v:.0f}" for v, k in top if v >= 3)
                lines.append(f"| {wf} / {jn} | {len(js)} | {fmt(med([j['queue'] for j in js]))} | {fmt(med([j['duration'] for j in js]))} | {fmt(p90([j['duration'] for j in js]))} | {top_s} |")
    lines.append(f"\nMinutes de runner (équivalent facturable, toute la période) : {total_minutes:.0f}")
    lines.append("\n## Régressions\n")
    lines += [f"- {r}" for r in regressions] or ["Aucune régression significative (seuils : +25 % et +60 s, ≥ 3 exécutions)."]
    return "\n".join(lines) + "\n", regressions


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repos", nargs="*", default=REPOS)
    ap.add_argument("--recent-days", type=int, default=14)
    ap.add_argument("--reference-days", type=int, default=28, help="fenêtre de référence, avant la fenêtre récente")
    ap.add_argument("--json", help="écrit aussi les données brutes")
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    recent_since = now - dt.timedelta(days=a.recent_days)
    since = recent_since - dt.timedelta(days=a.reference_days)
    data = {r: collect(r, since) for r in a.repos}
    text, _ = report(data, recent_since)
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(data, f)


if __name__ == "__main__":
    sys.exit(main())
