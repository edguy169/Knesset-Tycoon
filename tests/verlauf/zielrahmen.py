"""Zielrahmen wie die Zieltabelle der Berichte (Folgeauftrag zu v62 v2, Punkt 1). Gibt je Wert die Mitte über die Läufe, den Rahmen und den
Anteil der Läufe außerhalb des Rahmens aus, dazu je Lauf eine Zeile mit den Werten und der Zahl der Werte außerhalb, damit sich Ausreißer
finden lassen. Aufgerufen am Ende von auswertung.py, einzeln mit python tests/verlauf/zielrahmen.py ORDNER [ORDNER ...].

Die Werte folgen den Werkzeugen, mit denen die Zieltabelle bisher gemessen wurde (Bericht v54 bis v62).
Likud an den Tagen ist die Wahlabsicht am echten Wahltag (wie die Zeile likud in auswertung.py), nach Reihenfolge die Sitze der Liste mit dem
Likud an der 1. bis 3. Knessetwahl ab 2019. Unter 12 zählt jede Wahl ab 2016 und jeder Tag. Zwei größte nach Reihenfolge ab 2019.
Blau-Weiß ist die Liste der Partei Gantz mit Yesh Atid an den Wahlen 2019 bis 2022 (Mitte über alle diese Wahlen). Haredim sind die Stimmen
der Listen mit Shas oder UTJ an der 1. bis 3. Wahl ab 2019. Traditionelle ist der Anteil im Milieu an der ersten Wahl 2019 bis 2020.
Gantz ist die erste Umfrage allein und der Höchstwert allein im ersten halben Jahr. Yesh Atid sind die Umfragen je Halbjahr 2016 bis 2018.
Zehut an der ersten Wahl nach 2015 (wie abgang58), Otzma ohne Sitz am Stichtag 2019a (wie auswertung.py), Absurdes nach den Prüfpunkten
in auswertung.py. Der Rahmen je Lauf ist die Grenze der Zieltabelle. Wo die Zieltabelle nur den echten Wert nennt (zwei größte, Haredim),
zählt als außerhalb, wer unter dem echten Wert liegt."""
import json, glob, os, re, sys, datetime, statistics as st, collections

D = lambda x: datetime.date.fromisoformat(str(x)[:10])
TAGE = ("2019a", "2019b", "2020", "2021", "2022")
LIKUD_ECHT = {"2019a": 35, "2019b": 32, "2020": 36, "2021": 30, "2022": 32}
ZWEI_ECHT = (70, 65, 69)
HAREDIM_ECHT = (11.8, 13.5, 13.7)
YA_ECHT = {"2016 H1": (16, 24), "2016 H2": (21, 27), "2017 H1": (22, 29), "2017 H2": (14, 27), "2018 H1": (16, 27), "2018 H2": (11, 20)}
START_ECHT = {'Likud': 30, 'Zionistische Union': 24, 'Vereinte Liste': 13, 'Yesh Atid': 11, 'Kulanu': 10, 'Jüdisches Heim': 8, 'Shas': 7,
              'Yisrael Beiteinu': 6, 'UTJ': 6, 'Meretz': 5}
GRUPPEN = [("Blau-Weiß", {"Partei Gantz", "Yesh Atid"}), ("Arbeitspartei", {"Awoda", "Zionistische Union", "Hatnua"}), ("Meretz", {"Meretz"}),
           ("Kulanu", {"Kulanu"}), ("Likud", {"Likud"}), ("rechts", {"Jüdisches Heim", "Tkuma", "Otzma", "Yachad", "Partei Bennett", "Zehut"}),
           ("YB", {"Yisrael Beiteinu"}), ("Haredim", {"Shas", "UTJ"})]


def _liste(w): return {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"\s*([^,]+?) (\d+)(?:,|$)", w.split("Knessetwahl ", 1)[-1])}


def _grp(L):
    ps = set(L.split("+"))
    if "Meretz" in ps and not ps & {"Awoda", "Zionistische Union"}: return "Meretz"
    for n, mg in GRUPPEN:
        if ps & mg: return n
    return "andere"


def verzicht_vor(r, p, tag):
    """Verzicht von p für die Wahl am Stichtag, aus schicksal. Das Feld verzicht am Stichtag ist leer, wenn der Stichtag nach der Wahl liegt
    (lauf.py nimmt es nach nach_wahl, das den Verzicht zurücksetzt). Gezählt wird ein Verzicht nach der Wahl davor bis zum Stichtag."""
    W = [w[:10] for w in r.get("wahl_ergebnisse", []) if w[:10] < tag]
    vor = W[-2] if len(W) >= 2 else "2000-01-01"
    return any(z[11:].startswith(p + " verzichtet") and vor < z[:10] <= tag for z in r.get("schicksal", []))


