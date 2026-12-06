"""Diagnose (Folgeauftrag zu v16, Z b). Woher die Beliebtheit eines Politikers kommt. Jeder Stoß wird mit der Funktion verbucht, die ihn
auslöst, dazu der Rest je Woche (Umfragen nach 91 und 104, Rückkehr zum Ruhewert, Abnutzung im Amt).
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/beliebtheit_quellen.py LAUF [NAME]"""
import sys, datetime, json, collections, inspect; sys.path.insert(0, '.')
from kern import spiel, beliebtheit as BL
name = sys.argv[2] if len(sys.argv) > 2 else "Benjamin Netanyahu"
s = spiel.neues_spiel(int(sys.argv[1])); n = next(q for q in s.politiker if q["name"] == name)
buch = collections.Counter(); alt = BL.stoss
def st(p, d):
    if p is n:
        f = inspect.stack()[1]; g = inspect.stack()[2]
        if f.function == "_bel":
            z = (g.code_context or [""])[0]
            k = next((t for t in ("Fehltritt", "gute Tat", "eingestellt", "Freispruch", "Anklage", "Ermittlung") if t in z), "Ereignis") + " (personen.py)"
        else: k = f"{f.function} ({f.filename.split('/')[-1]})"
        buch[k] += d
    return alt(p, d)
BL.stoss = st
_um = BL.umfrage
def um(s_):
    r0 = n.get("ruhe", n["bel"]); x = _um(s_); buch["Umfragen nach 91 und 104 (ganz im Ruhewert)"] += (n.get("ruhe", n["bel"]) - r0) * 4; return x
BL.umfrage = um
for m in list(sys.modules.values()):
    if getattr(m, "__name__", "").startswith("kern.") and getattr(m, "stoss", None) is alt: m.stoss = st
verlauf = []; ruhe0 = None; tief = [999, None]
while s.datum < datetime.date(2026, 12, 28):
    b0, r0 = n["bel"], n.get("ruhe", n["bel"]); k0 = sum(buch.values())
    if ruhe0 is None: ruhe0 = r0
    spiel.woche(s)
    dk = sum(buch.values()) - k0; dr = n.get("ruhe", n["bel"]) - r0
    buch["Rest des Ruhewerts (Abnutzung im Amt, Grenzen)"] += (dr - dk / 4) * 4
    if s.datum.year >= 2019 and n["ruhe"] < tief[0]: tief[0] = n["ruhe"]; tief[1] = (str(s.datum), dict(buch))
    if s.datum.month == 1 and s.datum.day <= 7: verlauf.append((s.datum.year, round(n["bel"]), round(n.get("ruhe", 0)), n.get("amt")))
print("##" + json.dumps({"lauf": int(sys.argv[1]), "ruhe_start": ruhe0, "ruhe_ende": round(n.get("ruhe", 0), 1), "verlauf": verlauf,
                         "einheit": "Punkte Ruhewert mal 4, also wie ein gewöhnlicher Stoß", "tief": [round(tief[0], 1), tief[1][0]],
                         "bis_tief": {k: round(v / 4, 1) for k, v in sorted(tief[1][1].items(), key=lambda x: x[1]) if abs(v) >= 0.4},
                         "wahlen": [str(d) + " " + x[12:60] for d, x in s.chronik if x.startswith("Knessetwahl")][:9]}, ensure_ascii=False))
