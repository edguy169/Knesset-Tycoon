"""Lebensdauer gegründeter Parteien im Verlauf, zerlegt nach Art der Gründung und Lage an den beiden folgenden Wahlen
(Folgeauftrag zu v24, Punkt 0 b, 9. Dezember 2026). Dieselbe Regel wie kennzahlen_spiel.py. Aufruf: python3 ... ORDNER"""
import json, glob, sys, re, collections
for o in sys.argv[1:]:
    art = collections.Counter(); lage = collections.Counter(); bsp = collections.defaultdict(list)
    for f in glob.glob(o + "/*.json"):
        if "dauer" in f: continue
        d = json.load(open(f)); wahlen = []
        for z in d.get("wahl_ergebnisse", []):
            tag = z[:10]; sitze = {}
            for t_ in z.split(" Knessetwahl ", 1)[1].split(", "):
                m = re.match(r"(.+) (\d+)$", t_)
                if m:
                    for p in m.group(1).split("+"): sitze[p] = sitze.get(p, 0) + int(m.group(2))
            wahlen.append((tag, sitze))
        gr = {}
        for x in d.get("spaltungen", []):
            m = re.match(r"(\S+) .+ gründet (.+)$", x); a = "gegründet"
            if not m: m = re.match(r"(\S+) (.+) spaltet sich ab von", x); a = "Abspaltung"
            if m: gr.setdefault(m.group(2), (m.group(1), a))
        ende = {}
        for x in d.get("schicksal", []):
            m = re.match(r"(\S+) (.+?) (schließt sich .+ an|löst sich auf)$", x)
            if m: ende.setdefault(m.group(2), (m.group(1), m.group(3)))
        for p, (t0, a) in gr.items():
            nach = [w for w in wahlen if w[0] > t0]
            if len(nach) < 2: continue
            s1, s2 = nach[0][1].get(p, 0), nach[1][1].get(p, 0)
            weg = (p in ende and ende[p][0] <= nach[1][0]) or s2 == 0
            k = re.sub(r" \d{4}-\d\d-\d\d", "", p)
            art[(a, s1 > 0, weg)] += 1
            if not weg: lage["bleibt, " + ("Sitze an Wahl 2 " + ("unter 6" if s2 < 6 else "6 bis 14" if s2 < 15 else "ab 15"))] += 1; bsp[k[:20]].append(s2)
    print(o); [print("  ", k, v) for k, v in sorted(art.items())]; [print("  ", k, v) for k, v in lage.most_common()]
    print("   überlebende nach Name (Sitze an Wahl 2):", {k: sorted(v) for k, v in sorted(bsp.items(), key=lambda z: -len(z[1]))[:12]})
