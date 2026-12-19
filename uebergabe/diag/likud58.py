# Folgeauftrag zu v57, Punkt 2. Likud an der 1. bis 4. Wahl ab 2019 nach Chef, Verfahren, Treue und Abspaltungen. Aufruf likud58.py vA [vB]
import json, glob, sys, re, statistics as st, collections
Z = collections.defaultdict(list)
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f))
        W = [w for w in d.get("wahl_ergebnisse", []) if w[:4] >= "2019"]
        gw = dict((g[0], g[1]) for g in d.get("groll_wahl", []))
        tl = d.get("treue_log", [])
        for i, w in enumerate(W[:4]):
            dt = w[:10]
            S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
            lk = sum(k for L, k in S.items() if "Likud" in L.split("+"))
            gem = any("Likud" in L.split("+") and "+" in L for L in S)
            chef = (gw.get(dt) or next((g for t, g in sorted(gw.items()) if t >= dt), {}) or {}).get("Likud")
            ankl = any("Netanyahu" in a and a[:10] < dt for a in d.get("anklagen", []))
            erm = any("Netanyahu" in a and a[:10] < dt for a in d.get("ermittlungen", []))
            sp = sum(1 for a in d.get("spaltungen", []) if a[:10] < dt and "von Likud" in a)
            tr = [x[1].get("Likud") for x in tl if x[0] <= dt and x[1].get("Likud") is not None]
            Z[i + 1].append(dict(s=lk, chef=chef, ankl=ankl, erm=erm, sp=sp, gem=gem, tr=tr[-1] if tr else None))
def md(a): return round(st.median(a), 1) if a else "-"
print("| Wahl ab 2019 | Sitze | Chef Netanyahu | anderer Chef | Netanyahu angeklagt | nicht angeklagt | Abspaltung vom Likud vorher | keine | gemeinsame Liste | allein | Treue Likud (Mitte) |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for i in (1, 2, 3, 4):
    z = Z[i]
    def g(c): x = [r["s"] for r in z if c(r)]; return f"{md(x)} ({len(x)})"
    print(f"| {i}. | {md([r['s'] for r in z])} | {g(lambda r: r['chef'] == 'Benjamin Netanyahu')} | {g(lambda r: r['chef'] != 'Benjamin Netanyahu')} | {g(lambda r: r['ankl'])} | {g(lambda r: not r['ankl'])} | {g(lambda r: r['sp'] > 0)} | {g(lambda r: r['sp'] == 0)} | {g(lambda r: r['gem'])} | {g(lambda r: not r['gem'])} | {md([r['tr'] for r in z if r['tr'] is not None])} |")
