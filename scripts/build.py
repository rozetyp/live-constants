"""Rebuild facts.json, the README table and CHANGELOG.md from the live Grounder variables.

Only values Grounder marks safe are published. A fact that is being re-checked keeps its last
published value, so a bad read never reaches this repo.

    GROUNDER_API_KEY=... python scripts/build.py
"""
import datetime as dt, json, os, pathlib, re, sys, time, urllib.error, urllib.request

API = os.environ.get("GROUNDER_API", "https://grounder.dev")
ROOT = pathlib.Path(__file__).resolve().parent.parent
AREAS = {"us-tax-payroll": "US tax, payroll and benefits", "uk-eu-tax": "UK and EU tax and wages",
         "rates-inflation": "Central bank rates and inflation", "travel-government-fees": "Postage and fees",
         "software-versions": "Software versions", "ai-models": "AI models",
         "free-plans": "What free plans do when nobody uses them"}
WORDS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve")


def live():
    req = urllib.request.Request(API + "/v1/variables", headers={
        "Authorization": "Bearer " + os.environ["GROUNDER_API_KEY"], "User-Agent": "grounded-variables/1.0"})
    for attempt in range(3):                    # a network blip should not fail the day's run
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return {v["name"]: v for v in json.loads(r.read())["variables"]}
        except urllib.error.HTTPError:
            raise                               # a 401 or 5xx answer is real: fail loudly
        except OSError:
            if attempt == 2:
                raise
            time.sleep(10 * (attempt + 1))


def supported(value, quote):
    """True when the quote itself states the value, so a published value always has its evidence."""
    q = re.sub(r"[,\s]", "", (quote or "")).lower()
    if not q or value is None:
        return False
    if isinstance(value, bool):
        return True
    if isinstance(value, (int, float)):
        if float(value).is_integer() and abs(value) < 100:   # a small number must stand alone: 1 is not in "2026-01-15"
            n = int(value)
            word = rf"|\b{WORDS[n]}\b" if 0 <= n < len(WORDS) else ""
            return bool(re.search(rf"(?<![\d.,-]){n}(?:\.0+)?(?![\d]|[.,]\d){word}", quote.lower()))
        forms = {f"{value:g}", f"{value:.2f}", f"{value:.1f}", str(int(value)) if float(value).is_integer() else ""}
        if 0 < value < 1:
            forms.add(f"{value * 100:g}")            # 0.76 stated as "76 cents"
        return any(f and f in q for f in forms)
    v = str(value).lower().replace(" ", "")
    return v in q or v.lstrip("v") in q


def matches(value, verified):
    """A new fact's first value must equal the value a person checked against the page."""
    try:
        return float(value) == float(verified)
    except (TypeError, ValueError):
        return str(value).strip().lower().lstrip("v") == str(verified).strip().lower().lstrip("v")


def same_site(url, pin):
    host = lambda u: re.sub(r"^www\.", "", re.sub(r"^https?://", "", u or "").split("/")[0])
    return host(url) == host(pin)


def fmt(f):
    v, u = f["value"], f.get("unit") or ""
    if v is None:
        return "-"
    if u == "USD" or u.startswith("USD per"):
        s = f"${v:,.2f}".replace(".00", "") if isinstance(v, (int, float)) else str(v)
        return s + (u[3:] and " " + u[4:].replace("per ", "/ ") if u != "USD" else "")
    if u.startswith("GBP"):
        s = f"£{v:,.2f}".replace(".00", "")
        return s + (" / " + u[8:] if u.startswith("GBP per") else "")
    if u == "percent":
        return f"{v:g}%"
    if v == 1 and u in ("minutes", "hours", "days", "weeks", "months", "years"):
        u = u[:-1]
    return f"{v}" + (f" {u}" if u else "")


