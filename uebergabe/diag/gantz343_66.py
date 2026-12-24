"""Folgeauftrag zu v65, Punkt 3. Gantz mit und ohne 343 auf denselben Startwerten, erste Umfrage, Höchstwert allein vor und nach dem
Ereignis Listen (rund 7 Wochen vor der Wahl). Aufruf gantz343_66.py ORDNER_OHNE ORDNER_MIT"""
import json, sys, datetime, statistics as st, glob, os
D = datetime.date.fromisoformat
def w(d, i):
    r = json.load(open(f"{d}/{i}.json")); u = (r.get("neu_umfragen") or {}).get("Partei Gantz")
    if not u: return None
    a = [(D(x[0]), x[1]) for x in u if x[2] == "Partei Gantz"]
    if not a: return None
    a0 = a[0][0]; le = [D(x[0]) for x in r["listen_zug"] if D(x[0]) > a0]; g = le[0] - datetime.timedelta(days=56) if le else D("2100-01-01")
    v = [s for t, s in a if (t - a0).days <= 182 and t <= g]; n = [s for t, s in a if (t - a0).days <= 182 and t > g]
    return dict(d0=a0, erst=a[0][1], vor=max(v) if v else None, nach=max(n) if n else None, wochen=len(v) + len(n), r=a[:6])
A, B = sys.argv[1:3]; ids = sorted(int(os.path.basename(f)[:-5]) for f in glob.glob(B + "/[0-9]*.json"))
P = [(i, w(A, i), w(B, i)) for i in ids if os.path.exists(f"{A}/{i}.json")]; P = [p for p in P if p[1] and p[2] and p[1]["d0"] == p[2]["d0"]]
print("Paare mit gleicher erster Umfrage", len(P))
for k in ("erst", "vor", "nach", "wochen"):
    x = [(p[1][k], p[2][k]) for p in P if p[1][k] is not None and p[2][k] is not None]
    print(k, "n", len(x), "ohne", st.median([a for a, b in x]), "mit", st.median([b for a, b in x]), "Schnitt der Differenz", round(st.mean([b - a for a, b in x]), 2), "gleich", sum(a == b for a, b in x))
print("nur in einem Arm nach dem Ereignis Listen noch allein", sum((p[1]["nach"] is None) != (p[2]["nach"] is None) for p in P), "allein ohne", sum(p[1]["nach"] is not None for p in P), "mit", sum(p[2]["nach"] is not None for p in P))
for p in P[:6]: print(p[0], {k: v for k, v in p[1].items() if k not in ("r", "d0")}, {k: v for k, v in p[2].items() if k not in ("r", "d0")})
def bei(d, i):
    """Partei, die Gantz vor seiner ersten Gründung geholt hat (Meldung wirbt … mit der Zusage eines Amts oder tritt bei)"""
    r = json.load(open(f"{d}/{i}.json")); x = w(d, i); g = str(x["d0"]) if x else "9999"
    return [z[1].split(" wirbt")[0] for z in r["wechsel_meldungen"] if z[0] < g and ("wirbt Benny Gantz" in z[1] or z[1].startswith("Benny Gantz tritt"))]
for d in (A, B):
    vorher = [i for i in ids if os.path.exists(f"{d}/{i}.json") and bei(d, i)]; neu = [i for i in ids if os.path.exists(f"{d}/{i}.json") and i not in vorher]
    for n, x in (("vorher in einer Partei", vorher), ("nie", neu)):
        y = [w(d, i) for i in x]; y = [q for q in y if q]; print(d, n, len(x), "davon gegründet", len(y), "erste Umfrage", st.median(q["erst"] for q in y) if y else None, "Höchstwert vor Listen", st.median(q["vor"] for q in y) if y else None)