def _otzma_ohne_2019a(r, berichtigt=False):
    """wie auswertung.py, ohne Sitz am Stichtag 2019a und nicht davor in einer anderen Partei aufgegangen"""
    t = "2019a"
    if t not in r: return False
    if any("Otzma" in k.split("+") for k in r[t].get("wahl", r[t])["listen"]) or "Otzma" in r[t].get("verzicht", []): return False
    tag = r[t].get("wahltag") or "2019-12-31"
    if berichtigt and r[t].get("wahltag") and verzicht_vor(r, "Otzma", tag): return False
    auf = any(z[11:].startswith("Otzma ") and z[:10] <= tag and "löst sich auf" not in z and "verzichtet" not in z for z in r.get("schicksal", []))
    return not auf


def werte(r):
    """Werte eines Laufs, None wo der Wert im Lauf fehlt"""
    x = {}
    for t in TAGE: x[f"Likud {t}"] = r[t].get("wahl", r[t])["likud"] if t in r else None
    W = r.get("wahl_ergebnisse", [])
    ab19 = [w for w in W if w[:4] >= "2019"]
    for i in range(3):
        if i < len(ab19):
            L = _liste(ab19[i]); g = sorted(L.values(), reverse=True) + [0, 0]
            x[f"Likud {i+1}. Wahl"] = sum(k for n, k in L.items() if "Likud" in n.split("+"))
            x[f"zwei größte {i+1}. Wahl"] = g[0] + g[1]
        else: x[f"Likud {i+1}. Wahl"] = x[f"zwei größte {i+1}. Wahl"] = None
    # Likud unter 12, jede Wahl ab 2016 und jeder Tag (wie absturz.py)
    lk = [sum(k for n, k in _liste(w).items() if "Likud" in n.split("+")) for w in W if w[:4] >= "2016"]
    lk += [sum(k for L, k in r[j]["listen"].items() if "Likud" in L.split("+")) for j in TAGE + ("2026",) if isinstance(r.get(j), dict) and "listen" in r[j]]
    x["Likud unter 12"] = any(k < 12 for k in lk)
    # Blau-Weiß, alle Wahlen 2019 bis 2022 mit Liste der Partei Gantz mit Yesh Atid (wie bw2.py)
    bw = []
    for w in W:
        if not ("2019" <= w[:4] <= "2022"): continue
        L = _liste(w); g = [l for l in L if "Partei Gantz" in l.split("+")]
        if g and "Yesh Atid" in g[0].split("+"): bw.append(L[g[0]])
    x["Blau-Weiß"] = bw
    # Haredim nach Stimmen (wie verfallen_reihe60.py)
    aw = r.get("anteile_wahl", [])
    for i in range(3):
        x[f"Haredim {i+1}. Wahl"] = None
        if i < len(ab19):
            wt = D(ab19[i]); a = next((y[1] for y in aw if 0 <= (D(y[0]) - wt).days <= 14), None)
            if a: x[f"Haredim {i+1}. Wahl"] = sum(p for L, p in a.items() if set(L.split("+")) & {"Shas", "UTJ"})
    # Traditionelle an der ersten Wahl 2019 bis 2020 (wie milieu_bw.py)
    mw = [y for y in r.get("milieu_wahl") or [] if "2019" <= y[0][:4] <= "2020"]
    x["Traditionelle Likud"] = x["Traditionelle Blau-Weiß"] = None
    if mw and "Traditionelle" in mw[0][1]:
        S = collections.Counter()
        for L, s in mw[0][1]["Traditionelle"].items(): S[_grp(L)] += s
        x["Traditionelle Likud"], x["Traditionelle Blau-Weiß"] = S["Likud"], S["Blau-Weiß"]
    # Gantz erste Umfrage und Höchstwert allein im ersten halben Jahr (wie neu_start.py)
    x["Gantz erste Umfrage"] = x["Gantz Höchstwert"] = None
    u = (r.get("neu_umfragen") or {}).get("Partei Gantz")
    if u:
        allein = [(D(a), s) for a, s, L in u if L == "Partei Gantz"]
        if allein:
            a0 = allein[0][0]; x["Gantz erste Umfrage"] = allein[0][1]; x["Gantz Höchstwert"] = max(s for a, s in allein if (a - a0).days <= 182)
    for hj in YA_ECHT: x[f"Yesh Atid {hj}"] = (r.get("umfrage_halbjahr") or {}).get(hj, {}).get("Yesh Atid")
    # Zehut an der ersten Wahl nach 2015 (wie abgang58.py)
    x["Zehut"] = None
    if len(W) > 1:
        dt, vor = W[1][:10], W[0][:10]
        S = _liste(W[1])
        weg = {z[11:].split(" löst sich")[0].split(" verzichtet")[0].split(" schließt sich")[0].split(" fusioniert")[0] for z in r.get("schicksal", [])
               if vor < z[:10] <= dt and any(k in z for k in ("löst sich auf", "verzichtet", "schließt sich", "fusioniert"))}
        a = next((y[1] for y in aw if y[0] >= dt), None) or {}
        a = {L: v for L, v in a.items() if (v >= 0.3 and not (set(L.split("+")) & weg)) or L in S}
        art = [("Auflösung" if "löst sich auf" in z else "Verzicht" if "verzichtet" in z else "Anschluss") for z in r.get("schicksal", [])
               if vor < z[:10] <= dt and z[11:].startswith("Zehut ") and any(k in z for k in ("löst sich auf", "verzichtet", "schließt sich", "fusioniert"))]
        L = next((K for K in S if "Zehut" in K.split("+")), None)
        if L: x["Zehut"] = "Sitz"
        elif "Zehut" not in weg and any("Zehut" in K.split("+") for K in a): x["Zehut"] = "tritt an, scheitert"
        elif art: x["Zehut"] = art[0]
        else: x["Zehut"] = "nicht da"
        x["Zehut Stimmen"] = next((p for K, p in a.items() if "Zehut" in K.split("+")), None) if x["Zehut"] in ("Sitz", "tritt an, scheitert") else None
    x["Otzma ohne Sitz 2019a"] = _otzma_ohne_2019a(r)
    x["Otzma ohne Sitz 2019a berichtigt"] = _otzma_ohne_2019a(r, berichtigt=True)
    x["Startblock"] = r.get("block_2015")
    x["Startwahl je Liste auf einen Sitz"] = all(abs(r.get("sitze_2015", {}).get(L, 0) - k) <= 1 for L, k in START_ECHT.items()) if "sitze_2015" in r else None
    x["Regierung ohne Likud"] = bool(r.get("ohne_likud"))
    # Liste Gantz mit Yesh Atid an der ersten Wahl nach der Gründung der Partei Gantz (wie ya_ereignis60.py, ohne die Spur)
    x["Liste Gantz mit Yesh Atid"] = None
    g = next((D(z) for z in r.get("spaltungen", []) if "gründet Partei Gantz" in z), None)
    w1 = next((w for w in W if g and D(w) > g), None)
    if w1:
        S = _liste(w1); L = next((K for K in S if "Partei Gantz" in K.split("+")), None)
        x["Liste Gantz mit Yesh Atid"] = bool(L and "Yesh Atid" in L.split("+"))
    return x


