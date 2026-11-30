#!/usr/bin/env python3
# Link-preview freshness: python3 -I scripts/og-fresh.py [repo]  → FAIL if a public/og/<slug>.png is older than the last change of its og.json entry.
# Times = commit times; a working-tree/staged change counts as "now". PNG without an og.json entry → WARN (orphan).
import json, subprocess, sys, time, pathlib
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "."); g = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True).stdout
def dirty(p): return bool(g("status", "--porcelain", "--", p).strip())
def entries(rev): 
    try: return json.loads(g("show", f"{rev}:src/data/og.json"))["pages"] if rev else json.load(open(repo/"src/data/og.json"))["pages"]
    except Exception: return {}
now = time.time(); cur = entries(None)
revs = [l.split() for l in g("log", "--format=%H %ct", "--", "src/data/og.json").splitlines()]
changed = {}
for slug, e in cur.items():
    t = now if dirty("src/data/og.json") and entries("HEAD").get(slug) != e else None
    if t is None:
        for i, (h, ct) in enumerate(revs):
            prev = entries(revs[i + 1][0]) if i + 1 < len(revs) else {}
            if entries(h).get(slug) != prev.get(slug): t = int(ct); break
    changed[slug] = t or 0
fail = 0
for p in sorted((repo / "public/og").glob("*.png")):
    slug = p.stem; rel = str(p.relative_to(repo))
    pt = now if dirty(rel) else int(g("log", "-1", "--format=%ct", "--", rel) or 0)
    if slug not in cur: print("WARN orphan", rel); continue
    ok = pt >= changed[slug]; fail += not ok
    print("PASS" if ok else "FAIL stale", rel, time.strftime("%F", time.gmtime(pt)), ">=" if ok else "<", "entry", time.strftime("%F", time.gmtime(changed[slug])))
missing = [s for s in cur if not (repo / f"public/og/{s}.png").exists()]
for s in missing: print("FAIL missing", s); fail += 1
sys.exit(1 if fail else 0)
