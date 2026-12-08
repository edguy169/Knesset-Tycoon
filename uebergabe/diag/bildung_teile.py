"""Messskript aus dem Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/bildung_teile.py LAUF [weitere Angaben wie im Kopf der Schleife]"""
import sys, datetime, pickle; sys.path.insert(0, '.')
from kern import spiel
from kern.regierung import _V as V
seed = int(sys.argv[1]); bis = datetime.date(*map(int, sys.argv[2].split("-")))
s = spiel.neues_spiel(seed); alt = V.summe; log = {}
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    try:
        if r[0] > -900:
            prog = V.programm(f, halter, kopf) * V.tg(f, 0); ae = -5 * V.aerger_sitze(f, [q for q in combo if q != f]) * V.tg(f, 2)
            meine = [x for x, h in halter.items() if h == f]; sa = V.SITZE[f] / (sum(V.SITZE[x] for x in combo) or 1); gew = sum(V.GEWICHT[x] for x in meine if x in V.GEWICHT)
            if f == kopf: res = 5 * (gew + (V.KOPFG or 0) - sa * V.TOPF) * V.tg(f, 1) if V.KOPFG is not None else 0.0; bw = 0.0; gr = -sum(V.groll(kopf, q) for q in combo if q != kopf) / 4
            else: res = 5 * (gew - sa * V.TOPF) * V.tg(f, 1); bw = (V.BW[(f, kopf)] - V.BWMITTE) / 5; gr = -V.groll(f, kopf) / 4
            bwp = sum(V.BW[(f, q)] / 5 for q in combo if q not in (f, kopf) and V.BW[(f, q)] < 0)
            log[(s.datum.year, kopf, tuple(sorted(combo)), f, bool(V.SOND[0]), bool(tol))] = dict(summe=float(r[0]), prog=float(prog), aerger=float(ae), ressort=float(res), bw=float(bw), partner=float(bwp), groll=float(gr), meine=meine, gew=gew, sa=sa, sitze=V.SITZE.get(f), gesetz=str(gesetz)[:60], halter={k: v for k, v in halter.items() if isinstance(v, str)})
    except Exception as e: log[("fehler", repr(e)[:100])] = 1
    return r
V.summe = su
while s.datum < bis: spiel.woche(s)
print([str(d)[:10] + " " + x[:120] for d, x in s.chronik if x.startswith(("Regierung", "Keine Regierung"))])
pickle.dump(log, open(f"/tmp/bild2_{seed}.pkl", "wb")); print(len(log), [k for k in log if k[0] == "fehler"][:3], "KOPFG", V.KOPFG, "TOPF", V.TOPF, "Typgewichte Likud", [V.tg("Likud", i) for i in range(3)])
