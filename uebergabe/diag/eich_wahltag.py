"""Eichung des Ausgangswerts auf den Wahltag (Folgeauftrag zu v12, Punkt 1). Misst über mehrere Läufe das mittlere Ergebnis der Startwahl je
Liste gegen das echte Ergebnis 2015 und schreibt den Versatz nach daten/eich_wahltag.json (wird auf den vorhandenen addiert).
Aufruf je Lauf: PYTHONHASHSEED=0 python3 uebergabe/diag/eich_wahltag.py lauf N  (gibt die Anteile aus)
Danach:         python3 uebergabe/diag/eich_wahltag.py sammeln DATEI           (liest die Ausgaben und schreibt die Datei)"""
import sys, json, math, os, datetime
if sys.argv[1] == "lauf":
    sys.path.insert(0, '.')
    from kern import spiel, waehler as W
    s = spiel.neues_spiel(int(sys.argv[2]))
    while s.datum < datetime.date(2015, 3, 23): spiel.woche(s)
    print("##" + json.dumps({"a": s.wahl_anteile, "z": W.ZIEL_2015, "w": [x for d, x in s.chronik if x.startswith("Knessetwahl")][0]}))
else:
    R = [json.loads(l[2:]) for l in open(sys.argv[2]) if l.startswith("##")]
    p = "daten/eich_wahltag.json" if "fluegel_gegen" in os.environ.get("KT_AUS", "") else "daten/eich_wahltag_gegen.json"
    bf = float(os.environ.get("KT_BIND_FAKTOR") or 2.67)   # 352, 358 Standard 2,67. Zu einem anderen Faktor gehört eine eigene Datei, Start ist die Standarddatei
    if bf != 2.67:
        p0 = p; p = p[:-5] + f"_bf{bf:g}.json"
        q = p if os.path.exists(p) else p0; alt = json.load(open(q)) if os.path.exists(q) else {}
    else: alt = json.load(open(p)) if os.path.exists(p) else {}
    schritt = float(next((a.split("=")[1] for a in sys.argv if a.startswith("schritt=")), 0.7))   # gedämpft mit schritt=0.3
    neu = {}
    for L, z in R[0]["z"].items():
        # 180: mit dem Zusatz „mitte“ wird auf die Mitte der Läufe geeicht statt auf das Mittel. Einzelne Ausreißer (gute Tat im Wahlkampf)
        # verschieben das Mittel, die übrigen Läufe liegen dann daneben (36 Läufe, Union Mittel 19,33 %, Mitte 19,53 %, echt 18,96 %)
        xs_ = sorted(r["a"].get(L, 0.0) for r in R)
        m = ((xs_[(len(xs_) - 1) // 2] + xs_[len(xs_) // 2]) / 2) if "mitte" in sys.argv else sum(xs_) / len(xs_)
        d = schritt * math.log(max(z, 1e-9) / max(m, 1e-9)) if abs(z - m) > 0.0003 else 0.0
        neu[L] = round(alt.get(L, 0.0) + d, 4); print(f"{L:20s} echt {100 * z:5.2f} Mittel {100 * m:5.2f} Versatz {neu[L]:+.3f}")
    json.dump(neu, open(p, "w"), ensure_ascii=False, indent=1)