def _md(v):
    v = [y for y in v if y is not None]
    return st.median(v) if v else None


def _f(y): return "-" if y is None else (f"{y:.1f}".rstrip("0").rstrip(".") if isinstance(y, float) else str(y))


def absurde_laeufe(R, LAUF):
    """Läufe mit einem absurden Fall nach den Prüfpunkten in auswertung.py. Nimmt denselben Abschnitt des Quelltexts, damit beide Werkzeuge
    immer dasselbe zählen (Folgeauftrag zu Zwischenbericht v66, vorher zählte der Aufruf einzeln immer 0)"""
    q = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "auswertung.py"), encoding="utf-8").read()
    von, bis = "# Folgeauftrag zu v36, Punkt 8. Prüfung auf Fälle", 'print("Prüfung auf Absurdes'
    if q.count(von) != 1 or q.count(bis) != 1: raise RuntimeError("Abschnitt Prüfung auf Absurdes in auswertung.py nicht gefunden")
    raum = {"R": R, "LAUF": LAUF, "_co": collections, "json": json, "re": re}
    exec(compile(q[q.index(von):q.index(bis)], "auswertung.py, Prüfung auf Absurdes", "exec"), raum)
    return {x[0] for v in raum["_fall"].values() for x in v}


def ausgabe(R, LAUF, absurd=None, zeilen=True):
    absurd = absurde_laeufe(R, LAUF) if absurd is None else set(absurd)
    X = [werte(r) for r in R]
    for lauf, x in zip(LAUF, X): x["Absurdes"] = lauf in absurd
    n = len(R)
    # (Name, Mitte, Rahmen, je Lauf außerhalb)
    Z = []
    def zeile(name, vals, rahmen, aus):
        ok = [a for a in aus if a is not None]
        Z.append((name, vals, rahmen, sum(ok), len(ok)))
    for t in TAGE:
        v = [x[f"Likud {t}"] for x in X]; zeile(f"Likud {t} (Tag, echt {LIKUD_ECHT[t]})", _f(_md(v)), "ab 29", [None if y is None else y < 29 for y in v])
    for i in range(3):
        v = [x[f"Likud {i+1}. Wahl"] for x in X]; zeile(f"Likud {i+1}. Wahl ab 2019", _f(_md(v)), "ab 29", [None if y is None else y < 29 for y in v])
    zeile("Likud unter 12", sum(x["Likud unter 12"] for x in X), "0", [x["Likud unter 12"] for x in X])
    for i in range(3):
        v = [x[f"zwei größte {i+1}. Wahl"] for x in X]; zeile(f"zwei größte {i+1}. Wahl", _f(_md(v)), f"echt {ZWEI_ECHT[i]}", [None if y is None else y < ZWEI_ECHT[i] for y in v])
    bw = [k for x in X for k in x["Blau-Weiß"]]
    zeile("Blau-Weiß (Gantz mit Yesh Atid, Wahlen 2019 bis 2022)", _f(_md(bw)), "ab 30", [None if not x["Blau-Weiß"] else x["Blau-Weiß"][0] < 30 for x in X])
    for i in range(3):
        v = [x[f"Haredim {i+1}. Wahl"] for x in X]
        zeile(f"Haredim Stimmen {i+1}. Wahl", "-" if _md(v) is None else f"{_md(v):.2f}", f"echt {HAREDIM_ECHT[i]}", [None if y is None else y < HAREDIM_ECHT[i] for y in v])
    v = [x["Traditionelle Likud"] for x in X]; zeile("Traditionelle Likud", _f(None if _md(v) is None else round(_md(v), 1)), "47 bis 55", [None if y is None else not 47 <= y <= 55 for y in v])
    v = [x["Traditionelle Blau-Weiß"] for x in X]; zeile("Traditionelle Blau-Weiß", _f(None if _md(v) is None else round(_md(v), 1)), "22 bis 39", [None if y is None else not 22 <= y <= 39 for y in v])
    v = [x["Gantz erste Umfrage"] for x in X]; zeile("Gantz erste Umfrage allein", _f(_md(v)), "12 bis 15", [None if y is None else not 12 <= y <= 15 for y in v])
    v = [x["Gantz Höchstwert"] for x in X]; zeile("Gantz Höchstwert allein im ersten halben Jahr", _f(_md(v)), "19 bis 24", [None if y is None else not 19 <= y <= 24 for y in v])
    for hj, (lo, hi) in YA_ECHT.items():
        v = [x[f"Yesh Atid {hj}"] for x in X]; zeile(f"Yesh Atid {hj}", _f(None if _md(v) is None else round(_md(v), 1)), f"{lo} bis {hi}", [None if y is None else not lo <= y <= hi for y in v])
    zc = collections.Counter(x.get("Zehut") for x in X if x.get("Zehut"))
    zs = [x["Zehut Stimmen"] for x in X if x.get("Zehut Stimmen") is not None]
    zeile("Zehut an der ersten Wahl nach 2015", ", ".join(f"{k} {v}" for k, v in zc.most_common()) + (f", Stimmen wo angetreten Mitte {_md(zs):.2f}" if zs else ""),
          "tritt an, scheitert", [None if not x.get("Zehut") else x["Zehut"] != "tritt an, scheitert" for x in X])
    zeile("Otzma ohne Sitz 2019a", sum(x["Otzma ohne Sitz 2019a"] for x in X), "höchstens ein Viertel", [x["Otzma ohne Sitz 2019a"] for x in X])
    zeile("Otzma ohne Sitz 2019a, Verzicht vor der Wahl als Liste gezählt", sum(x["Otzma ohne Sitz 2019a berichtigt"] for x in X), "höchstens ein Viertel", [x["Otzma ohne Sitz 2019a berichtigt"] for x in X])
    zeile("Absurdes (Läufe)", sum(x["Absurdes"] for x in X), "0", [x["Absurdes"] for x in X])
    bl = [x["Startblock"] for x in X if x["Startblock"] is not None]
    zeile("Startwahl Block", dict(sorted(collections.Counter(bl).items())), "60 bis 62", [None if x["Startblock"] is None else not 60 <= x["Startblock"] <= 62 for x in X])
    zeile("Startwahl jede Liste auf einen Sitz", sum(1 for x in X if x["Startwahl je Liste auf einen Sitz"]), "30 von 36", [None if x["Startwahl je Liste auf einen Sitz"] is None else not x["Startwahl je Liste auf einen Sitz"] for x in X])
    zeile("Regierung ohne Likud", sum(x["Regierung ohne Likud"] for x in X), "ab ein Zehntel", [None for x in X])
    lg = [x["Liste Gantz mit Yesh Atid"] for x in X if x["Liste Gantz mit Yesh Atid"] is not None]
    zeile("Liste Gantz mit Yesh Atid", f"{sum(lg)} von {len(lg)}", "Auskunft", [None for x in X])
    print(f"Zielrahmen ({n} Läufe). Außerhalb heißt je Lauf jenseits der Grenze des Rahmens, bei echt unter dem echten Wert")
    print("| Wert | Spiel | Rahmen | Läufe außerhalb |")
    print("| --- | --- | --- | --- |")
    for name, vals, rahmen, a, m in Z:
        print(f"| {name} | {vals} | {rahmen} | {f'{a} von {m} ({a / m:.0%})' if m else '-'} |")
    if not zeilen: return X
    print()
    print("Läufe einzeln. Likud 1./2./3. Wahl | zwei größte | Blau-Weiß | Haredim | Traditionelle Likud/BW | Gantz erste/Höchst | Yesh Atid "
          "2016 H1 bis 2018 H2 | Zehut | Otzma ohne Sitz | Absurdes | Block | ohne Likud | Liste GY | außerhalb")
    for lauf, x in zip(LAUF, X):
        aus = 0
        for i in range(3):
            y = x[f"Likud {i+1}. Wahl"]; aus += y is not None and y < 29
        aus += bool(x["Likud unter 12"]) + bool(x["Blau-Weiß"] and x["Blau-Weiß"][0] < 30) + bool(x["Otzma ohne Sitz 2019a"]) + bool(x["Absurdes"])
        aus += bool(x["Gantz Höchstwert"] is not None and not 19 <= x["Gantz Höchstwert"] <= 24)
        aus += bool(x["Traditionelle Blau-Weiß"] is not None and not 22 <= x["Traditionelle Blau-Weiß"] <= 39)
        aus += bool(x.get("Zehut") and x["Zehut"] != "tritt an, scheitert")
        print(f"{lauf:>4} | " + "/".join(_f(x[f'Likud {i+1}. Wahl']) for i in range(3)) + " | " + "/".join(_f(x[f'zwei größte {i+1}. Wahl']) for i in range(3))
              + f" | {'/'.join(map(str, x['Blau-Weiß'])) or '-'} | " + "/".join(_f(None if x[f'Haredim {i+1}. Wahl'] is None else round(x[f'Haredim {i+1}. Wahl'], 1)) for i in range(3))
              + f" | {_f(x['Traditionelle Likud'])}/{_f(x['Traditionelle Blau-Weiß'])} | {_f(x['Gantz erste Umfrage'])}/{_f(x['Gantz Höchstwert'])} | "
              + "/".join(_f(x[f'Yesh Atid {hj}']) for hj in YA_ECHT) + f" | {x.get('Zehut') or '-'} | {'ja' if x['Otzma ohne Sitz 2019a'] else 'nein'}"
              + f" | {'JA' if x['Absurdes'] else 'nein'} | {_f(x['Startblock'])} | {'ja' if x['Regierung ohne Likud'] else 'nein'} | {_f(x['Liste Gantz mit Yesh Atid'])} | {aus}")
    return X


if __name__ == "__main__":
    R, LAUF = [], []
    for o in sys.argv[1:]:
        fs = sorted(glob.glob(os.path.join(o, "*.json")), key=lambda f: (len(os.path.basename(f)), os.path.basename(f)))
        for f in fs:
            try: R.append(json.load(open(f, encoding="utf-8"))); LAUF.append(os.path.splitext(os.path.basename(f))[0])
            except Exception: pass
    ausgabe(R, LAUF, zeilen=os.environ.get("ZIEL_ZEILEN", "1") == "1")
