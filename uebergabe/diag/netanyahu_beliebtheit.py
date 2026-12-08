"""Messskript zum Bericht v23 (8. Dezember 2026). Aufruf aus dem Hauptordner: PYTHONHASHSEED=0 python3 uebergabe/diag/netanyahu_beliebtheit.py LAUF [ENDE JJJJ-MM-TT]
Verfolgt Woche für Woche Beliebtheit, Ruhewert, den Teil aus Verfahren, Abnutzung und Amt von Netanyahu und zeigt jede Woche mit
einer Änderung ab 2 Punkten samt den Meldungen der Woche. Nur lesen."""
import sys, datetime; sys.path.insert(0, ".")
from kern import spiel
seed = int(sys.argv[1]); ende = datetime.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.date(2026, 12, 28)
s = spiel.neues_spiel(seed)
def ich(): return next((p for p in s.politiker if p["name"] == "Benjamin Netanyahu"), None)
p = ich(); alt = dict(bel=p["bel"], ruhe=p.get("ruhe", p["bel"])); n0 = len(s.chronik); summe = {}
print(seed, s.datum, "Start Beliebtheit %.0f Ruhewert %.0f" % (alt["bel"], alt["ruhe"]))
while s.datum < ende:
    spiel.woche(s); p = ich()
    if p is None or p.get("status") != "aktiv": print(seed, s.datum, "nicht mehr aktiv"); break
    neu = [x for d, x in s.chronik[n0:]]; n0 = len(s.chronik)
    d_bel = p["bel"] - alt["bel"]; d_ruhe = p.get("ruhe", p["bel"]) - alt["ruhe"]
    if abs(d_ruhe) >= 0.5:
        k = next((x.split(" (")[0][:40] for x in neu if "Netanyahu" in x), None) or next((x[:40] for x in neu if any(w in x for w in ("Knessetwahl", "Regierung", "Einsatz", "Waffenruhe", "Überfall", "Haushalt"))), "ohne Meldung")
        k = "".join(c for c in k if not c.isdigit())
        summe[k] = summe.get(k, 0.0) + d_ruhe
    if abs(d_bel) >= 2 or abs(d_ruhe) >= 2:
        print(seed, s.datum, "Beliebtheit %.0f (%+.0f) Ruhewert %.0f (%+.0f) Verfahren %.0f Abnutzung %.0f Amt %s Chef %s |" % (p["bel"], d_bel, p.get("ruhe", p["bel"]), d_ruhe, p.get("ruhe_recht", 0.0), p.get("abnutzung", 0.0), p.get("amt"), bool(p.get("chef"))),
              " ; ".join(x[:70] for x in neu if any(w in x for w in ("Netanyahu", "Knessetwahl", "Regierung ", "Einsatz", "Waffenruhe", "stürzt")))[:330], flush=True)
    alt = dict(bel=p["bel"], ruhe=p.get("ruhe", p["bel"]))
    if not p.get("chef"): print(seed, s.datum, "nicht mehr Chef"); break
print(seed, "Summe der Änderungen am Ruhewert nach Anlass:", {k: round(v, 1) for k, v in sorted(summe.items(), key=lambda x: x[1])})
