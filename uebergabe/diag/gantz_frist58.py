# Folgeauftrag zu v58, Punkt 3. Gründung der Partei Gantz gegen das Ereignis Listen (7 Wochen vor der Wahl, 240) der nächsten Wahl,
# Zeit allein davor, Höchstwert allein, Liste mit Yesh Atid an der Wahl, Sitze. Aufruf gantz_frist58.py vA [vB]
import json, glob, sys, datetime, re, statistics as st, collections
D = lambda x: datetime.date.fromisoformat(x[:10])
Z = []
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); W = d.get("wahl_ergebnisse", [])
        g = next((D(z) for z in d.get("spaltungen", []) if "gründet Partei Gantz" in z), None)
        if g is None: Z.append(None); continue
        w = next((x for x in W if D(x) > g), None)
        if not w: continue
        wt = D(w); le = wt - datetime.timedelta(weeks=7)
        S = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}
        L = next((K for K in S if "Partei Gantz" in K.split("+")), None)
        u = [(D(a), s, Lx) for a, s, Lx in (d.get("neu_umfragen") or {}).get("Partei Gantz", [])]
        allein = [s for a, s, Lx in u if Lx == "Partei Gantz" and a <= le]
        allein_nach = [s for a, s, Lx in u if Lx == "Partei Gantz" and a > le]
        Z.append(dict(nach=g > le, wochen=(le - g).days / 7, hoch=max(allein) if allein else None, hoch_nach=max(allein_nach) if allein_nach else None,
                      ya=bool(L and "Yesh Atid" in L.split("+")), sitze=S.get(L, 0) if L else 0, liste=L, wt=str(wt), g=str(g)))
z = [x for x in Z if x]
def md(a): a = [x for x in a if x is not None]; return round(st.median(a), 1) if a else "-"
print(f"Läufe {len(Z)}, Gantz gegründet {len(z)}, Gründung nach dem Ereignis Listen der nächsten Wahl {sum(x['nach'] for x in z)}")
print(f"Wochen allein vor dem Ereignis Listen Mitte {md([x['wochen'] for x in z])}, 10 % / 90 % {sorted(x['wochen'] for x in z)[len(z)//10]:.0f} / {sorted(x['wochen'] for x in z)[9*len(z)//10]:.0f}")
print(f"Höchstwert allein bis zum Ereignis Listen Mitte {md([x['hoch'] for x in z])}, danach allein Mitte {md([x['hoch_nach'] for x in z])}")
for k, t in ((True, "mit Yesh Atid"), (False, "ohne Yesh Atid")):
    zz = [x for x in z if x["ya"] == k]
    print(f"an der Wahl {t}: {len(zz)} Läufe, Sitze Mitte {md([x['sitze'] for x in zz])}, Wochen allein davor Mitte {md([x['wochen'] for x in zz])}, Höchstwert allein Mitte {md([x['hoch'] for x in zz])}")
b = collections.Counter("unter 4" if x["wochen"] < 4 else "4 bis 12" if x["wochen"] < 12 else "12 bis 26" if x["wochen"] < 26 else "ab 26" for x in z)
print("Wochen allein vor dem Ereignis Listen", dict(b))
for grp in ("unter 4", "4 bis 12", "12 bis 26", "ab 26"):
    zz = [x for x in z if ("unter 4" if x["wochen"] < 4 else "4 bis 12" if x["wochen"] < 12 else "12 bis 26" if x["wochen"] < 26 else "ab 26") == grp]
    if zz: print(f"  {grp}: Liste mit Yesh Atid {sum(x['ya'] for x in zz)} von {len(zz)}, Höchstwert allein Mitte {md([x['hoch'] for x in zz])}, Sitze Mitte {md([x['sitze'] for x in zz])}")
