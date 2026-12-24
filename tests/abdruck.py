"""Fingerabdruck der Rechnung ohne Spieler. Vergleicht Chronik, Sitze, Regierung und Zufallsstand nach N Wochen mit tests/abdruck.json.
python3 tests/abdruck.py [Wochen]           prüft
python3 tests/abdruck.py [Wochen] neu       schreibt neu (nur mit Entscheidung von Pascal)"""
import sys, os, json, hashlib, time, warnings
warnings.filterwarnings("ignore"); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel
n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
datei = os.path.join(os.path.dirname(os.path.abspath(__file__)), "abdruck.json")
alt = json.load(open(datei)) if os.path.exists(datei) else {}
ok = True
for k in (1, 2):
    t = time.time(); s = spiel.neues_spiel(k)
    for _ in range(n): spiel.woche(s)
    x = repr((s.chronik, sorted(s.sitze.items()), s.regierung.get("kopf"), s.regierung.get("koalition"), s.zufall.random()))
    h = hashlib.sha256(x.encode()).hexdigest()[:16]; key = f"{k}/{n}"
    print(key, h, len(s.chronik), "Meldungen", round(time.time() - t), "s", "" if key not in alt else ("gleich" if alt[key] == h else "ANDERS"))
    if key in alt and alt[key] != h: ok = False
    if "neu" in sys.argv: alt[key] = h
if "neu" in sys.argv: json.dump(alt, open(datei, "w"), indent=1)
sys.exit(0 if ok else 1)
