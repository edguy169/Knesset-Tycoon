"""Nachtrag 1 zu Folgeauftrag zu v61, Punkt a. Zehut je Milieu in der Woche vor dem Ereignis Listen der ersten Wahl ab 2019 (das Thema wirkt
schon, Zehut hat sich noch nicht aufgelöst). Je Milieu Anteil von Zehut an allen Wählern, davon aus dem Flügel Nationalliberale und aus den
übrigen Flügeln (Thema und Lage), Größe des Flügels und Teil des Flügels, der Zehut wählt, je Anteil und zusammen. Nur lesen.
Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/zehut_rate62.py SAAT"""
import os, sys, datetime, copy, json; sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
import kern.modell as MM
s = spiel.neues_spiel(int(sys.argv[1]))
def mess():
    R_ = copy.deepcopy(getattr(W.M, "R", None)); l, _ = W.anteile_land(); R = W.M.R; out = {"datum": str(s.datum), "Zehut Land": round(100 * sum(v for L, v in l.items() if "Zehut" in L.split("+")), 3)}
    if "Zehut" not in W.PARTEIEN: return out
    j = W.PARTEIEN.index("Zehut")
    for m in W.ZEHUT_FL_ANTEIL:
        fl = [f["name"] for f in W.M.D["fluegel"][m]]; f = fl.index("Nationalliberale")
        gw = W.fl_gewicht(m)   # (Anteil, Flügel), Summe 1
        ges = nl = nl_tot = 0.0; q_an = {}
        for ai, an in enumerate(MM.ANT):
            g = MM.GRUPPEN.index((m, an)); sp = R["share_PF"][g]   # (Flügel, Partei)
            zf = (sp[:, j] / sp.sum(axis=1).clip(1e-12))[:gw.shape[1]]   # Teil jedes Flügels, der Zehut wählt
            ges += float((gw[ai] * zf).sum()); nl += float(gw[ai, f] * zf[f]); nl_tot += float(gw[ai, f]); q_an[an] = round(float(zf[f]), 3)
        out[m] = {"Zehut im Milieu": round(100 * ges, 2), "aus dem Flügel": round(100 * nl, 2), "aus übrigen Flügeln": round(100 * (ges - nl), 2),
                  "Größe Flügel": round(nl_tot, 4), "Teil des Flügels für Zehut": round(nl / max(nl_tot, 1e-9), 3), "je Anteil": q_an}
    W.M.R = R_; return out
while s.datum < datetime.date(2026, 1, 1):
    t = s.termine.get("knesset")
    if s.datum >= datetime.date(2016, 1, 1) and t and t.year >= 2019 and 49 < (t - s.datum).days <= 56 and "Zehut" in W.PARTEIEN:
        print("##" + json.dumps(mess(), ensure_ascii=False, default=float), flush=True); break
    spiel.woche(s)
