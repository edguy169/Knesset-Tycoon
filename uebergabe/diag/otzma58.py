# Punkt 6 (Folgeauftrag zu v57). Otzma an der ersten Wahl ab 2019 (Stichtag 2019a) je Lauf.
# Aufruf otzma58.py vA [vB]
import json, glob, sys, collections
R = []
for v in sys.argv[1:]:
    for f in sorted(glob.glob(f"/tmp/erg_{v}/*.json"), key=lambda x: int(x.split("/")[-1][:-5])):
        try: R.append((v + "/" + f.split("/")[-1][:-5], json.load(open(f))))
        except Exception: pass
art = collections.Counter(); grund = collections.Counter(); abl = collections.Counter(); vers = collections.Counter()
zeilen = []
for n, r in R:
    a = r.get("2019a")
    if not a: continue
    tag = a.get("wahltag") or "2019-12-31"
    li = a.get("wahl", a)["listen"]
    mit = [k for k in li if "Otzma" in k.split("+")]
    # Liste mit Otzma am Wahltag (auch ohne Sitz) aus anteile_wahl
    aw = [x for x in r.get("anteile_wahl", []) if x[0] <= tag]
    an = aw[-1][1] if aw else {}
    ol = [(k, v) for k, v in an.items() if "Otzma" in k.split("+")]
    weg = [z for z in r.get("schicksal", []) if z[:10] <= tag and ("Otzma" in z)]
    bl = [(l, ok) for d, b in r.get("listen_bilanz", []) if d <= tag for l, ok, ne, _ in b if "Otzma" in l.split("+")]
    sk = [z for z in weg if "verzichtet" in z or "löst sich auf" in z or "schließt sich" in z]
    if mit: typ = "Sitz mit " + ("+".join(sorted(p for p in mit[0].split("+") if p != "Otzma")) or "allein")
    elif sk and "verzichtet" in sk[-1]: typ = "verzichtet"
    elif sk and "löst sich auf" in sk[-1]: typ = "aufgelöst"
    elif sk: typ = "angeschlossen ohne Sitz"
    elif bl and bl[-1][1]: typ = "Liste " + bl[-1][0] + " unter Hürde"
    else: typ = "allein unter Hürde"
    art[typ if not typ.startswith("Sitz") else typ] += 1
    # Prüfungen von Listen mit Otzma bis zum Wahltag
    gepr = []
    for d, b in r.get("listen_bilanz", []):
        if d > tag: break
        for l, ok, nein, _ in b:
            if "Otzma" in l.split("+"):
                gepr.append((d, l, ok, nein))
                vers["+".join(sorted(l.split("+")))] += 1
                for x in nein: abl[(l, x)] += 1
    for d, g in r.get("listen_grund", []):
        if d > tag: break
        for l, t in g.items():
            if "Otzma" in l.split("+"):
                for p, w in t.items(): grund[(l, p, w)] += 1
    zeilen.append((n, typ, ol[:1] + [("rechts unter", a.get("wahl", a).get("unter", {}).get("rechts"))], [f"{d} {l} {'ja' if ok else 'nein ' + ','.join(ne)}" for d, l, ok, ne in gepr[-3:]], weg[-1:] if weg else ""))
print("Läufe", len(zeilen))
print("Otzma an der ersten Wahl ab 2019:", dict(art))
print("geprüfte Listen mit Otzma (Anzahl Prüfungen):", vers.most_common(8))
print("Ablehnungen (Liste, wer):", abl.most_common(8))
print("Auslöser (Liste, Partei, Grund):", grund.most_common(10))
ohne = [z for z in zeilen if not z[1].startswith("Sitz")]
print("ohne Sitz", len(ohne))
for z in ohne: print(" ", z[0], z[1], z[2], z[3], z[4])
