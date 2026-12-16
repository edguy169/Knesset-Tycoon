"""Nachtrag 2 zu v44, Punkt 1 b. Alle Stöße auf die Beliebtheit eines Politikers mit Quelle (Aufrufer), Datum, Stoß und Wert danach.
Aufruf (im Stand-Ordner) bel_stoss.py LAUF [NAME] [BIS]"""
import os, sys, datetime, traceback, collections
sys.path.insert(0, os.getcwd())
from kern import spiel, beliebtheit as B
lauf = int(sys.argv[1]); name = sys.argv[2] if len(sys.argv) > 2 else "Benjamin Netanyahu"
bis = datetime.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else datetime.date(2022, 12, 31)
s = spiel.neues_spiel(lauf + int(os.environ.get("KT_SAAT_VERSATZ") or 0))
alt = B.stoss; SUM = collections.Counter()
def st(p, d):
    if p.get("name") == name:
        fr = traceback.extract_stack()[-3:-1]
        q = " < ".join(f"{os.path.basename(f.filename)}:{f.name}" for f in reversed(fr))
        b0 = p["bel"]; alt(p, d); SUM[q] += p["bel"] - b0
        print(s.datum, f"{d:+.1f}", f"{b0:.1f}->{p['bel']:.1f}", "Ruhe", round(p.get("ruhe", 0), 1), q, flush=True)
    else: alt(p, d)
B.stoss = st
def hull(fn, tag):
    def f(*a, **k):
        q = next((x for x in s.politiker if x.get("name") == name), None)
        b0, r0 = (q["bel"], q.get("ruhe", q["bel"])) if q else (0, 0)
        out = fn(*a, **k)
        if q: SUM[tag + " (Wert)"] += q["bel"] - b0; SUM[tag + " (Ruhewert)"] += q.get("ruhe", q["bel"]) - r0
        return out
    return f
B.umfrage = hull(B.umfrage, "Umfragen in den Ruhewert (Entscheidung H)")
B.woche = hull(B.woche, "Woche, Rückkehr, Abnutzung, Bilanz und Stöße darin")
import kern.personen as PE, kern.kommunal as KO
for stich in ("2016-12-31", "2018-12-31", "2020-12-31", "2022-12-31"):
    d_ = datetime.date.fromisoformat(stich)
    if d_ > bis: break
    while s.datum < d_: spiel.woche(s)
    q = next((x for x in s.politiker if x.get("name") == name), None)
    print("STAND", stich, "Wert", round(q["bel"], 1), "Ruhewert", round(q.get("ruhe", 0), 1), "Abnutzung", round(q.get("abnutzung", 0), 1), {k: round(v, 1) for k, v in SUM.items()}, flush=True)
