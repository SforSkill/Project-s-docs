#!/usr/bin/env python3
"""Build the Master Feature Registry and the phase-2 backlog.

    python audit/tools/build_registry.py          # writes the audit/ files
    python audit/tools/build_registry.py --check  # fails if they are stale

Inputs (all versioned):
- audit/tools/registry_data.py : inventory A–Z (status and evidence per line),
  spec section statuses, facts F1–F9;
- audit/tools/backlog_data.py  : cross-cutting phase-2 tasks;
- audit/sources/{MP,UA,VU}.csv : atomic requirements of three specifications
  (extract_spec.py);
- docs/audit/requirements-matrix.csv : atomic requirements of specification
  n° 2 (audit of 4/12);
- audit/sources/metrics-catalog.json : metric catalog of Project-s-analytics.

Outputs: MASTER_FEATURE_REGISTRY.{json,csv,md}, IMPLEMENTATION_BACKLOG.json,
AUDIT_SUMMARY.md (from tools/summary_template.txt). Nothing here guesses a
status: every status comes from registry_data.py.
"""
import csv
import io
import json
import sys
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent
ROOT = AUDIT.parent
sys.path.insert(0, str(HERE))

import backlog_data  # noqa: E402
import registry_data as R  # noqa: E402

AUDIT_DATE = "2026-12-07"
IMPL = {"0": "none", "1": "partial", "2": "complete"}
INTEG = {"0": "none", "1": "partial", "2": "end_to_end"}
TEST = {"0": "none", "1": "unit", "2": "integration_e2e"}
DEPLOY = {"0": "none", "R": "released", "F": "frontend_without_data", "P": "production"}
VALID = {"0": "none", "1": "real_run_bots", "2": "humans_production"}
SPEC_NAMES = {
    "INV": "Inventaire de l'audit du 07/12/2026 (domaines A–Z)",
    "MP": "MASTER PLAN — Website, Analytics, Replay & Competitive Ecosystem (04/12/2026)",
    "UA": "ULTIMATE ANALYTICS ENGINE, Statistical Intelligence & Personal Hub (04/12/2026)",
    "VU": "Visual Upgrade, Asset Integration, Animations & Competitive Maps (30/11/2026)",
    "AL": "ADVANCED INTELLIGENCE, REPLAY & SMART LINEUP ENGINE (cahier n° 2, matrice docs/audit)",
    "MET": "Catalogue de métriques de Project-s-analytics (catalogue v1, analyse v3)",
}
# Status → default independent levels for requirements known only by section.
LEVELS_OF = {
    "ABSENT": "00000", "PLACEHOLDER": "10000", "PARTIAL": "11000", "CODE_ONLY": "20000",
    "BACKEND_READY": "21000", "API_READY": "21000", "FRONTEND_READY": "211F0", "INTEGRATED": "22100",
    "TESTED": "22100", "DEPLOYED": "221R1", "PRODUCTION_VALIDATED": "222P2", "EXPERIMENTAL": "21100",
    "DATA_REQUIRED": "21100", "BLOCKED": "00000", "NOT_APPLICABLE": "00000",
}
DONE = {"DEPLOYED", "PRODUCTION_VALIDATED", "NOT_APPLICABLE"}


def levels(code: str) -> dict:
    i, g, t, d, v = code
    return {"implementation": IMPL[i], "integration": INTEG[g], "tests": TEST[t],
            "deployment": DEPLOY[d], "validation": VALID[v]}


