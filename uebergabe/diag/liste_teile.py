"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/liste_teile.py LAUF AB_DATUM BIS_DATUM "Partei A" "Partei B"
Zeigt bei jedem Ereignis Listen im Zeitraum für das Paar Summe (mit und ohne Fraktion), Auslöser, Gespräch, Beziehungswert, Lager,
Positionen und Achsgewichte. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, listenereignis as LE
B = LE.B; seed = int(sys.argv[1]); ab = datetime.date.fromisoformat(sys.argv[2]); bis = datetime.date.fromisoformat(sys.argv[3]); X, Y = sys.argv[4], sys.argv[5]
s = spiel.neues_spiel(seed); alt = B.ereignis
import os
# nur für Messungen, DIAG_POS="Ehud Barak:S=-30,F=-50" setzt Werte eines Politikers nach dem Start. Mehrere Partner mit Komma in B
for teil in filter(None, os.environ.get("DIAG_POS", "").split(";")):
    name, werte = teil.split(":")
    for q in s.politiker:
        if q["name"] == name:
            for w in werte.split(","): q["pos"][w.split("=")[0]] = float(w.split("=")[1])
            print("gesetzt", name, q["pos"])
def neu(sd, log=False):
    r = alt(sd, log=False)
    if s.datum >= ab:
        P = B.P
        print(seed, s.datum, "Stärke", {p: round(B.V[p], 1) for p in P if B.V[p] >= 2.5}, "| Listen", ["+".join(L) for L in r[0] if len(L) > 1], flush=True)
        for Yx in Y.split(","):
          if X in P and Yx in P:
            t = (X, Yx)
            for fr in (True, False):
                print("  ", "+".join(t), "Fraktion" if fr else "ohne Fraktion", "Summe", {x: round(B.summe(x, t, fr, None), 1) for x in t}, "voll", {x: round(B.summe(x, t, fr, None, voll=True), 1) for x in t})
            print("   Auslöser", {x: B.ausloeser(x, [y for y in t if y != x]) for x in t}, "| redet", B.redet(X, Yx), "| Beziehungswert", round(B.BW[(X, Yx)]), round(B.BW[(Yx, X)]), "| Lager", B.LAGER[(X, Yx)], "| Lagerwert %.2f" % B.lagerwert(X, Yx), "| Fall allein", {x: round(B.pfall(B.V[x], x), 2) for x in t})
            for x in t: print("   ", x, "Position", {a: round(B.POS[x][a]) for a in "SNRWF"}, "Gewichte", {a: B.w(x, a) for a in "SNRWF"}, "Typ", B.TYP.get(x), "Chef", B.CH[x]["name"], B.CH[x]["typ"], "Ziele", B.ZIEL.get(x))
    return r
B.ereignis = neu
while s.datum < bis: spiel.woche(s)
