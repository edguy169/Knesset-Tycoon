"""Nachtrag 1 zu v45 (350). Je neuer Partei Sog, Faktor je Milieu, Sitze in den ersten Umfragen, an der ersten und zweiten Wahl.
Aufruf sog_auswert.py vNNN [vNNN ...]"""
import json, glob, sys, re, collections, statistics as st
def sitze(w, p): return sum(int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1]) if p in m.group(1).strip().split("+"))
def name(p): return "andere (Spieler, Gründung ohne Namen)" if re.match(r"Partei \d{4}-", p) else p
A = collections.defaultdict(list); S = collections.defaultdict(list); F = collections.defaultdict(lambda: collections.defaultdict(list))
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); W = d["wahl_ergebnisse"]
        for p, n, fm in d.get("neu_sog_log") or []:
            S[name(p)].append(n)
            for m, x in fm.items(): F[name(p)][m].append(x)
        for p, u in (d.get("neu_umfragen") or {}).items():
            if not u: continue
            t0 = u[0][0]; nach = [w for w in W if w[:10] > t0]
            if not nach: continue
            erst = [k for t, k, _ in u if t < nach[0][:10]][:4]
            w1 = sitze(nach[0], p); w2 = sitze(nach[1], p) if len(nach) > 1 else None
            A[name(p)].append((st.mean(erst) if erst else 0, w1, w2, (int(nach[0][:4]) - int(t0[:4]))))
print("| Partei | Fälle | erste Umfragen | erste Wahl | zweite Wahl | bleibt (Wahl zu Umfrage) | Sog Mitte | Faktor je Milieu (Mitte) |")
print("| --- | --- | --- | --- | --- | --- | --- | --- |")
for p, L in sorted(A.items(), key=lambda z: -len(z[1])):
    if len(L) < 3: continue
    u = st.mean(x[0] for x in L); w1 = st.mean(x[1] for x in L); w2 = [x[2] for x in L if x[2] is not None]
    fm = ", ".join(f"{m[:6]} {st.median(v):.2f}" for m, v in F[p].items()) if p in F else ""
    print(f"| {p} | {len(L)} | {u:.1f} | {w1:.1f} | {st.mean(w2):.1f} | {w1/u*100 if u else 0:.0f} % | {(st.median(S[p]) if S[p] else 0):.2f} | {fm} |" if w2 else f"| {p} | {len(L)} | {u:.1f} | {w1:.1f} | | | |")
