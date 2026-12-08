"""Zählt die gemeinsamen Listen an den Wahlen ab 2016 je Stand. Aufruf listen_zaehlen.py ORDNER ..."""
import json, glob, sys
RAT = {"Shas", "UTJ", "Yachad"}
for o in sys.argv[1:]:
    n = w = lik = vier = rat_fremd = shas_utj = 0; laeufe = set(); bsp = {}
    for f in sorted(glob.glob(o + "/*.json")):
        d = json.load(open(f))
        for tag, L in d.get("listen_bilanz", []):
            if tag < "2016": continue
            w += 1
            for name, *_ in L:
                T = name.split("+"); n += 1
                if "Likud" in T: lik += 1
                if len(T) >= 4: vier += 1
                r = [p for p in T if p in ("Shas", "UTJ")]; fremd = [p for p in T if p not in RAT]
                if r and fremd: rat_fremd += 1; laeufe.add(f); bsp[name] = bsp.get(name, 0) + 1
                if "Shas" in T and "UTJ" in T: shas_utj += 1
    print("%s: %d Wahlen ab 2016, %d gemeinsame Listen, Likud auf einer Liste %d, ab 4 Parteien %d, Shas oder UTJ mit Partei ohne Rat %d (in %d Läufen), Shas mit UTJ %d" % (o, w, n, lik, vier, rat_fremd, len(laeufe), shas_utj))
    print("   häufigste:", sorted(bsp.items(), key=lambda x: -x[1])[:8])