def acceptance(status: str, feature: str, gap: str) -> str:
    base = {
        "ABSENT": f"« {feature} » existe dans le dépôt responsable, est testé et atteignable par un joueur",
        "PLACEHOLDER": f"le comportement factice de « {feature} » est remplacé par un calcul réel testé",
        "PARTIAL": f"« {feature} » couvre toute l'exigence source, tests compris",
        "CODE_ONLY": f"« {feature} » est appelé par un service ou une interface et testé de bout en bout",
        "BACKEND_READY": "exposé par l'API puis par le front, avec tests",
        "API_READY": "affiché dans le front et atteignable depuis la navigation",
        "FRONTEND_READY": "alimenté par des données réelles en production (pas le mode démo)",
        "INTEGRATED": "testé automatiquement puis déployé",
        "TESTED": "publié ou déployé, et observé en production",
        "DEPLOYED": "observé avec des joueurs humains en production",
        "EXPERIMENTAL": "seuils ou modèle calibrés sur des données humaines, avec mesure d'erreur publiée",
        "DATA_REQUIRED": "jeu de données humain suffisant collecté, puis calcul validé dessus",
        "BLOCKED": "dépendance levée (voir dépendances), puis critères du statut suivant",
        "PRODUCTION_VALIDATED": "—", "NOT_APPLICABLE": "—",
    }[status]
    return base + (f" ; corriger : {gap}" if gap and gap != "—" else "")


def expected_evidence(status: str) -> str:
    return {
        "ABSENT": "PR fusionnée, tests CI verts, capture ou commande montrant la fonctionnalité",
        "PARTIAL": "PR fusionnée, tests couvrant le cas manquant",
        "CODE_ONLY": "test d'intégration et route / commande qui l'appelle",
        "FRONTEND_READY": "production montrant une valeur issue d'un match réel (URL + capture)",
        "TESTED": "commit déployé (job deploy ou release) et vérification en production",
        "EXPERIMENTAL": "rapport de calibration (données, erreur, intervalle)",
        "DATA_REQUIRED": "jeu de données décrit (taille, provenance) et résultats",
        "BLOCKED": "dépendance livrée",
    }.get(status, "commit, CI et vérification en production")


def inventory() -> list:
    rows = []
    for code, (name, dcx, dprio, deps, text) in R.DOMAINS.items():
        n = 0
        for line in text.strip("\n").split("\n"):
            if not line.strip():
                continue
            f = [x.strip() for x in line.split("|")]
            f += [""] * (8 - len(f))
            feature, status, lv, repos, evidence, gap, cx, prio = f[:8]
            assert status in R.STATUSES, (code, feature, status)
            assert len(lv) == 5 and lv[3] in DEPLOY, (code, feature, lv)
            n += 1
            gap = gap or "—"
            rows.append(OrderedDict(
                id=f"{code}-{n:03d}", kind="feature", source="INV", domain=code, domain_name=name,
                subdomain=name, feature=feature,
                source_requirement=f"Inventaire §4.{code} : {feature}",
                priority=prio or (dprio if status not in DONE else "P3"),
                repos=[r for r in repos.split(",") if r and r != "—"],
                files=evidence, routes="", endpoints="", depends_on_domains=deps,
                status=status, levels=lv, **levels(lv),
                evidence=evidence, facts=[k for k in R.FACTS if k in evidence or k in gap],
                limitations=gap, fix_needed=("—" if status in DONE and gap == "—" else gap if gap != "—" else acceptance(status, feature, "")),
                complexity=cx or dcx, risks=risk_of(status, gap),
                acceptance=acceptance(status, feature, gap),
                granularity="requirement", verified_on=AUDIT_DATE,
            ))
    return rows


def risk_of(status: str, gap: str) -> str:
    if "F1" in gap:
        return "joueurs incapables de rejoindre le serveur officiel"
    if "F3" in gap:
        return "fonctionnalité visible mais vide pour un vrai joueur"
    if status == "EXPERIMENTAL":
        return "valeur affichée non calibrée, interprétée comme certaine"
    if status in ("ABSENT", "BLOCKED"):
        return "promesse du cahier non tenue"
    if status == "DATA_REQUIRED":
        return "validation impossible sans joueurs humains"
    return "—"


