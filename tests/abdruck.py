"""Fingerabdruck der Rechnung ohne Spieler. Vergleicht Chronik, Sitze, Regierung und Zufallsstand nach N Wochen mit tests/abdruck.json.
python3 tests/abdruck.py [Wochen]           prüft
python3 tests/abdruck.py [Wochen] neu       schreibt neu (nur mit Entscheidung von Pascal)"""
import sys, os, json, hashlib, time, warnings
# Die Rechnung hängt an einigen Stellen an der Reihenfolge von Mengen, die Python je Prozess neu würfelt. Deshalb immer mit fester Reihenfolge
if os.environ.get("PYTHONHASHSEED") != "0" and "frei" not in sys.argv:
    os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable] + sys.argv)
warnings.filterwarnings("ignore"); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel, speichern
n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
datei = os.path.join(os.path.dirname(os.path.abspath(__file__)), "abdruck.json")
alt = json.load(open(datei)) if os.path.exists(datei) else {}
ok = True
for k in (1, 2):
    speichern.frisch()   # wie Partie.neu, jedes Spiel startet wie in einem frisch gestarteten Programm
    t = time.time(); s = spiel.neues_spiel(k)
    for _ in range(n): spiel.woche(s)
    x = repr((s.chronik, sorted(s.sitze.items()), s.regierung.get("kopf"), s.regierung.get("koalition"), s.zufall.random()))
    h = hashlib.sha256(x.encode()).hexdigest()[:16]; key = f"{k}/{n}"
    print(key, h, len(s.chronik), "Meldungen", round(time.time() - t), "s", "" if key not in alt else ("gleich" if alt[key] == h else "ANDERS"))
    if key in alt and alt[key] != h: ok = False
    if "neu" in sys.argv: alt[key] = h
if "neu" in sys.argv: json.dump(alt, open(datei, "w"), indent=1)
sys.exit(0 if ok else 1)
