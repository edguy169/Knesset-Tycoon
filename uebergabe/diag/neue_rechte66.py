"""Folgeauftrag zu v65, Punkt 2. Neue Rechte (Partei Bennett) und Zehut an der ersten Wahl ab 2019. Entstehung, Verbleib, Anteile, dazu
verfallene Stimmen rechts. Aufruf neue_rechte66.py ORDNER"""
import json, glob, sys, re, collections, os, statistics as st
def liste(w): return {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
RE = {"Likud", "Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Zehut", "Partei Bennett", "Kulanu"}
E = collections.Counter(); V = {p: collections.Counter() for p in ("Partei Bennett", "Zehut", "Otzma", "Yachad", "Kulanu", "Jüdisches Heim", "Tkuma")}; Q = []; T = []; allein = collections.defaultdict(list); gr = collections.Counter(); lst = collections.Counter()
for f in glob.glob(os.path.join(sys.argv[1], "*.json")):
    r = json.load(open(f)); W = [w for w in r["wahl_ergebnisse"] if w[:4] >= "2019"]
    if not W: continue
    w = W[0]; d = w[:10]; S = liste(w)
    an = next((a for t, a in r["anteile_wahl"] if t >= d), {})
    g = [x for x in r["spaltungen"] if "Partei Bennett" in x]; E[g[0][:4] if g else "nie"] += 1
    if g: T.append((g[0][:7], d[:7]))
    verf = sum(v for L, v in an.items() if L not in S and set(L.split("+")) <= RE); Q.append(verf)
    lg = next((x[1] for x in r["listen_grund"] if x[0] >= d), {})
    for p in V:
        L = next((L for L in an if p in L.split("+")), None)
        if p == "Partei Bennett" and not (g and g[0][:10] <= d): V[p]["gibt es nicht"] += 1; continue
        ev = [z for z in r["schicksal"] if z[11:].startswith(p + " ") and "2015-04" < z[:7] and z[:10] <= d]
        if L and an[L] > 0.6 and L.split("+") == [p]:
            V[p]["allein mit Sitz" if S.get(L) else "allein, scheitert"] += 1; allein[p].append(round(an[L], 1))
        elif L and len(L.split("+")) > 1:
            V[p]["auf gemeinsamer Liste" + (" mit Sitz" if S.get(L) else ", scheitert")] += 1
            if p == "Partei Bennett": lst[L] += 1; gr[str((lg.get("+".join(sorted(L.split("+")))) or {}).get(p))] += 1
        else: V[p][("löst sich auf" if ev and "löst" in ev[-1] else "verzichtet" if ev and "verzichtet" in ev[-1] else "schließt sich an" if ev else "sonst")] += 1
print("Partei Bennett gegründet im Jahr", sorted(E.items())); print("Monat der Gründung und Wahl", collections.Counter(T).most_common(8))
for p in V: print(p, dict(V[p].most_common()), "Anteile allein", sorted(allein[p])[:12], "Mitte", st.median(allein[p]) if allein[p] else None)
print("Listen mit Bennett", lst.most_common(6), "Grund", gr)
print("verfallen rechts Mitte", round(st.median(Q), 2), "Schnitt", round(st.mean(Q), 2), "ab 3 %", sum(q >= 3 for q in Q))
