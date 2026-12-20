"""Folgeauftrag zu v60, Punkt 1. Woche für Woche ab 8 Wochen vor der Gründung der Partei Gantz bis zum Ereignis Listen, Anteile von Yesh Atid,
Partei Gantz und Likud im Land, Ausgangswert der Partei Gantz, Bekanntheit und Ansehen von Gantz, Bewerber um das Amt und deren Chance,
Knappheit, ob der Bonus für das Amt aktiv ist, dazu die Anteile ohne Bonus für das Amt. Nur lesen. Aufruf (Stand-Ordner):
PYTHONHASHSEED=0 python3 uebergabe/diag/gy_woche60.py SAAT"""
import os, sys, datetime, copy; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
def land():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); l, _ = W.anteile_land(); W.M.R = R_
    f = lambda n: round(100 * sum(v for L, v in l.items() if n in L.split("+")), 1)
    return f("Yesh Atid"), f("Partei Gantz"), f("Likud")
gegr = None; n = 0
while s.datum < datetime.date(2026, 1, 1):
    t = s.termine.get("knesset"); da = "Partei Gantz" in W.PARTEIEN
    if da and gegr is None: gegr = s.datum
    if gegr or (t and (t - s.datum).days <= 200 and s.datum.year >= 2018):
        b = land(); a0 = W.AMT_AKTIV[0]; W.AMT_AKTIV[0] = 0; o = land(); W.AMT_AKTIV[0] = a0
        k = MM.KANDIDATEN.get("Partei Gantz"); kand = [(p, round(c, 2)) for p, c in (W.AMT_KAND or [])][:4]
        print(s.datum, "bis Wahl", (t - s.datum).days // 7 if t else None, "| YA, Gantz, Likud", b, "ohne Amt", o, "| asc Gantz", round(W.PARTEI_ASC.get("Partei Gantz", 0), 2),
              "Kand", k[1:3] if k else None, "| Amt aktiv", round(float(W.AMT_AKTIV[0]), 2), "knapp", round(float(W.AMT_KNAPP[0]), 2), kand, flush=True)
        n += 1
    if gegr and t and (t - s.datum).days <= 49: break
    spiel.woche(s)
