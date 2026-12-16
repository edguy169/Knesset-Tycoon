"""Nachtrag 1 zu v45 (350). Nur Fälle, in denen die neue Partei allein antritt. Spitze der Umfragen in den ersten 13 Wochen,
Sitze an der ersten Wahl, Anteil der Spitze, der bis zur Wahl bleibt. Aufruf sog_auswert2.py vNNN [vNNN]"""
import json, glob, sys, re, collections, statistics as st, datetime as dt
def sitze(w, p):
    for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1]):
        if m.group(1).strip() == p: return int(m.group(2))
    return None
def name(p): return "andere" if re.match(r"Partei \d{4}-|Partei \d+$", p) else p
A = collections.defaultdict(list)
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); W = d["wahl_ergebnisse"]
        for p, u in (d.get("neu_umfragen") or {}).items():
            if not u: continue
            t0 = dt.date.fromisoformat(u[0][0]); nach = [w for w in W if w[:10] > u[0][0]]
            if not nach: continue
            s1 = sitze(nach[0], p)
            if s1 is None and any(p in m.split("+") for m in re.findall(r"([^,]+?) \d+", nach[0].split("Knessetwahl ", 1)[-1])): continue   # gemeinsame Liste
            fr = [k for t, k, L in u if L == p and (dt.date.fromisoformat(t) - t0).days <= 91 and t < nach[0][:10]]
            if not fr: continue
            A[name(p)].append((max(fr), s1 or 0))
print("| Partei | Fälle allein | Spitze erste 13 Wochen | erste Wahl | bleibt |")
print("| --- | --- | --- | --- | --- |")
for p, L in sorted(A.items(), key=lambda z: -len(z[1])):
    if len(L) < 2: continue
    s = st.mean(x[0] for x in L); w = st.mean(x[1] for x in L)
    print(f"| {p} | {len(L)} | {s:.1f} | {w:.1f} | {w/s*100 if s else 0:.0f} % |")
