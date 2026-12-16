"""Folgeauftrag zu v45, Punkt 1 d. Likud nach dem Ende Netanyahus als Chef. Sitze der Liste mit dem Likud an der letzten Wahl davor
und an der ersten Wahl danach, Nachfolger, ob es eine Partei Netanyahu gibt. Aufruf nach_netanyahu.py vNNN [vNNN]"""
import json, glob, sys, re, statistics as st
def likud(w): return sum(int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1]) if "Likud" in m.group(1).strip().split("+"))
def partei(w, p): return sum(int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1]) if p in m.group(1).strip().split("+"))
R = []
for v in sys.argv[1:]:
    for f in glob.glob(f"/tmp/erg_{v}/[0-9]*.json"):
        d = json.load(open(f)); ch = [c for c in d.get("neue_chefs", []) if c[1] == "Likud"]
        if not ch: continue
        t, nach = ch[0][0], ch[0][2]
        vor = [w for w in d["wahl_ergebnisse"] if w[:10] < t]; nachw = [w for w in d["wahl_ergebnisse"] if w[:10] > t]
        pn = partei(nachw[0], "Partei Netanyahu") if nachw else 0
        R.append((v, f.split("/")[-1][:-5], t, nach, likud(vor[-1]) if vor else None, likud(nachw[0]) if nachw else None, pn))
for x in sorted(R, key=lambda x: x[2]): print(x)
ok = [x for x in R if x[5] is not None]
print(f"Fälle {len(R)}, mit Wahl danach {len(ok)}, Likud davor Mitte {st.median(x[4] for x in ok if x[4] is not None)}, danach Mitte {st.median(x[5] for x in ok)}, danach unter 12 in {sum(1 for x in ok if x[5] < 12)}, Partei Netanyahu mit Sitzen {sum(1 for x in ok if x[6])}")
