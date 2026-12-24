"""Folgeauftrag zu v65, Punkt 1 c. Regierungsbildung 2015 in einem Lauf, Summen je Teil für Likud, Union und dritte Partner in den
Optionen rechts, mit Union und Yisrael Beiteinu und mit Union und Kulanu, dazu Groll und rote Linie. Nur gelesen (eigener Aufruf vor der Bildung).
Aufruf PYTHONHASHSEED=0 python3 uebergabe/diag/union2015_66.py LAUF"""
import sys, os
sys.path.insert(0, os.getcwd())
from kern import spiel, regierung as RG
V = RG._V; b0 = RG.bilden; fertig = [0]
def teile(f, kopf, combo, halter, gesetz):
    r = {}; alt = V.summe
    s0 = V.summe(f, kopf, combo, halter, gesetz)[0]
    r["Summe"] = s0
    r["Programm"] = V.programm(f, halter, kopf) * V.tg(f, 0)
    r["Ärger"] = -5 * V.aerger_sitze(f, [q for q in combo if q != f]) * V.tg(f, 2)
    if f != kopf:
        r["Groll"] = -V.groll(f, kopf) / 4; b = V.BW[(f, kopf)] - V.BWMITTE; r["Beziehung"] = b / 5 if b < 0 else b / 10
        r["Partner"] = sum(V.BW[(f, q)] / 5 for q in combo if q not in (f, kopf) and V.BW[(f, q)] < 0)
        r["Wille"] = {"Klientel": 20, "Brücke": 20, "Programm": 0, "Personen": 0, "Protest": -20}[V.TYP[V.HAUPT[f]]] + {"Karrierist": 10, "Strippenzieher": 5, "Loyalist": 0, "Egoist": 0, "Überzeugter": -5, "Volkstribun": -10}[V.CH[f]["typ"]]
    r["Rest (Lager, Umfrage, Ämter)"] = s0 - sum(v for k, v in r.items() if k != "Summe")
    return {k: round(float(v), 1) for k, v in r.items()}
def bilden(seed, s=None):
    if s is not None and not fertig[0]:
        fertig[0] = 1; alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN
        try:
            V._BWC[0] = {}; RG._bewertung(s)
            print("Sitze", {f: n for f, n in V.SITZE.items() if n}, "Umfrage", dict(V.UMFRAGE_SITZE))
            for f, g in (("YB", "Likud"), ("Likud", "YB"), ("ZU", "Likud"), ("Likud", "ZU"), ("Kulanu", "Likud")): print("Groll", f, g, round(float(V.groll(f, g)), 1), "BW", round(float(V.BW[(f, g)]), 1), "Lager", V.LAGER[(f, g)], "Typ", V.CH[f]["typ"], V.CH[f]["anteil"])
            for c in (("Likud", "Kulanu", "JH", "Shas", "UTJ"), ("Likud", "ZU", "YB"), ("Likud", "ZU", "Kulanu")):
                ang = V.standardangebot("Likud", c); print("==", c, "rote Linie", V.rote_linie(c), "Gesetz", ang["gesetz"])
                for f in c: print("   ", f, teile(f, "Likud", c, ang["halter"], ang["gesetz"]), "Ressorts", [r for r, h in ang["halter"].items() if h == f])
        finally: sys.argv = alt; V._MARKS = None; V._ANG.clear(); V._MIN.clear()
    return b0(seed, s)
RG.bilden = bilden
s = spiel.neues_spiel(int(sys.argv[1]))
while not s.regierung.get("ab") and not fertig[0] and s.datum.year < 2016: spiel.woche(s)
print("Ergebnis", s.regierung.get("koalition"))
