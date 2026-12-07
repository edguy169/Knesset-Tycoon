"""Folgeauftrag zu v22, BL. Jede Entscheidung über die Antwort auf einen Angriff in einem Lauf, mit Ziel, Anlass, Antwort und der
Partei, die entscheidet. Aufruf: python3 uebergabe/diag/anlass_verteilung.py Startwert [Jahr=2023]   (gibt Zeilen mit ## aus)"""
import sys, os, datetime, re, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kern import spiel
sd = int(sys.argv[1]); bis = datetime.date(int(sys.argv[2]) if len(sys.argv) > 2 else 2023, 1, 1); s = spiel.neues_spiel(sd)
while s.datum < bis: spiel.woche(s)
for d, x in s.chronik:
    m = re.search(r"^(\S+) hält sich nach dem Angriff \((.+), Anlass (\d+)\) zurück", x)
    if m: print("##" + json.dumps([sd, str(d), m.group(1), m.group(2), int(m.group(3)), "Zurückhaltung"], ensure_ascii=False)); continue
    m = re.search(r"^(\S+) beginnt einen (\S+?)e?n Einsatz gegen (.+) \(Anlass (\d+)\)", x)
    if m: print("##" + json.dumps([sd, str(d), m.group(1), m.group(3), int(m.group(4)), m.group(2)], ensure_ascii=False))
    if "Überfall" in x and "Hamas" in x: print("##" + json.dumps([sd, str(d), "", "Hamas", -1, x[:60]], ensure_ascii=False))
