"""Bericht v29 (Folgeauftrag zu v28, Gegenprobe zu 236). Listen und Parteien mit Sitzen je Knessetwahl ab 2016, Mitte und Spanne
über alle Läufe, dazu Parteien insgesamt (nicht ruhend) beim Ereignis Listen. Echt Listen mit Sitzen 2015 10, April 2019 11,
September 2019 9, 2020 8, 2021 13, 2022 10. Aufruf aus dem Hauptordner: python3 uebergabe/diag/listen_je_wahl.py ORDNER ..."""
import json, glob, sys, re, statistics as st
for o in sys.argv[1:]:
    li = []; pa = []; vor = []
    for f in sorted(glob.glob(o + "/*.json")):
        d = json.load(open(f))
        for z in d.get("wahl_ergebnisse") or []:
            tag, txt = (z[0], z[1]) if isinstance(z, list) else (z[:10], z)
            if tag < "2016": continue
            L = [t for t in re.split(r", ", txt.split("Knessetwahl ", 1)[-1]) if re.search(r" \d+$", t) and int(t.rsplit(" ", 1)[1]) > 0]
            li.append(len(L)); pa.append(sum(len(t.rsplit(" ", 1)[0].split("+")) for t in L))
        for x in d.get("staerke_voll") or []:
            if x[0] >= "2016": vor.append(len(x[1]))
    q = lambda v: (st.median(v), min(v), max(v), round(st.mean(v), 1)) if v else None
    print(o, "Wahlen", len(li), "Listen mit Sitzen (Mitte, min, max, Mittel)", q(li), "Parteien mit Sitzen", q(pa), "verhandelnde Parteien beim Ereignis Listen", q(vor))
