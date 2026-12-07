"""Smoke test Core <-> serveur de jeu, en local (bibliothèque standard seule).

Parcours : démarrer ps-core et projet-s-server, enregistrer le serveur,
attendre son heartbeat (compatible), mettre 10 joueurs en file, refuser un
client obsolète, accepter le match, vérifier que le serveur reçoit
l'allocation, délivrer un ticket, lire les métriques.

    python tools/smoke_core_server.py --core <ps-core> --server <projet-s-server> \\
        --content <Project-s-content au tag> --content-version v0.6.1

Tout reste sur 127.0.0.1. Secrets et journal sont créés dans un dossier
temporaire, supprimé à la fin. Voir COMPATIBILITY_MATRIX.md, « Smoke test ».
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

CORE = "http://127.0.0.1:18090"
ADMIN_SRV = "http://127.0.0.1:18091"
SERVER_ID = "00000000-0000-0000-0000-0000000000aa"
ADMIN_STEAM = 76561197960000000


def call(method, url, token=None, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        req.add_header("content-type", "application/json")
    if token:
        req.add_header("authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            t = r.read().decode()
            return r.status, (json.loads(t) if t.strip().startswith(("{", "[")) else t)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
        return 0, str(e)


def wait(cond, what, timeout=30):
    end = time.time() + timeout
    while time.time() < end:
        v = cond()
        if v:
            return v
        time.sleep(0.5)
    raise RuntimeError(f"ÉCHEC : {what}")


def run(a, work, procs, logs):
    service_token = os.urandom(32).hex()
    admin_token = os.urandom(32).hex()
    gp = {"major": a.game_protocol, "minor": 0}

    core_cfg = os.path.join(work, "core.toml")
    with open(core_cfg, "w", encoding="utf-8") as f:
        f.write(f'''listen = "127.0.0.1:18090"
journal = "{os.path.join(work, "core.jsonl").replace(os.sep, "/")}"
key_id = "smoke"
service_token_sha256 = "{hashlib.sha256(service_token.encode()).hexdigest()}"
bootstrap_admins = [{ADMIN_STEAM}]
verification_uri = "http://localhost/link"
[game_protocol]
major = {a.game_protocol}
minor = 0
[compat]
game_protocol_major = {a.game_protocol}
content_version = "{a.content_version}"
min_server_build = "0.3.0"
[[modes]]
preset = "competitive_5v5"
maps = ["{a.map}"]
''')
    env = dict(os.environ, PS_CORE_TICKET_SEED=os.urandom(32).hex(), RUST_LOG="warn")
    logs.append(open(os.path.join(work, "core.log"), "w", encoding="utf-8"))
    procs.append(subprocess.Popen([a.core, "--config", core_cfg], env=env,
                                  stdout=logs[-1], stderr=subprocess.STDOUT))
    wait(lambda: call("GET", CORE + "/healthz")[0] == 200, "Core démarré")

    st, adm = call("POST", CORE + "/v1/service/login", service_token,
                   {"steam_id": ADMIN_STEAM, "name": "admin", "device": "smoke"})
    assert st == 200, (st, adm)
    admin = adm["access_token"]
    st, reg = call("POST", CORE + "/v1/admin/servers", admin,
                   {"server_id": SERVER_ID, "region": "eu-west", "address": "127.0.0.1:27999"})
    assert st == 200, (st, reg)
    secret_file = os.path.join(work, "core.secret")
    with open(secret_file, "w", encoding="utf-8") as f:
        f.write(reg["secret"])
    st, info = call("GET", CORE + "/v1/compat")
    key = info["ticket_key"]

    srv_cfg = os.path.join(work, "server.toml")
    with open(srv_cfg, "w", encoding="utf-8") as f:
        f.write(f'''name = "smoke"
bind = "127.0.0.1:27999"
admin_bind = "127.0.0.1:18091"
map = "{a.map}"
profile = "competitive"
bots = 0
fill_with_bots = false
[core]
server_id = "{SERVER_ID}"
public_keys = {{ {key["key_id"]} = "{key["public_key"]}" }}
url = "{CORE}"
secret_file = "{secret_file.replace(os.sep, "/")}"
content_version = "{a.content_version}"
''')
    senv = dict(os.environ, PROJET_S_ADMIN_TOKEN=admin_token, PS_CONTENT_DIR=a.content, RUST_LOG="info")
    logs.append(open(os.path.join(work, "server.log"), "w", encoding="utf-8"))
    procs.append(subprocess.Popen([a.server, "--config", srv_cfg], env=senv,
                                  stdout=logs[-1], stderr=subprocess.STDOUT))

    def server_healthy():
        st, s = call("GET", CORE + "/v1/admin/servers", admin)
        if st != 200:
            return None
        for x in s.get("servers", []):
            if x["record"]["server_id"] == SERVER_ID and x["health"].get("health") == "healthy":
                return x
        return None
    seen = wait(server_healthy, "heartbeat du serveur reçu, serveur compatible")
    print(f"1. heartbeat : build {seen['build']}, contenu {seen['content_version']}, compatible")

    players = []
    for i in range(10):
        st, t = call("POST", CORE + "/v1/service/login", service_token,
                     {"steam_id": 76561198000000100 + i, "name": f"p{i}", "device": "smoke"})
        assert st == 200, (st, t)
        players.append(t["access_token"])
    st, bad = call("POST", CORE + "/v1/queue", players[0],
                   {"mode": "competitive", "ping_ms": [["eu-west", 30]], "game_protocol": gp,
                    "content_version": "v0.0.0"})
    assert st == 409 and "INCOMPATIBLE_VERSION" in str(bad), (st, bad)
    print("2. client obsolète refusé : INCOMPATIBLE_VERSION")
    for tok in players:
        st, q = call("POST", CORE + "/v1/queue", tok,
                     {"mode": "competitive", "ping_ms": [["eu-west", 30]], "game_protocol": gp,
                      "content_version": a.content_version})
        assert st == 200, (st, q)

    def found():
        st, s = call("GET", CORE + "/v1/status", players[0])
        return s if st == 200 and s.get("status") == "match_found" else None
    mid = wait(found, "match proposé")["match_id"]
    for tok in players:
        st, r = call("POST", CORE + f"/v1/match/{mid}/accept", tok)
        assert st == 200, (st, r)
    print(f"3. match {mid} accepté par les 10 joueurs")

    def allocated():
        st, s = call("GET", ADMIN_SRV + "/status", admin_token)
        return s if st == 200 and isinstance(s, dict) and s.get("core_match") == mid else None
    s = wait(allocated, "allocation reçue par le serveur", timeout=20)
    print(f"4. le serveur héberge le match (carte {s['map']})")
    st, t = call("POST", CORE + "/v1/match/ticket", players[0])
    assert st == 200, (st, t)
    print("5. ticket délivré")
    st, m = call("GET", CORE + "/metrics")
    assert st == 200 and f'server_id="{SERVER_ID}"' in m, "métrique ps_core_server_info absente"
    print("6. métriques du serveur exposées par le Core")


def main():
    ap = argparse.ArgumentParser(description="Smoke test Core <-> serveur de jeu")
    ap.add_argument("--core", required=True, help="binaire ps-core")
    ap.add_argument("--server", required=True, help="binaire projet-s-server")
    ap.add_argument("--content", required=True, help="dossier Project-s-content")
    ap.add_argument("--content-version", default="v0.6.1")
    ap.add_argument("--game-protocol", type=int, default=2)
    ap.add_argument("--map", default="ps_citadel")
    a = ap.parse_args()
    work = tempfile.mkdtemp(prefix="ps-smoke-")
    procs, logs, ok = [], [], False
    try:
        run(a, work, procs, logs)
        ok = True
        print("SMOKE OK")
    except (AssertionError, RuntimeError, KeyError) as e:
        print(f"SMOKE ÉCHEC : {e!r}")
    finally:
        for p in procs:
            p.terminate()
        for p in procs:
            try:
                p.wait(5)
            except subprocess.TimeoutExpired:
                p.kill()
        for f in logs:
            f.close()
        if not ok:
            for name in ("core.log", "server.log"):
                path = os.path.join(work, name)
                if os.path.exists(path):
                    with open(path, encoding="utf-8", errors="replace") as f:
                        print(f"--- {name} (fin)\n" + "".join(f.readlines()[-15:]))
        shutil.rmtree(work, ignore_errors=True)
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
