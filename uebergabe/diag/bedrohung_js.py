"""Warum steht die Bedrohung aus Judäa und Samaria über dem Wert des Docs (35 bei Aufklärung 70). Ein Lauf, je Halbjahr Basis, Reize
nach Auslöser, Rückhalt, Aufklärung, dazu Einsätze je Jahr. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/bedrohung_js.py Startwert Endjahr"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, land as LD
D = datetime.date
quellen = collections.Counter(); summen = collections.Counter(); _alt = LD.reiz_bedrohung
def _mit(s_, e, wert, rot=False, ausloeser=None):
    if e == "Judäa und Samaria":
        f = sys._getframe(1); k = ("rote Linie " if rot else "") + (str(ausloeser) if ausloeser else f.f_code.co_name); quellen[k] += 1; summen[k] += wert
    return _alt(s_, e, wert, rot, ausloeser)
LD.reiz_bedrohung = _mit
s = spiel.neues_spiel(int(sys.argv[1])); ende = D(int(sys.argv[2]), 12, 28); n = 0; rot_quellen = collections.Counter(); alt_n = 0; gesehen = set()
while s.datum < ende:
    spiel.woche(s); n += 1
    b = s.bedrohung["Judäa und Samaria"]
    for r in b["reize"]:
        if id(r) not in gesehen: gesehen.add(id(r)); rot_quellen[("rote Linie " if (len(r) > 1 and r[1]) else "Reiz ") + str(r[2] if len(r) > 2 else None)[:40] + f" {r[0]:.0f}"] += 1
    if n % 26 == 0:
        rote = LD.reize_summe(b["reize"], nur_rot=True); rueck = min(1.0, 0.5 + 0.5 * rote / 15)
        print(s.datum, f"Bedrohung {LD.bedrohung(s, 'Judäa und Samaria'):5.1f} Basis {b['basis']:5.1f} Reize {LD.reize_summe(b['reize']):5.1f} davon rote Linien {rote:5.1f} Rückhalt {rueck:.2f} Aufklärung {s.land['aufklaerung']:.0f} Lage Jerusalem {s.lage['Jerusalem']:.0f} Tel Aviv {s.lage['Tel Aviv-Jaffa']:.0f}")
print("Reize auf die Bedrohung nach Quelle (Zahl, Summe der Punkte):", [(k, n, round(summen[k])) for k, n in quellen.most_common(12)])
ch = [x for d, x in s.chronik]
print("Einsätze begonnen:", collections.Counter(d[:4] for d, x in s.chronik if "beginnt einen" in x and "Einsatz" in x))
print("   nach Ziel:", collections.Counter(x.split("Einsatz gegen ")[1].split(" ")[0] if "Einsatz gegen " in x else x[-30:] for d, x in s.chronik if "beginnt einen" in x and "Einsatz" in x).most_common(6))
print("Rote Linien:", collections.Counter(x[:50] for d, x in s.chronik if x.startswith("Rote Linie")).most_common(8))
print("Beispiel:", [d + " " + x[:110] for d, x in s.chronik if "beginnt einen" in x][:4])