def spec_rows() -> list:
    rows = []
    for code in ("MP", "UA", "VU"):
        table = R.SPEC_SECTIONS[code]
        with open(AUDIT / "sources" / f"{code}.csv", encoding="utf-8") as fh:
            for r in csv.DictReader(fh, delimiter=";"):
                dom, status, note = table.get(r["section"], ("Z", "NOT_APPLICABLE", "consigne ou section non fonctionnelle"))
                lv = LEVELS_OF[status]
                rows.append(OrderedDict(
                    id=r["id"], kind="spec_requirement", source=code, domain=dom,
                    domain_name=R.DOMAINS[dom][0], subdomain=f"§{r['section']} {r['section_title']}",
                    feature=r["requirement"][:160], source_requirement=r["requirement"],
                    priority="—", repos=[], files="", routes="", endpoints="", depends_on_domains=[],
                    status=status, levels=lv, **levels(lv), evidence=note,
                    facts=[k for k in R.FACTS if k in note], limitations="statut hérité de la section",
                    fix_needed="voir l'entrée d'inventaire du domaine", complexity="—", risks="—",
                    acceptance="critères de l'entrée d'inventaire correspondante", granularity="section",
                    verified_on=AUDIT_DATE,
                ))
    with open(ROOT / "docs" / "audit" / "requirements-matrix.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            old = r["statut"]
            status = R.SPEC2_STATUS_MAP[old]
            note = r["preuve"]
            if r["section"] in R.SPEC2_UPDATES:
                status, note = R.SPEC2_UPDATES[r["section"]]
            lv = LEVELS_OF[status]
            rows.append(OrderedDict(
                id=r["id"], kind="spec_requirement", source="AL", domain=spec2_domain(int(r["section"])),
                domain_name=R.DOMAINS[spec2_domain(int(r["section"]))][0],
                subdomain=f"§{r['section']} {r['titre_section']}", feature=r["exigence"][:160],
                source_requirement=r["exigence"], priority="—",
                repos=[x for x in r["depots"].split(", ") if x and x != "-"], files="", routes="", endpoints="",
                depends_on_domains=[], status=status, levels=lv, **levels(lv), evidence=note,
                facts=[k for k in R.FACTS if k in note],
                limitations=(r["ecart"] if r["ecart"] != "-" else "—") + " (statut hérité de la section, audit du 04/12 revu le 07/12)",
                fix_needed="voir l'entrée d'inventaire du domaine", complexity="—", risks="—",
                acceptance="critères de l'entrée d'inventaire correspondante", granularity="section",
                verified_on=AUDIT_DATE,
            ))
    return rows


def spec2_domain(s: int) -> str:
    for hi, d in ((6, "I"), (9, "L"), (18, "M"), (22, "K"), (25, "E"), (27, "X"), (36, "P"), (43, "Q"),
                  (47, "R"), (52, "S"), (60, "T"), (66, "U"), (72, "N"), (75, "P"), (200, "Z")):
        if s <= hi:
            return d
    return "Z"


def metric_rows() -> list:
    cat = json.loads((AUDIT / "sources" / "metrics-catalog.json").read_text(encoding="utf-8"))
    st = {"tested": ("TESTED", "221F1"), "experimental": ("EXPERIMENTAL", "211F1"), "planned": ("ABSENT", "10000"),
          "needs_data": ("DATA_REQUIRED", "21000")}
    rows = []
    for i, m in enumerate(cat["metrics"], 1):
        status, lv = st[m["status"]]
        rows.append(OrderedDict(
            id=f"MET-{i:03d}", kind="metric", source="MET", domain="D", domain_name=R.DOMAINS["D"][0],
            subdomain=f"{m['category']}/{m['subcategory']}", feature=f"{m['id']} — {m['name']['fr']}",
            source_requirement=m["description"]["fr"] if m.get("description") else m["name"]["fr"],
            priority="—", repos=["analytics", "website"], files="Project-s-analytics crates/ps-analytics/src/registry.rs",
            routes="/{locale}/app/hub, /{locale}/app/matches/{id}", endpoints="POST /{locale}/app/hub/query",
            depends_on_domains=["H"], status=status, levels=lv, **levels(lv),
            evidence=f"formule : {m.get('formula') or '—'} ; classe {m['class']} ; tests : {', '.join(m.get('tests', [])) or '—'}",
            facts=["F9"] + (["F3"] if status != "ABSENT" else []),
            limitations=("bloquée par : " + ", ".join(m.get("blocked_by", [])) if m.get("blocked_by") else "—"),
            fix_needed="calculer et tester" if status == "ABSENT" else "alimenter avec des matchs réels (F3)",
            complexity="M", risks="—", acceptance=acceptance(status, m["id"], ""), granularity="metric",
            verified_on=AUDIT_DATE,
        ))
    return rows


def counts(rows: list) -> dict:
    app = [r for r in rows if r["status"] != "NOT_APPLICABLE"]
    c = Counter()
    for r in app:
        i, g, t, d, v = r["levels"]
        c["applicable"] += 1
        c["implemented"] += i == "2"
        c["integrated"] += g == "2"
        c["tested"] += t != "0"
        c["deployed"] += d in "RP"
        c["frontend_without_data"] += d == "F"
        c["validated"] += v == "2" or r["status"] == "PRODUCTION_VALIDATED"
        c["missing"] += r["status"] == "ABSENT"
        c["data_required"] += r["status"] == "DATA_REQUIRED"
        c["blocked"] += r["status"] == "BLOCKED"
        c["code_only"] += i != "0" and g == "0" and d == "0"
        c["built_not_deployed"] += i == "2" and t != "0" and d == "0"
        c["player_accessible"] += d == "P" or (d == "R" and bool(set(r["repos"]) & {"client", "sim", "content", "engine", "server"}))
    c["not_applicable"] = len(rows) - len(app)
    return dict(c)


def pct(a: int, b: int) -> str:
    return f"{100 * a / b:.1f} %".replace(".", ",") if b else "—"


def domain_table(rows: list) -> str:
    out = ["| Domaine | Exigences | Implémentées | Intégrées | Testées | Déployées | Validées | Manquantes |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    tot = Counter()
    for code, (name, *_rest) in R.DOMAINS.items():
        c = counts([r for r in rows if r["domain"] == code])
        out.append(f"| {code} — {name} | {c.get('applicable', 0)} | {c.get('implemented', 0)} | {c.get('integrated', 0)} | "
                   f"{c.get('tested', 0)} | {c.get('deployed', 0)} | {c.get('validated', 0)} | {c.get('missing', 0)} |")
        tot.update(c)
    out.append(f"| **Total** | **{tot['applicable']}** | **{tot['implemented']}** | **{tot['integrated']}** | "
               f"**{tot['tested']}** | **{tot['deployed']}** | **{tot['validated']}** | **{tot['missing']}** |")
    return "\n".join(out)


def rates(c: dict) -> str:
    a = c["applicable"]
    return "\n".join([
        "| Taux | Valeur | Calcul |", "|---|---:|---|",
        f"| Implémentation | {pct(c['implemented'], a)} | {c['implemented']} / {a} (implémentation complète) |",
        f"| Intégration | {pct(c['integrated'], a)} | {c['integrated']} / {a} (intégration de bout en bout) |",
        f"| Test | {pct(c['tested'], a)} | {c['tested']} / {a} (au moins un test automatique) |",
        f"| Déploiement | {pct(c['deployed'], a)} | {c['deployed']} / {a} (release publiée ou production avec données) |",
        f"| Validation | {pct(c['validated'], a)} | {c['validated']} / {a} (humains ou production) |",
    ])


def status_table(rows: list) -> str:
    c = Counter(r["status"] for r in rows)
    out = ["| Statut | Exigences |", "|---|---:|"]
    out += [f"| {s} | {c[s]} |" for s in R.STATUSES if c[s]]
    return "\n".join(out)


def to_csv(rows: list) -> str:
    cols = ["id", "kind", "source", "domain", "domain_name", "subdomain", "feature", "source_requirement",
            "priority", "repos", "files", "routes", "endpoints", "depends_on_domains", "status", "levels",
            "implementation", "integration", "tests", "deployment", "validation", "evidence", "facts",
            "limitations", "fix_needed", "complexity", "risks", "acceptance", "granularity", "verified_on"]
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";", lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow([",".join(r[k]) if isinstance(r[k], list) else r[k] for k in cols])
    return buf.getvalue()


def registry_md(inv: list, spec: list, met: list) -> str:
    out = [
        "# Master Feature Registry (07/12/2026)", "",
        "Fichier généré par `python audit/tools/build_registry.py` : ne pas éditer à la main. "
        "Statuts et preuves : `audit/tools/registry_data.py`. Synthèse : [AUDIT_SUMMARY.md](AUDIT_SUMMARY.md).", "",
        "## Lecture", "",
        "- **Statut principal** : un des 15 statuts imposés. Il dit l'étape la plus haute atteinte *honnêtement* : "
        "une fonctionnalité `DEPLOYED` n'est pas pour autant correcte, une fonctionnalité `TESTED` n'est pas déployée.",
        "- **Niveaux indépendants** (colonne `IGTDV`) : implémentation (0 aucune, 1 partielle, 2 complète), intégration "
        "(0, 1, 2 de bout en bout), tests (0, 1 unitaires, 2 intégration/e2e/fidélité), déploiement (0, R release publiée, "
        "F front en production **sans données réelles**, P production avec données), validation (0, 1 exécution réelle "
        "avec bots, 2 humains ou production).",
        "- **Granularité** : `requirement` (inventaire, vérifié ligne par ligne), `metric` (une ligne du catalogue), "
        "`section` (exigence atomique d'un cahier qui hérite du statut de sa section ; à affiner en phase 2).",
        "- **Faits F1–F9** : constats cités par beaucoup de lignes.", "",
        "| Fait | Constat |", "|---|---|",
    ]
    out += [f"| {k} | {v} |" for k, v in R.FACTS.items()]
    out += ["", "## Sources", "", "| Préfixe | Source | Exigences |", "|---|---|---:|"]
    src = Counter(r["source"] for r in inv + spec + met)
    out += [f"| {k} | {SPEC_NAMES[k]} | {src[k]} |" for k in SPEC_NAMES]
    out += ["", "Cahiers introuvables sur les machines et dépôts accessibles : « Ultimate Post-Implementation Audit, "
            "Validation & Completion », « Master Feature Registry » (cahier), spécifications d'origine du moteur, du "
            "gameplay, du gunplay et du matchmaking. Le cahier n° 2 n'est pas sur ce poste : ses 1 233 exigences "
            "viennent de `docs/audit/requirements-matrix.csv`.", "",
            "## Inventaire par domaine (statuts vérifiés ligne par ligne)", "",
            domain_table(inv), "", status_table(inv), ""]
    for code, (name, *_rest) in R.DOMAINS.items():
        out += [f"### {code} — {name}", "", "| Id | Fonctionnalité | Statut | IGTDV | Dépôts | Preuve | Écart | Prio |",
                "|---|---|---|---|---|---|---|---|"]
        for r in inv:
            if r["domain"] == code:
                out.append(f"| {r['id']} | {r['feature']} | {r['status']} | `{r['levels']}` | {', '.join(r['repos']) or '—'} | "
                           f"{r['evidence']} | {r['limitations']} | {r['priority']} |")
        out.append("")
    out += ["## Métriques (catalogue de Project-s-analytics)", "", status_table(met), "",
            "Liste complète : `MASTER_FEATURE_REGISTRY.csv` (kind = metric).", "",
            "## Exigences atomiques des cahiers (granularité section)", "", status_table(spec), "",
            "Liste complète : `MASTER_FEATURE_REGISTRY.csv` (kind = spec_requirement).", ""]
    return "\n".join(out)


def previous_ids() -> dict:
    """registry_id -> BL id of the committed backlog. Ids are stable: a task
    keeps its id while its line changes status, and an id is never reused."""
    p = AUDIT / "IMPLEMENTATION_BACKLOG.json"
    if not p.exists():
        return {}
    old = json.loads(p.read_text(encoding="utf-8"))["tasks"]
    return {t["registry_id"]: t["id"] for t in old if t["id"].startswith("BL-")}


def backlog(inv: list) -> list:
    tasks = list(backlog_data.TASKS)
    by_domain = {}
    for t in tasks:
        for d in t.get("unblocks_domains", []):
            by_domain.setdefault(d, []).append(t["id"])
    ids = previous_ids()
    n = max((int(v[3:]) for v in ids.values()), default=0)
    for r in inv:
        done = r["status"] in DONE and r["limitations"] == "—"
        if done and r["id"] not in ids:
            continue
        if r["id"] in ids:
            task_id = ids[r["id"]]
        else:
            n += 1
            task_id = f"BL-{n:03d}"
        i, g, t, d, v = r["levels"]
        kinds = []
        kinds.append({"ABSENT": "absent", "PLACEHOLDER": "fake", "PARTIAL": "partial", "CODE_ONLY": "badly_integrated",
                      "FRONTEND_READY": "not_deployed_with_data", "TESTED": "not_deployed", "EXPERIMENTAL": "algorithm_calibration",
                      "DATA_REQUIRED": "data_missing", "BLOCKED": "blocked", "INTEGRATED": "not_deployed",
                      "DEPLOYED": "deployed_with_gap"}.get(r["status"], "other"))
        if i != "0" and t == "0":
            kinds.append("tests_missing")
        if "sécurité" in r["limitations"].lower() or "MITM" in r["limitations"]:
            kinds.append("security")
        deps = sorted(set(sum((by_domain.get(x, []) for x in [r["domain"]] + r["depends_on_domains"]), [])))
        deps += [f"FACT:{f}" for f in r["facts"]]
        tasks.append(OrderedDict(
            id=task_id, registry_id=r["id"], domain=r["domain"], title=f"{r['feature']} : {r['status']} → suivant",
            state="closed" if done else "open",
            types=kinds, priority=r["priority"], complexity=r["complexity"], repos=r["repos"],
            current_status=r["status"], current_levels=r["levels"], problem=r["limitations"],
            evidence_now=r["evidence"], depends_on=deps, acceptance=r["acceptance"],
            expected_evidence=expected_evidence(r["status"]),
        ))
    return tasks


def compact_json(head: dict, key: str, rows: list) -> str:
    """Valid JSON with one row per line: small, and diffs stay readable."""
    body = json.dumps(head, ensure_ascii=False, indent=1)[:-2]
    lines = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows)
    return f'{body},\n "{key}": [\n{lines}\n ]\n}}\n'


def describe(r: dict) -> str:
    for text in (r["limitations"], r["evidence"]):
        if text and text != "—":
            return text
    return "aucun code trouvé dans les 15 dépôts"


def gaps_md(inv: list) -> str:
    groups = [
        ("Absent", lambda r: r["status"] == "ABSENT"),
        ("Bloqué", lambda r: r["status"] == "BLOCKED"),
        ("Partiel ou code seul", lambda r: r["status"] in ("PARTIAL", "CODE_ONLY", "PLACEHOLDER")),
        ("En production sans données réelles", lambda r: r["levels"][3] == "F"),
        ("Non calibré ou en attente de données humaines", lambda r: r["status"] in ("EXPERIMENTAL", "DATA_REQUIRED")),
        ("Implémenté sans aucun test", lambda r: r["levels"][0] != "0" and r["levels"][2] == "0"),
    ]
    out = ["# Écarts d'implémentation (07/12/2026)", "",
           "Fichier généré par `build_registry.py` depuis le registre. Une ligne peut apparaître dans plusieurs groupes. "
           "Chaque ligne a sa tâche dans `IMPLEMENTATION_BACKLOG.json` (champ `registry_id`).", ""]
    for code, (name, *_rest) in R.DOMAINS.items():
        rows = [r for r in inv if r["domain"] == code]
        out += [f"## {code} — {name}", ""]
        any_line = False
        for title, pred in groups:
            sel = [r for r in rows if pred(r)]
            if not sel:
                continue
            any_line = True
            out.append(f"**{title}** ({len(sel)})")
            out.append("")
            out += [f"- `{r['id']}` {r['feature']} — {describe(r)}" for r in sel]
            out.append("")
        if not any_line:
            out += ["Aucun écart d'implémentation relevé.", ""]
    return "\n".join(out)


def render() -> dict:
    inv, spec, met = inventory(), spec_rows(), metric_rows()
    allrows = inv + spec + met
    ids = [r["id"] for r in allrows]
    dup = [k for k, v in Counter(ids).items() if v > 1]
    assert not dup, dup
    ci, cs, cm = counts(inv), counts(spec), counts(met)
    bl = backlog(inv)
    summary = (HERE / "summary_template.txt").read_text(encoding="utf-8")
    p0 = [t for t in bl if t.get("priority") == "P0"]
    repl = {
        "{{DOMAIN_TABLE}}": domain_table(inv), "{{RATES_INV}}": rates(ci), "{{RATES_SPEC}}": rates(cs),
        "{{STATUS_INV}}": status_table(inv), "{{STATUS_SPEC}}": status_table(spec), "{{STATUS_MET}}": status_table(met),
        "{{N_INV}}": str(len(inv)), "{{N_SPEC}}": str(len(spec)), "{{N_MET}}": str(len(met)),
        "{{N_MET_COMPUTED}}": str(sum(1 for r in met if r["status"] in ("TESTED", "EXPERIMENTAL"))),
        "{{N_ACCESSIBLE}}": str(ci["player_accessible"]), "{{N_CODE_ONLY}}": str(ci["code_only"]),
        "{{N_BUILT_NOT_DEPLOYED}}": str(ci["built_not_deployed"]), "{{N_FRONT_NO_DATA}}": str(ci["frontend_without_data"]),
        "{{N_MISSING}}": str(ci["missing"]), "{{N_DATA}}": str(ci["data_required"]), "{{N_BLOCKED}}": str(ci["blocked"]),
        "{{N_P0}}": str(len(p0)), "{{N_TASKS}}": str(len(bl)), "{{N_DUP}}": str(backlog_data.DUPLICATES),
        "{{P0_LIST}}": "\n".join(f"| {t['id']} | {t['title']} | {', '.join(t['repos'])} |" for t in p0),
    }
    for k, v in repl.items():
        summary = summary.replace(k, v)
    assert "{{" not in summary, "placeholder left in summary"
    return {
        "MASTER_FEATURE_REGISTRY.json": compact_json({
            "audit_date": AUDIT_DATE, "statuses": R.STATUSES, "facts": R.FACTS, "sources": SPEC_NAMES,
            "counts": {"inventory": ci, "spec_requirements": cs, "metrics": cm}}, "requirements", allrows),
        "MASTER_FEATURE_REGISTRY.csv": to_csv(allrows),
        "MASTER_FEATURE_REGISTRY.md": registry_md(inv, spec, met),
        "IMPLEMENTATION_BACKLOG.json": json.dumps({"audit_date": AUDIT_DATE, "tasks": bl}, ensure_ascii=False, indent=1) + "\n",
        "AUDIT_SUMMARY.md": summary,
        "IMPLEMENTATION_GAPS.md": gaps_md(inv),
    }


def main() -> None:
    check = "--check" in sys.argv
    stale = []
    for name, text in render().items():
        p = AUDIT / name
        if check:
            if not p.exists() or p.read_bytes() != text.encode("utf-8"):
                stale.append(name)
        else:
            p.write_text(text, encoding="utf-8", newline="\n")  # LF on Windows too
    if stale:
        sys.exit("fichiers périmés : " + ", ".join(stale) + " (relancer build_registry.py)")


if __name__ == "__main__":
    main()
