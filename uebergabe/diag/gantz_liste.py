"""Wie stark wäre eine Partei Gantz Ende 2018, allein und auf einer gemeinsamen Liste mit Yesh Atid (und Kulanu), gegen den Likud.
Probeumfrage des Spiels, die Probepartei wird für die Rechnung auf die Liste des Partners gesetzt (Gantz an der Spitze).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_liste.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1]))
g = next(p for p in s.politiker if p["name"] == "Benny Gantz")
while s.datum < D(2018, 12, 3): spiel.woche(s)
print("Stand", s.datum, "Gantz", g.get("partei"), "Bekanntheit", g["bek"], "Beliebtheit", round(g["bel"]), "| Listen", {L: ps for L, ps in s.listen.items() if len(ps) > 1})
ls_ = {L: list(ps) for L, ps in s.listen.items()}
alt_setze, alt_ant = W.setze_listen, W.anteile_land
def messen(partner, amt):
    fang = {}
    def setze(listen):
        if "__probe__" in listen and partner:
            L2 = {L: list(ps) for L, ps in listen.items() if L != "__probe__" and not any(p in partner for p in ps)}
            L2["__gemeinsam__"] = ["__probe__"] + [p for L, ps in listen.items() for p in ps if p in partner]
            for L, ps in listen.items():
                rest = [p for p in ps if p not in partner]
                if L != "__probe__" and any(p in partner for p in ps) and rest: L2[L] = rest
            return alt_setze(L2)
        return alt_setze(listen)
    def ant(*a, **k):
        r = alt_ant(*a, **k)
        if "__probe__" in W.PARTEIEN and "a" not in fang: fang["a"] = dict(r[0])
        return r
    akt = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 1.0 if amt else W.AMT_ZWISCHEN
    W.setze_listen, W.anteile_land = setze, ant
    try: W.probeumfrage(g["pos"], PO.ziele_aus_chef(g), (g["name"], g["bek"], g["bel"], g["milieu"]), None, (), ls_)
    finally: W.setze_listen, W.anteile_land = alt_setze, alt_ant; W.AMT_AKTIV[0] = akt
    a = fang["a"]; f = 120 * (1 - W.ANDERE_ANTEIL)
    name = "__gemeinsam__" if partner else "__probe__"
    top = sorted(((round(f * v, 1), L) for L, v in a.items()), reverse=True)[:5]
    print(f"{'allein' if not partner else 'Liste mit ' + '+'.join(partner):32s} {'Wahlkampf' if amt else 'zwischen den Wahlen'}: Liste Gantz {f * a.get(name, 0):5.1f} Sitze | größte", top)
for partner in ((), ("Yesh Atid",), ("Yesh Atid", "Kulanu")):
    for amt in (False, True): messen(partner, amt)
a, _ = W.anteile_land(); f = 120 * (1 - W.ANDERE_ANTEIL)
print("ohne Gantz:", sorted(((round(f * v, 1), L) for L, v in a.items()), reverse=True)[:6])
