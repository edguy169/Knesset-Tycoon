"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 16:07 Uhr, Punkt 3). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/netanyahu_stoesse.py LAUF [ENDE JJJJ-MM-TT]
Schreibt jeden Stoß auf die Beliebtheit von Netanyahu mit, samt der Stelle im Code, die ihn auslöst, und zählt je Anlass die Summe
(der dauerhafte Teil ist ein Viertel davon). Dazu die Abnutzung im Amt und bei jeder Herausforderung der Wert, mit dem die eigene
Partei abstimmt. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel, beliebtheit as BL, politiker as PO
seed = int(sys.argv[1]); ende = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2026, 12, 28)
s = spiel.neues_spiel(seed); NAME = "Benjamin Netanyahu"; log = []; summe = {}; zahl = {}
alt = BL.stoss
def stoss(p, d):
    if p.get("name") == NAME and d:
        f = sys._getframe(1); kette = []
        while f is not None and len(kette) < 4:
            n = f.f_code.co_name
            if n not in ("stoss", "_bel", "_bel_recht", "<module>", "<lambda>"): kette.append(n)
            f = f.f_back
        k = " < ".join(kette[:2]) or "?"
        summe[k] = summe.get(k, 0.0) + d; zahl[k] = zahl.get(k, 0) + 1; log.append((s.datum.isoformat(), k, d))
    return alt(p, d)
BL.stoss = stoss
def ich(): return next((p for p in s.politiker if p["name"] == NAME), None)
p = ich(); print(seed, "Start Beliebtheit %.0f Ruhewert %.0f" % (p["bel"], p.get("ruhe", p["bel"])))
nh = 0
while s.datum < ende:
    spiel.woche(s); p = ich()
    hl = getattr(s, "herausf_log", [])
    for x in hl[nh:]:
        if x[4] == NAME and p is not None:
            bel_ = p["bel"] - p.get("ruhe_recht", 0.0) - p.get("stoss_recht", 0.0) + p.get("abnutzung", 0.0)
            print(seed, x[0], "Herausforderung durch", x[2], x[3], "| schwach", x[5], "| Beliebtheit Herausforderer %s, Netanyahu %s, in der Abstimmung %.0f (Ruhewert %.0f, Verfahren %.1f und %.1f, Abnutzung %.1f)" % (x[6], x[7], bel_, p.get("ruhe", 0), p.get("ruhe_recht", 0.0), p.get("stoss_recht", 0.0), p.get("abnutzung", 0.0)), "|", "Sturz" if x[8] else "hält", "| Feld", x[10], flush=True)
    nh = len(hl)
    if p is None or p.get("status") != "aktiv" or not p.get("chef"): break
p = ich()
print(seed, s.datum, "Ende. Beliebtheit %.0f Ruhewert %.0f Abnutzung %.1f Chef %s Status %s" % (p["bel"], p.get("ruhe", 0), p.get("abnutzung", 0.0), bool(p.get("chef")), p.get("status")) if p else "weg")
print(seed, "Stöße nach Anlass (Summe, Zahl):", {k: (round(v, 1), zahl[k]) for k, v in sorted(summe.items(), key=lambda x: x[1])})
print(seed, "Summe aller Stöße %.1f, dauerhaft ein Viertel %.1f, Abnutzung %.1f" % (sum(summe.values()), sum(summe.values()) / 4, -p.get("abnutzung", 0.0) if p else 0))