def main():
    spec = json.loads((ROOT / "spec.json").read_text())
    path = ROOT / "facts.json"
    old = json.loads(path.read_text())["facts"] if path.exists() else {}
    now = live()
    names = [f["name"] for items in spec.values() for f in items]
    if sum(n in now for n in names) < 0.9 * len(names):
        sys.exit(f"only {sum(n in now for n in names)} of {len(names)} facts came back from Grounder; not publishing")
    today = dt.date.today().isoformat()
    facts, changes, unverified = {}, [], []
    for area, items in spec.items():
        for s in items:
            v, prev = now.get(s["name"]), old.get(s["name"])
            ok = (v and v.get("safe") and v.get("value") is not None
                  and supported(v["value"], v.get("quote")) and same_site(v.get("source"), s["pin"]))
            if ok and not prev and not matches(v["value"], s.get("verified")):
                unverified.append((s["name"], v["value"], v.get("quote"), v.get("source"), s.get("verified")))
                ok = False                           # first value: wait for a person to check it
            if ok:
                val = v["value"]
                val = int(val) if isinstance(val, float) and val.is_integer() else val
                f = {"value": val, "unit": s.get("unit"), "area": area, "question": s["question"],
                     "source": v.get("source") or s["pin"], "quote": v.get("quote"),
                     "checked_at": (v.get("checked_at") or "")[:10], "rechecking": False}
                f["changed_at"] = prev["changed_at"] if prev and prev["value"] == f["value"] else today
                if prev and prev["value"] != f["value"]:
                    changes.append((s["name"], prev["value"], f["value"], f["source"]))
            elif prev:
                f = {**prev, "rechecking": True}     # keep the last good value
            else:
                continue                             # never had a safe value: not published yet
            facts[s["name"]] = f
    path.write_text(json.dumps({"updated": today, "facts": facts}, indent=2, ensure_ascii=False) + "\n")

    rows = []
    for area, title in AREAS.items():
        names = [n for n, f in facts.items() if f["area"] == area]
        if not names:
            continue
        rows += [f"\n### {title}\n", "| Fact | Value | Source | Changed |", "|---|---|---|---|"]
        for n in names:
            f = facts[n]
            host = re.sub(r"^https?://(www\.)?", "", f["source"]).split("/")[0]
            mark = " (re-checking)" if f["rechecking"] else ""
            rows.append(f"| `{n}` | {fmt(f)}{mark} | [{host}]({f['source']}) | {f['changed_at']} |")
    readme = ROOT / "README.md"
    text = readme.read_text()
    text = re.sub(r"(<!-- facts:start -->).*(<!-- facts:end -->)",
                  lambda m: m[1] + "\n" + "\n".join(rows).strip() + f"\n\nUpdated {today}.\n" + m[2],
                  text, flags=re.S)
    readme.write_text(text)

    if changes:
        (ROOT / "changes.md").write_text("".join(
            f"- `{n}`: {a} → {b} ([source]({u}))\n" for n, a, b, u in changes))
        log = ROOT / "CHANGELOG.md"
        head = log.read_text() if log.exists() else "# Changes\n\nEvery value that changed, newest first.\n"
        entry = f"\n## {today}\n\n" + "".join(f"- `{n}`: {a} → {b} ([source]({u}))\n" for n, a, b, u in changes)
        top, _, rest = head.partition("\n## ")
        log.write_text(top.rstrip() + "\n" + entry + ("\n## " + rest if rest else ""))
    if unverified:
        (ROOT / "new_facts.md").write_text(
            "A new fact is waiting for a person to check its first value against the source. If it is right, "
            "set `verified` to this value in spec.json; it publishes on the next run.\n\n" + "".join(
                f"- `{n}` = **{val}** (spec says verified: {ver!r})\n  > {' '.join((q or '').split())}\n  {u}\n" for n, val, q, u, ver in unverified))
    print(f"{len(facts)} facts, {len(changes)} changed, {len(unverified)} waiting for verification")


if __name__ == "__main__":
    main()
