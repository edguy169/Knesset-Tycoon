"""Messskript aus dem Bericht v23 (8. Dezember 2026). Versuche zur Erweiterung der Regierung mit den Summen aller Beteiligten, für Yisrael Beiteinu auch mit anderen Koalitionsgesetzen. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/erweiterung_versuche.py LAUF"""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, koalition as K
from kern.regierung import _V as V
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed); alt = V.summe; fang = {}
def su(f, kopf, combo, halter, gesetz, tol=(), tolq=()):
    r = alt(f, kopf, combo, halter, gesetz, tol, tolq)
    if an[0]:
        fang[(f, tuple(combo), str(gesetz))] = round(float(r[0]), 1)
        if f == kopf: halt[tuple(combo)] = (dict(halter), kopf)
    return r
V.summe = su; an = [False]; halt = {}; nv = K.nachverhandlung
def nvn(s_, erweitern=False, ohne=None):
    if not erweitern or ohne is not None: return nv(s_, erweitern, ohne)
    fang.clear(); an[0] = True
    try: r = nv(s_, erweitern, ohne)
    finally: an[0] = False
    koal = tuple(s_.regierung.get("koalition") or ()); zeilen = {}
    for (f, c, g), v in fang.items():
        neu = tuple(x for x in c if x not in koal)
        if len(neu) == 1: zeilen.setdefault(neu[0], {})[f + ("" if g == "None" else "*")] = v
    print(seed, s_.datum, "Erweiterung, Ergebnis", r, "| Koalition", koal, "| Zufriedenheit", {k: round(v) for k, v in (getattr(s_, "zufrieden", {}) or {}).items()})
    for n, d in zeilen.items(): print("     mit", n, "Gesetz", V.PRIO.get(n, [None])[0] if V.PRIO.get(n) else None, "| Summen (Stern mit Gesetz)", d)
    for c, (h, kopf) in list(halt.items()):
        neu = [x for x in c if x not in koal]
        if neu != ["YB"]: continue
        print("     Gesetze für YB nach Priorität:", V.PRIO.get("YB"))
        for g in (V.PRIO.get("YB") or [])[:6] + [None]:
            gz = ("YB", g) if g else None
            try: print("        ", g, "| Likud", round(float(alt(kopf, kopf, c, h, gz)[0]), 1), "| YB", round(float(alt("YB", kopf, c, h, gz)[0]), 1), "| Partner", {q: round(float(alt(q, kopf, c, h, gz)[0]), 1) for q in koal[1:]})
            except Exception as e: print("        ", g, "Fehler", repr(e)[:100])
    halt.clear()
    return r
K.nachverhandlung = nvn
while s.datum < datetime.date(2016, 4, 10):
    spiel.woche(s)
    if any(x.startswith("Knessetwahl") for d, x in s.chronik[-6:]) and s.datum.year >= 2016: break
print([str(d)[:10] + " " + x[:90] for d, x in s.chronik if "rweiterung" in x or "tritt in die Regierung" in x][:8])
