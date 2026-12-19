"""Folgeauftrag zu v55, Punkt 2 a. Erste Bildung 2015 wie test_spiel_2015. Je Option (rechte Koalition, Likud mit ZU und Kulanu, Likud mit
ZU und YB) Summe jeder Partei, Ärger der Wähler (aerger_sitze mal Gewicht wie in summe), Lager (LAGER, lagerwert) und Beziehungswert.
Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 KT_AUS=wahltag python3 uebergabe/diag/bildung55_teile.py LAUF"""
import sys; sys.path.insert(0, ".")
import kern.regierung as RG
V = RG._V; bOrig = RG.bilden; fertig = [False]
OPT = [("Likud", "Kulanu", "JH", "Shas", "UTJ"), ("Likud", "ZU", "Kulanu"), ("Likud", "ZU", "YB")]
def bilden2(seed, s=None):
    if s is not None and not fertig[0]:
        alt = sys.argv; sys.argv = ["vtest.py", "1"] + RG.REGELN; RG._bewertung(s)
        try:
            V._MARKS = None; V._ANG.clear(); V._BWC[0] = {}; V.sondierung()
            A = sys.modules["abgeleitet"]
            for c in OPT:
                h = V.verteilen("Likud", c[1:], {f: 1 for f in c}, {})
                zeile = []
                for f in c:
                    su = V.summe(f, "Likud", c, h, None)
                    ae = -5 * V.aerger_sitze(f, [q for q in c if q != f]) * V.tg(f, 2)
                    lw = A.lagerwert(f, "Likud") if f != "Likud" else 0.0
                    zeile.append(f"{f} Summe {float(su[0]):.1f} Ärger {float(ae):.1f} Lager {V.LAGER.get((f, 'Likud'))} Lagerwert {float(lw):.2f} BW {float(V.BW.get((f, 'Likud'), 0)):.1f}")
                print("##", "+".join(c), " | ".join(zeile), flush=True)
                # Ärger des Likud je Milieu, getrennt nach Verhältnis der Milieus (Identität) und Sache
                zs = A.WZ[V.FRAKTIONEN["Likud"][2]]; idt = {}; sa = {}
                for q in c[1:]:
                    zq = A.WZ[V.FRAKTIONEN[q][2]]
                    for m in V.MIL:
                        r = sum(zq[n] * V.REL[m][n] for n in V.MIL)
                        if r < 0: idt[m] = idt.get(m, 0) - 5 * zs[m] * (-r) * V.PAR["ALPHA"] * V.SITZE["Likud"] * V.tg("Likud", 2)
                        sach = sum(lvl * (1.0 if max(lo - V.POS[V.HAUPT[q]][a_], V.POS[V.HAUPT[q]][a_] - hi, 0) > 0 else 0.0) for a_, (lo, hi, lvl) in V.SPAN[m].items() if lvl)
                        sa[m] = sa.get(m, 0) - 5 * zs[m] * sach * V.PAR["ALPHA"] * V.SITZE["Likud"] * V.tg("Likud", 2)
                print("   Likud Ärger je Milieu, Identität", {m: round(v, 1) for m, v in idt.items() if abs(v) > 0.05}, "Sache", {m: round(v, 1) for m, v in sa.items() if abs(v) > 0.05}, "Wähler", {m: round(zs[m], 3) for m in V.MIL if zs[m] > 0.01}, flush=True)
        except Exception as e: print("Fehler", repr(e))
        finally: sys.argv = alt; V._MARKS = None; V._ANG.clear()
        fertig[0] = True
    return bOrig(seed, s)
RG.bilden = bilden2
from kern import spiel
if hasattr(spiel, "regierung"): spiel.regierung.bilden = bilden2
s = spiel.neues_spiel(int(sys.argv[1]))
while not fertig[0] and s.datum.year == 2015: spiel.woche(s)
