# Folgeauftrag zu v60, Punkt 1 a. Stärke von Yesh Atid und Partei Gantz beim Ereignis Listen vor der ersten Wahl der Partei Gantz,
# getrennt nach Läufen mit und ohne gemeinsame Liste. Aufruf ya_ereignis60.py vA [vB]
import json, glob, re, datetime, statistics as st, sys
D = lambda x: datetime.date.fromisoformat(x[:10])
Z = {True: [], False: []}
for v in sys.argv[1:]:
    for f in glob.glob(f'/tmp/erg_{v}/[0-9]*.json'):
        d = json.load(open(f))
        g = next((D(z) for z in d.get("spaltungen", []) if "gründet Partei Gantz" in z), None)
        if not g: continue
        W = next((w for w in d['wahl_ergebnisse'] if D(w) > g), None)
        if not W: continue
        wt = D(W)
        S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", W.split("Knessetwahl ", 1)[-1])}
        L = next((K for K in S if "Partei Gantz" in K.split("+")), None)
        ok = bool(L and "Yesh Atid" in L.split("+"))
        sp = [s for s in d['spur_gy'] if -60 <= (D(s[0]) - wt).days <= 14]
        s0 = next((e for s in sp for e in s[1] if e[0] == 'start'), None)
        if not s0: continue
        uy = [(D(a), s) for a, s, *_ in d.get('umfrage_ya', []) if D(a) <= g]
        ya_ws = next((K for K in S if "Yesh Atid" in K.split("+")), None)
        Z[ok].append(dict(ya=s0[2].get('Yesh Atid', 0), g=s0[2].get('Partei Gantz', 0), vor=uy[-1][1] if uy else None, lauf=f"{v}/{f.split('/')[-1]}", ya_sitze=S.get(ya_ws, 0) if not ok and ya_ws else None, ya_liste=ya_ws))
for ok, z in Z.items():
    md = lambda a: round(st.median([x for x in a if x is not None]), 1) if [x for x in a if x is not None] else "-"
    print(f"{'mit' if ok else 'ohne'} Liste {len(z)}: Yesh Atid beim Ereignis (Stimmen %) Mitte {md([x['ya'] for x in z])}, unter 3,25 % {sum(x['ya'] < 3.25 for x in z)}, Gantz Mitte {md([x['g'] for x in z])}, Yesh Atid letzte Umfrage vor der Gründung (Sitze) Mitte {md([x['vor'] for x in z])}")
    print("   Yesh Atid beim Ereignis", sorted(x['ya'] for x in z))
