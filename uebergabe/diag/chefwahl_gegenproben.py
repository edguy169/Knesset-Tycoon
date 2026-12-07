"""Gegenproben zur Vorsitzwahl (154, BJ) mit den Startdaten 2015. Je Fall das echte Feld, 400 Abstimmungen mit dem Zufall der Gruppen.
Abweichungen von den Startwerten stehen beim Fall (Stand zum echten Zeitpunkt). Aufruf: python3 uebergabe/diag/chefwahl_gegenproben.py"""
import sys, os, random, copy; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel, politiker as PO, beliebtheit as BL
s = spiel.neues_spiel(0)
def P(name, **kw):
    p = copy.deepcopy(PO.person(s, name)); p.update(kw); return p
def fall(titel, partei, feld, amt=None, bilanz=0.0, umfrage=0.0, n=400):
    for p in feld: p["partei"] = partei
    alt_b, alt_u = PO._sitz_bilanz, BL.umfrage_verlust
    PO._sitz_bilanz = lambda s_, pt: bilanz; BL.umfrage_verlust = lambda s_, pt: umfrage
    sieg = {}; erste = {p["name"]: 0.0 for p in feld}
    for i in range(n):
        w, ant = PO.vorsitzwahl(s, partei, feld, random.Random(i), amt=amt)
        sieg[w["name"]] = sieg.get(w["name"], 0) + 1
        for k, v in ant.items(): erste[k] += v / n
    PO._sitz_bilanz, BL.umfrage_verlust = alt_b, alt_u
    rat = partei in PO.rat(s)
    print(titel); print("   Sieger", ", ".join(f"{k.split()[-1]} {100 * v / n:.0f} %" for k, v in sorted(sieg.items(), key=lambda x: -x[1])),
                         "| " + ("Wert des Rats " if rat else "erste Runde ") + ", ".join(f"{k.split()[-1]} {v if rat else 100 * v:.0f}" for k, v in sorted(erste.items(), key=lambda x: -x[1])))
h = P("Isaac Herzog", bel=40)
fall("Awoda Juli 2017, Herzog im Amt und schwach (Beliebtheit 40, 8 Sitze in den Umfragen verloren), Gabbay nach einem Jahr als Minister Bekanntheit 60 (echt Gabbay, Herzog scheidet aus)",
     "Awoda", [h, P("Amir Peretz"), P("Avi Gabbay", bek=60), P("Erel Margalit"), P("Omer Bar-Lev")], amt=h, umfrage=8)
fall("Awoda Juli 2019, Nachfolge Gabbays (echt Peretz 47, Shaffir 27, Shmuli 26)", "Awoda", [P("Amir Peretz"), P("Stav Shaffir"), P("Itzik Shmuli")])
fall("Awoda Januar 2021, Nachfolge von Peretz, Michaeli als bekannte Abgeordnete mit Bekanntheit 60 (echt Michaeli 77 %)", "Awoda", [P("Merav Michaeli", bek=60, bel=55), P("Omer Bar-Lev"), P("Saleh Saad")])
n_ = P("Benjamin Netanyahu")
fall("Likud Dezember 2019, Netanyahu Ministerpräsident, 3 Sitze verloren (echt 72,5 zu 27,5)", "Likud", [n_, P("Gideon Sa'ar")], amt=n_, umfrage=3)
fall("Shas, der Rat (echt Deri bleibt)", "Shas", [P("Aryeh Deri"), P("David Azoulay"), P("Yaakov Margi")])
fall("UTJ, der Rat (echt Litzman bleibt)", "UTJ", [P("Yaakov Litzman"), P("Moshe Gafni"), P("Hanoch Zeibert")])
fall("Ra'am 2015 bis 2018, der Rat (echt Ghnaim bleibt)", "Ra'am", [P("Masud Ghnaim"), P("Mansour Abbas"), P("Ali Sallam")])
fall("Ra'am 2018, Ghnaim darf nach der Satzung nicht mehr antreten, Sallam als Bürgermeister bei Bekanntheit 55 (echt Abbas)", "Ra'am", [P("Mansour Abbas"), P("Ali Sallam", bek=55)])
