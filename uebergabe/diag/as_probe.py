"""Entscheidung AS, Hebel messen. Wie stark wäre eine Partei Gantz Ende 2018 allein, wenn sie im Lager gegen den Likud einen Teil c der
Aussicht auf das Amt bekäme (die übrigen Listen des Lagers behalten 1 minus c nach ihren Sitzen). Probeumfrage des Spiels im Wahlkampf.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/as_probe.py Startwert"""
import sys, os, datetime, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W, politiker as PO
D = datetime.date
s = spiel.neues_spiel(int(sys.argv[1]))
g = next(p for p in s.politiker if p["name"] == "Benny Gantz")
while s.datum < D(2018, 12, 3) and not g.get("partei"): spiel.woche(s)
print("Stand", s.datum, "Gantz", g.get("partei"), "Bekanntheit", g["bek"], "Beliebtheit", round(g["bel"]))
print("Chancen heute", [(p, round(c, 2)) for p, c in W.AMT_KAND], "Lager", dict(W.AMT_LAGER), "Knappheit", round(W.AMT_KNAPP[0], 2))
if g.get("partei"):
    # schon gegründet: 8 Wochen weiter, dann die Wahlabsicht (mit vollem Bonus für das Amt) mit Anteil c der Aussicht für seine Partei
    for _ in range(8): spiel.woche(s)
    P = g["partei"]; L = next(L for L, ps in s.listen.items() if P in ps); ls_ = s.listen
    kopf_lager = {ls_[L_][0]: lg for L_, lg in W.AMT_LAGER.items() if L_ in ls_}
    print("nach 8 Wochen", s.datum, "Liste", L, ls_[L], "Lager", W.AMT_LAGER.get(L), "Chancen", [(p, round(c, 2)) for p, c in W.AMT_KAND])
    alt_mat = W.amt_matrix
    for c in (None, 0.0, 0.2, 0.4, 0.6, 0.8):
        def mat():
            Z = alt_mat()
            if c is None: return Z
            for p, lg in kopf_lager.items():
                if lg == "B" and p in W.PARTEIEN and p != P: Z[:, W.PARTEIEN.index(p)] *= (1 - c)
            j = W.PARTEIEN.index(P); geht = (W.V["rel"][:, j] >= 0) & W.V["ok_any"][:, j]
            gew = np.array([{"prag": 1.0, "prinz": 0.5, "kompr": 0.25}[a] for m, a in W.GRUPPEN])
            Z[:, j] = np.where(geht, W.AMT_BETA * W.AMT_KNAPP[0] * c, 0.0) * gew
            return Z
        R_alt, akt = W.M.R, W.AMT_AKTIV[0]
        try:
            W.amt_matrix = mat; W.AMT_AKTIV[0] = 1.0; a, _ = W.anteile_land()
        finally: W.amt_matrix = alt_mat; W.AMT_AKTIV[0] = akt; W.M.R = R_alt
        f = 120 * (1 - W.ANDERE_ANTEIL)
        print(f"Anteil an der Aussicht {c}: {L} {f * a.get(L, 0):5.1f} Sitze | größte", sorted(((round(f * v, 1), L_) for L_, v in a.items()), reverse=True)[:6])
    sys.exit()

ls_ = {L: list(ps) for L, ps in s.listen.items()}
kopf_lager = {ls_[L][0]: lg for L, lg in W.AMT_LAGER.items() if L in ls_}
alt_ant, alt_mat = W.anteile_land, W.amt_matrix
def messen(c):
    fang = {}
    def ant(*a, **k):
        r = alt_ant(*a, **k)
        if "__probe__" in W.PARTEIEN and "a" not in fang: fang["a"] = dict(r[0])
        return r
    def mat():
        Z = alt_mat()
        if "__probe__" in W.PARTEIEN and c > 0:
            for p, lg in kopf_lager.items():
                if lg == "B" and p in W.PARTEIEN: Z[:, W.PARTEIEN.index(p)] *= (1 - c)
            j = W.PARTEIEN.index("__probe__"); geht = (W.V["rel"][:, j] >= 0) & W.V["ok_any"][:, j]
            Z[:, j] = np.where(geht, W.AMT_BETA * W.AMT_KNAPP[0] * c, 0.0)
            if "amt_anteil" not in W._os_aus():
                gew = np.array([{"prag": 1.0, "prinz": 0.5, "kompr": 0.25}[a] for m, a in W.GRUPPEN]); Z[:, j] *= gew
        return Z
    akt = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 1.0; W.anteile_land, W.amt_matrix = ant, mat
    try: W.probeumfrage(g["pos"], PO.ziele_aus_chef(g), (g["name"], g["bek"], g["bel"], g["milieu"]), None, (), ls_)
    finally: W.anteile_land, W.amt_matrix = alt_ant, alt_mat; W.AMT_AKTIV[0] = akt
    a = fang["a"]; f = 120 * (1 - W.ANDERE_ANTEIL)
    print(f"Anteil an der Aussicht {c:.1f}: Gantz {f * a.get('__probe__', 0):5.1f} Sitze | größte", sorted(((round(f * v, 1), L) for L, v in a.items()), reverse=True)[:6])
for c in (0.0, 0.2, 0.4, 0.6, 0.8): messen(c)
