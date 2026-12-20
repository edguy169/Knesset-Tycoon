# Folgeauftrag zu v60, Punkt 1 a. Läufe ohne Liste Gantz mit Yesh Atid an der ersten Wahl der Partei Gantz, Spur der Verhandlung.
# Aufruf gy60.py vA [vB] [-v]
import json, glob, sys, datetime, re, collections
D = lambda x: datetime.date.fromisoformat(x[:10])
voll = "-v" in sys.argv
st = collections.Counter(); n = 0; ohne = 0
for v in [a for a in sys.argv[1:] if not a.startswith("-")]:
    for f in sorted(glob.glob(f"/tmp/erg_{v}/[0-9]*.json"), key=lambda p: int(re.findall(r"(\d+)\.json", p)[0])):
        d = json.load(open(f)); W = d.get("wahl_ergebnisse", [])
        g = next((D(z) for z in d.get("spaltungen", []) if "gründet Partei Gantz" in z), None)
        if g is None: continue
        w = next((x for x in W if D(x) > g), None)
        if not w: continue
        n += 1
        S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
        L = next((K for K in S if "Partei Gantz" in K.split("+")), None)
        if L and "Yesh Atid" in L.split("+"): continue
        ohne += 1
        wt = D(w)
        sp = [s for s in d.get("spur_gy", []) if -60 <= (D(s[0]) - wt).days <= 14]
        print(f"== {v}/{f.split('/')[-1]} Wahl {wt} Gantz {L} {S.get(L,0) if L else 0}, Yesh Atid {[(K,S[K]) for K in S if 'Yesh Atid' in K.split('+')]}")
        for dat, ev in sp:
            for e in ev:
                k = e[0]
                if k in ("start", "alt", "alt_nein", "antwort", "versteigerung", "steht", "ohne_ausloeser", "versucht") or voll:
                    print("   ", dat, e)
