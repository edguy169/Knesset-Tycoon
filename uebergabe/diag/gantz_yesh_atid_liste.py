"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/gantz_yesh_atid_liste.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, waehler as W, listenereignis as LE
B = LE.B; seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); alt = B.ereignis
def neu(sd, log=False):
    r = alt(sd, log=False)
    if s.datum >= datetime.date(2018, 7, 1):
        P = B.P; G = "Partei Gantz"; Y = "Yesh Atid"
        print(seed, s.datum, "Stärke", {p: round(B.V[p], 1) for p in P if B.V[p] >= 3.0}, "| Ergebnis", ["+".join(L) for L in r[0] if len(L) > 1], flush=True)
        if G not in P: print("   keine Partei Gantz"); return r
        # wer führt das Lager B, bei den Wählern (letzte Umfragen) und in der Verhandlung (Stärken beim Ereignis Listen)
        try:
            B.pol_lager(G); c1, c2, ko = B._BC[("__pol__",)]
            print("   Wähler rechnen mit Lagern", dict(W.AMT_LAGER), "| Chance", [(k, round(c, 2)) for k, c in W.AMT_KAND[:5]], "| Verhandlung, Führende", c1, c2, "| Lager", {x: B.pol_lager(x) for x in P if B.V[x] >= 3}, flush=True)
        except Exception as e: print("   Lager Fehler", repr(e)[:150])
        for c in ([G, Y], [Y, G], [G, Y, "Awoda"], [G, "Awoda"], [G, "Kulanu"]):
            if not all(x in P for x in c): continue
            t = tuple(c)
            try:
                for fr in (True, False):
                    su = {x: round(B.summe(x, t, fr, None), 1) for x in c}; sv = {x: round(B.summe(x, t, fr, None, voll=True), 1) for x in c}
                    au = {x: B.ausloeser(x, [y for y in c if y != x]) for x in c}; ges, eig = B.listenstimmen(c)
                    pr = B.prang(ges, [B.V[x] for x in P if x not in c])
                    print("  ", "+".join(c), "Fraktion" if fr else "ohne Fraktion", "| Summe", su, "| voll", sv, "| Auslöser", au, "| Stimmen %.1f" % ges, "| Chance Platz 1 %.2f, unter zwei %.2f" % pr, "| Chance zu regieren %.2f" % (B.chance_reg(t) if B.BLOCKCHANCE else B.pregier(t)), "| Chefs", {x: (B.CH[x]["name"].split()[-1], B.CH[x]["typ"]) for x in c}, "| redet", B.redet(c[0], c[1]), "BW", round(B.BW[(c[0], c[1])]), "Groll", round(B.groll(c[0], c[1])), round(B.groll(c[1], c[0])))
            except Exception as e: print("  ", c, "Fehler", repr(e)[:200])
            if len(c) == 2:
                # Zerlegung der Summe je Partei, Sitze, Amt, Spitze
                try:
                    al = B.sitze([[x] for x in P if x not in t] + [[x] for x in t])[0]; mi = B.sitze([[x] for x in P if x not in t] + [list(t)])[0]
                    ges, eig = B.listenstimmen(t); lei = max(t, key=lambda x: B.V[x])
                    def kand(Lx): return B.prang(B.listenstimmen(list(Lx))[0], [B.V[x] for x in P if x not in Lx])[1]
                    for x in t:
                        ant = eig[x] / sum(eig.values())
                        print("     Teile", x, "Sitze allein %.1f, mit %.1f mal Anteil %.2f, Gewicht Sitze %.1f" % (al[(x,)], mi[t], ant, B.tg(x, 2)), "| Leiter", lei, "| in CAND", x in B.CAND,
                              "| unter zwei mit %.2f, allein %.2f" % (kand(t), kand((x,))), "| regieren mit %.2f (Leiter %.2f), allein %.2f" % (B.bchance(t, x), B.bchance(t, lei), B.bchance((x,), x)),
                              "| Gewicht Amt %.1f" % (3 if B.CH[x]["typ"] == "Egoist" else B.tg(x, 1)), "| Fall allein %.2f" % B.pfall(B.V[x], x), flush=True)
                except Exception as e: print("     Teile Fehler", repr(e)[:200])
    return r
B.ereignis = neu
n0 = 1
while s.datum < datetime.date(2020, 1, 1):
    spiel.woche(s)
    n = sum(1 for d, x in s.chronik if x.startswith("Knessetwahl"))
    if n > n0 and s.datum.year >= 2019: print(seed, s.datum, [x for d, x in s.chronik if x.startswith("Knessetwahl")][-1][12:250]); break
    n0 = max(n0, n)
