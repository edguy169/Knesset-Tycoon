"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/otzma_liste_2019.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W, listenereignis as LE
B = LE.B; seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); alt = B.ereignis
def neu(sd, log=False):
    r = alt(sd, log=(s.datum.year >= 2019))
    if s.datum.year >= 2019:
        P = B.P; print(seed, s.datum, "Parteien", {p: round(B.V[p], 1) for p in P if B.V[p] >= 0.8}, flush=True)
        print("  Ergebnis", ["+".join(L) for L in r[0] if len(L) > 1], "| alte Listen", B.ALT_LISTEN)
        for p_, q_ in (("Otzma", "Tkuma"), ("Otzma", "Jüdisches Heim"), ("Otzma", "Yachad"), ("Yachad", "Tkuma"), ("Yachad", "Jüdisches Heim"), ("Tkuma", "Jüdisches Heim")):
            if p_ in P and q_ in P: print("    ", p_, q_, "Lagerwert", round(B.lagerwert(p_, q_), 2), "Lager", B.LAGER[(p_, q_)], "redet", B.redet(p_, q_), "BW", round(B.BW[(p_, q_)]), "Groll", round(B.groll(p_, q_)), round(B.groll(q_, p_)))
        for p_ in ("Otzma", "Tkuma", "Jüdisches Heim", "Yachad"):
            if p_ in P: print("    ", p_, "%.1f" % B.V[p_], "Wähler", {m[:12]: round(v, 2) for m, v in B.WZ[B.WZK[p_]].items() if v >= 0.03}, "Scheitern", round(B.pfall(B.V[p_], p_), 2), "Typ", B.TYP[p_], B.CH[p_]["name"], B.CH[p_]["typ"])
        for cand in (["Jüdisches Heim", "Tkuma", "Otzma", "Yachad"], ["Jüdisches Heim", "Tkuma", "Otzma"], ["Tkuma", "Otzma"], ["Tkuma", "Otzma", "Yachad"], ["Jüdisches Heim", "Tkuma"], ["Otzma", "Yachad"]):
            c = [p for p in cand if p in P]
            if len(c) < 2: continue
            t = tuple(c)
            try:
                su = {x: round(B.summe(x, t, True, None), 1) for x in c}; sv = {x: round(B.summe(x, t, True, None, voll=True), 1) for x in c}
                au = {x: B.ausloeser(x, [y for y in c if y != x]) for x in c}
                ges, eig = B.listenstimmen(c)
                print("  ", "+".join(c), "| Summe (nur Kosten)", su, "| voll", sv, "| Auslöser", au, "| Konflikt", B.konflikt(c), "| Stimmen der Liste %.1f" % ges, "statt Summe %.1f" % sum(B.V[x] for x in c), "| Scheitern", round(B.pfall(ges), 2), "| Verdrussfaktor", round(B._verdruss_faktor(c), 2))
            except Exception as e: print("  ", c, "Fehler", repr(e)[:200])
    return r
B.ereignis = neu
n0 = 1
while s.datum < datetime.date(2020, 1, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > n0 and s.datum.year >= 2019: print(seed, s.datum, [x for d, x in s.chronik if x.startswith("Knessetwahl")][-1][12:250]); break
    n0 = max(n0, n)
