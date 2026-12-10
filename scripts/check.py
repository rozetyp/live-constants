"""Health check of the published facts.json. Fails (and GitHub emails the owner) when the file is
broken, a value isn't stated by its own quote, a source isn't the fact's own site, or a fact has
not been confirmed for more than MAX_AGE_DAYS.

    python scripts/check.py
"""
import datetime as dt, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build import same_site, supported  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_AGE_DAYS = 3


def main():
    spec = {f["name"]: f for items in json.loads((ROOT / "spec.json").read_text()).values() for f in items}
    facts = json.loads((ROOT / "facts.json").read_text())["facts"]     # broken JSON fails right here
    today = dt.date.today()
    problems = []
    for name, s in spec.items():
        f = facts.get(name)
        if not f:
            problems.append(f"{name}: not published yet (waiting for verification?)")
            continue
        if not supported(f.get("value"), f.get("quote")):
            problems.append(f"{name}: value {f.get('value')!r} is not stated in its quote")
        if not same_site(f.get("source"), s["pin"]):
            problems.append(f"{name}: source {f.get('source')} is not {s['pin']}")
        age = (today - dt.date.fromisoformat(f["checked_at"])).days if f.get("checked_at") else 999
        if age > MAX_AGE_DAYS:
            problems.append(f"{name}: last confirmed {age} days ago" + (" (re-checking)" if f.get("rechecking") else ""))
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(facts)} facts checked, {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
