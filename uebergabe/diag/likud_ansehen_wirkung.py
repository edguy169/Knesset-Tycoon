"""Messskript zum Bericht v23 (8. Dezember 2026, Antworten von 20:46 Uhr, Punkt 2). Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 python3 uebergabe/diag/likud_ansehen_wirkung.py LAUF
Misst in der letzten Woche vor der ersten Wahl ab 2019, was das Ansehen von Netanyahu den Likud kostet. Stimmenanteile im Land
(a) wie im Spiel, (b) Ansehen ohne den Teil aus Verfahren (Ermittlung, Ankündigung, Anklage), (c) Ansehen wie zum Start. Dazu die
Wirkung des abgeklungenen Ausgangswerts (alle Parteien auf dem Wert vom Start). Nur lesen, der Lauf endet danach."""
import sys, datetime, json; sys.path.insert(0, ".")
from kern import spiel, waehler as W
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed)
asc0 = dict(W.ASC_VERSATZ); n = next(p for p in s.politiker if p["name"] == "Benjamin Netanyahu"); bel0 = n["bel"]
while True:
    t = s.termine.get("knesset")
    if t and t.year >= 2019 and 0 < (t - s.datum).days <= 7: break
    spiel.woche(s)
    if s.datum.year > 2021: break
def bild():
    W.chefs_setzen(s); W.setze_listen({L: list(ps) for L, ps in W.LISTEN.items()})
    a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL)
    return {L: round(f * float(v), 1) for L, v in a.items() if f * float(v) >= 3.0}
n = next((p for p in s.politiker if p["name"] == "Benjamin Netanyahu"), None)
chef = bool(n and n.get("chef") and n.get("status") == "aktiv")
out = {"lauf": seed, "datum": str(s.datum), "netanyahu_chef": chef, "ansehen": round(n["bel"], 1) if n else None, "verfahren": round((n.get("ruhe_recht", 0.0) + n.get("stoss_recht", 0.0)), 1) if n else None, "start": round(bel0, 1)}
out["a"] = bild()
if chef:
    alt = n["bel"]
    n["bel"] = alt - (n.get("ruhe_recht", 0.0) + n.get("stoss_recht", 0.0)); out["b"] = bild()
    n["bel"] = bel0; out["c"] = bild()
    n["bel"] = alt
ver = dict(W.ASC_VERSATZ)
for p in list(W.ASC_VERSATZ):
    if p in asc0: W.ASC_VERSATZ[p] = asc0[p]
W.chefs_setzen(s); a, _ = W.anteile_land(); f = 100 * (1 - W.ANDERE_ANTEIL); out["d"] = {L: round(f * float(v), 1) for L, v in a.items() if f * float(v) >= 3.0}
print("##", json.dumps(out, ensure_ascii=False))
