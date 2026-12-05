"""Was aus neu gegründeten und abgespaltenen Parteien bei der nächsten Wahl wird, dazu der Anteil der Stimmen unter der Hürde je Wahl
und die Startwahl 2015. Aufruf: python3 uebergabe/diag/neue_parteien_schicksal.py [Verzeichnis]"""
import json, glob, collections, re, sys, statistics as st
v = sys.argv[1] if len(sys.argv) > 1 else "/tmp/verlauf"
C = collections.Counter(); U = []; U15 = []; m = y = n = 0; erg = []
for f in glob.glob(v + "/*.json"):
    d = json.load(open(f)); n += 1
    z0 = d["wahl_ergebnisse"][0]; m += "Meretz " in z0; y += any("Yachad" in k for k in z0.split("Knessetwahl ")[1].split(", "))
    for dat, u in d.get("unter_huerde", []):
        if dat < "2016": U15.append(u)
        elif dat < "2023": U.append(u)
    for x in d["spaltungen"]:
        if " gründet " not in x and "spaltet sich ab" not in x: continue
        name = x.split(" gründet ")[1].strip() if " gründet " in x else x[11:].split(" spaltet sich ab")[0]
        nxt = [z for z in d["wahl_ergebnisse"] if z[:10] > x[:10]]
        if not nxt: C["keine Wahl mehr"] += 1; continue
        teile = {re.match(r"(.+) (\d+)$", t).group(1): int(re.match(r"(.+) (\d+)$", t).group(2)) for t in nxt[0].split("Knessetwahl ", 1)[1].split(", ")}
        hit = [t for t in teile if name in t.split("+")]
        ue = [u for u in d["umfrage_ergebnis"] if u[1] == name and u[0] > x[:10] and u[0][:7] == nxt[0][:7]]
        if hit and "+" in hit[0]: C["gemeinsame Liste mit Sitzen"] += 1
        elif hit: C["allein mit Sitzen"] += 1; erg.append(teile[hit[0]])
        elif ue: C["allein gescheitert"] += 1
        else: C["nicht angetreten oder Liste ohne Sitze"] += 1
print(v, "Läufe", n, "| Startwahl 2015 Meretz mit Sitzen", m, "Yachad", y)
print("neue Parteien bei der nächsten Wahl:", dict(C), "| Sitze der allein Eingezogenen:", sorted(erg))
if U: print(f"Stimmen unter der Hürde je Wahl 2016 bis 2022 (mit sonstigen Listen): n {len(U)} Mittel {st.mean(U):.1f} Mitte {st.median(U):.1f} Zehntel {sorted(U)[len(U)//10]:.1f} bis {sorted(U)[-len(U)//10]:.1f} | 2015 Mittel {st.mean(U15):.1f}")
