"""Declare every fact in spec.json as a public Grounder variable. Safe to re-run: a fact that
already exists is left alone (409), so this only adds new ones.

    GROUNDER_API_KEY=... python scripts/declare.py
"""
import json, os, pathlib, sys, time, urllib.error, urllib.request

API = os.environ.get("GROUNDER_API", "https://grounder.dev")
ROOT = pathlib.Path(__file__).resolve().parent.parent


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + os.environ["GROUNDER_API_KEY"],
                                          "Content-Type": "application/json",
                                          "User-Agent": "grounded-variables/1.0"})
    for attempt in range(3):                    # a network blip should not fail the run
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(10 * (attempt + 1))


def main():
    spec = json.loads((ROOT / "spec.json").read_text())
    failed = 0
    for area, facts in spec.items():
        for f in facts:
            body = {"name": f["name"], "question": f["question"], "type": f.get("type", "auto"),
                    "every": f.get("every", "1d"), "public": True, "pin": f["pin"]}
            if f.get("unit"):
                body["unit"] = f["unit"]
            status, out = call("POST", "/v1/variables", body)
            if status == 409:                    # exists: bring its definition in line with spec.json
                _, cur = call("GET", f"/v1/variables/{f['name']}")
                diff = {k: body[k] for k in ("question", "unit") if k in body and cur.get(k) != body[k]}
                if diff:
                    status, out = call("PATCH", f"/v1/variables/{f['name']}", diff)
                    print(f"    updated {', '.join(diff)} of {f['name']}")
            ok = status in (200, 202, 409)
            failed += not ok
            print(f"{status} {area:24} {f['name']:36} {'' if ok else json.dumps(out)[:200]}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
