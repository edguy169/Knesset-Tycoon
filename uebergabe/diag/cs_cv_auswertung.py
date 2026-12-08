"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 13:53 Uhr). Aufruf: python3 uebergabe/diag/cs_cv_auswertung.py ORDNER
Liest die Ergebnisdateien eines Verlaufs und zeigt (1) wann Gantz, Bennett, Sa'ar gründen, gemessen am Beschluss der Neuwahl und am
Ereignis Listen, (2) Gantz und Yesh Atid beim Ereignis Listen und ob die gemeinsame Liste entsteht, (3) Netanyahu an der ersten Wahl
ab 2019 (Stand des Verfahrens, Regierung danach), (4) wie Netanyahu als Chef des Likud endet (Tod, Urteil, Sturz)."""
import sys, json, glob, os, datetime
D = datetime.date.fromisoformat
ordner = sys.argv[1]; R = {}
for f in sorted(glob.glob(os.path.join(ordner, "*.json")), key=lambda x: int(os.path.basename(x)[:-5])):
    R[int(os.path.basename(f)[:-5])] = json.load(open(f))
def erste_wahl(r): return next((w for w in r["wahlen"] if w >= "2016"), None)
print("== 1 und 2, Gründung und Ereignis Listen vor der ersten Wahl nach 2015 ==")
n_g = n_groesser = n_liste = n_deutlich = 0; ab_listen = []
for i, r in R.items():
    w1 = erste_wahl(r)
    if not w1: continue
    gr = [x for x in r.get("spaltungen", []) if x[:10] <= w1 and x[:4] >= "2016" and ("gründet" in x or "Streit um die Richtung" in x)]
    ls = [x for x in r.get("listen_staerke", []) if "2016" <= x[0] <= w1]
    le = ls[-1] if ls else None
    auf = [x[:10] for x in r.get("aufloesung", []) if x[:10] <= w1 and x[:4] >= "2016"]
    zeile = f"{i:2d} Wahl {w1} Auflösung {auf[-1] if auf else 'regulär   '} Listen {le[0] if le else '?'} |"
    for x in gr:
        tage = (D(le[0]) - D(x[:10])).days if le else None
        zeile += f" {x[:10]} {x[11:60]} ({tage} Tage vor Listen);"
        if "Gantz" in x and tage is not None: ab_listen.append(tage)
    if le:
        g = le[1].get("Partei Gantz"); y = le[1].get("Yesh Atid")
        if g is not None:
            n_g += 1
            if y is None or g > y: n_groesser += 1
            if y is None or g >= 1.3 * y: n_deutlich += 1
            gl = [L for L in le[2] if "Partei Gantz" in L]
            if any("Yesh Atid" in L for L in gl): n_liste += 1
            zeile += f" | Gantz {g} Yesh Atid {y} Listen {gl}"
    print(zeile[:330])
print(f"Gantz beim Ereignis Listen dabei in {n_g} Läufen, größer als Yesh Atid in {n_groesser}, mindestens 30 % größer in {n_deutlich}, gemeinsame Liste mit Yesh Atid in {n_liste}")
if ab_listen: print("Gantz gründet Tage vor dem Ereignis Listen:", sorted(ab_listen))
print("== 3, Netanyahu an der ersten Wahl ab 2019 ==")
zahl = {}
for i, r in R.items():
    w1 = next((w for w in r["wahlen"] if w >= "2019"), None)
    if not w1 or w1 >= "2021": continue
    def vor(liste, text="Netanyahu"): return [x for x in r.get(liste, []) if text in x and x[:10] <= w1]
    stand = "Anklage" if vor("anklagen") else "Ankündigung" if vor("ankuendigungen") else "Ermittlung" if vor("ermittlungen") else "nichts"
    if any("eingestellt" in x and "Netanyahu" in x and x[:10] <= w1 for x in r.get("verfahren", [])): stand = "eingestellt"
    if vor("urteile"): stand = "Urteil"
    reg = next((x for x in r.get("regierungen", []) if x[:10] == w1), "keine Regierung")
    weg = any(("stürzt Benjamin Netanyahu" in x or "Netanyahu" in x and "stirbt" in x) and x[:10] <= w1 for x in r.get("stuerze", []) + r.get("tode_chef", []))
    koal = reg.split("Regierung ")[-1].split(" (")[0]
    art = "keine" if reg == "keine Regierung" else ("Likud mit Mitte" if koal.startswith("Likud") and any(k in koal.split("+") for k in ("Yesh Atid", "YA", "Partei Gantz", "Awoda", "Zionistische Union", "ZU")) else "Likud ohne Mitte" if koal.startswith("Likud") else "Likud als Partner" if "Likud" in koal else "ohne Likud")
    k = (("ohne Netanyahu" if weg else stand), art); zahl[k] = zahl.get(k, 0) + 1
    print(f"{i:2d} {w1} {'ohne Netanyahu' if weg else stand:14s} {art:18s} {koal[:120]}")
for k in sorted(zahl): print("  ", k, zahl[k])
print("== 4, Ende von Netanyahu als Chef des Likud ==")
zahl = {}
for i, r in R.items():
    st = next((x for x in r.get("stuerze", []) if "stürzt Benjamin Netanyahu" in x), None)
    tod = next((x for x in r.get("tode_chef", []) if "Netanyahu" in x), None)
    ur = [x for x in r.get("urteile", []) if "Netanyahu" in x]
    sperre = next((x for x in ur if "gesperrt" in x), None)
    ende = min([x for x in (st, tod, sperre) if x], default=None)
    art = "bleibt bis 2026" if not ende else "Sturz" if ende is st else "Tod" if ende is tod else "Urteil oder Vergleich"
    zus = ""
    if ende and ende is st:
        wv = max([w for w in r["wahlen"] if w <= st[:10]], default="")
        ank = any("Netanyahu" in x and x[:10] <= st[:10] for x in r.get("anklagen", []) + r.get("ankuendigungen", []))
        tage = (D(st[:10]) - D(wv)).days if wv else 9999
        reg = next((x for x in r.get("regierungen", []) if x[:10] == wv), "")
        zus = ("nach Wahl ohne Amt" if tage <= 200 and not reg.split("Regierung ")[-1].startswith("Likud") else "nach Wahl im Amt" if tage <= 200 else "zwischen Wahlen") + (", unter Anklage oder Ankündigung" if ank else "")
    zahl[(art, zus)] = zahl.get((art, zus), 0) + 1
    print(f"{i:2d} {art:22s} {(ende or '')[:70]} {zus} | Urteile {[x[:10] + ' ' + ('Freispruch' if 'Freispruch' in x else 'Sperre') for x in ur]}")
for k in sorted(zahl): print("  ", k, zahl[k])
print("== 5, neue Parteien an ihrer ersten Wahl (CT) ==")
import re
for wer in ("Partei Bennett", "Partei Gantz", "Partei Sa'ar", "Partei Barak"):
    allein = []; liste = []; weg = 0
    for i, r in R.items():
        gr = next((x for x in r.get("spaltungen", []) if (wer.split()[-1] in x) and ("gründet" in x or "Streit um die Richtung" in x)), None)
        if not gr: continue
        e = next((x for x in r.get("wahl_ergebnisse", []) if x[:10] >= gr[:10]), None)
        if not e: continue
        teile = [t.strip() for t in e.split("Knessetwahl ")[1].split(", ")]
        t = next((t for t in teile if wer in t.rsplit(" ", 1)[0].split("+")), None)
        if not t: weg += 1; continue
        name, n = t.rsplit(" ", 1)
        (allein if name == wer else liste).append(int(n) if name == wer else (name, int(n)))
    print(f"{wer}: allein {sorted(allein)} | auf Listen {sorted(liste, key=lambda x: x[1])} | nicht im Ergebnis (unter der Hürde oder nicht angetreten) {weg}")
