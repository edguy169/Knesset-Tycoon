"""Messskript (8. Dezember 2026). Zwischenfälle mit der Hamas je Jahr bis 2019, Stärke, Entscheidung und wer das Verteidigungsressort hält.
Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/hamas_anlaesse.py LAUF"""
import sys, datetime, collections; sys.path.insert(0, ".")
from kern import spiel
seed = int(sys.argv[1]); s = spiel.neues_spiel(seed)
while s.datum < datetime.date(2019, 11, 1): spiel.woche(s)
j = collections.defaultdict(list)
for a in s.anlaesse:
    if a[1] == "Hamas": j[str(a[0])[:4]].append(round(a[2]))
print("##", seed, "Zwischenfälle Hamas je Jahr (Zahl, ab Stärke 20, größte):", {k: (len(v), sum(1 for x in v if x >= 20), max(v)) for k, v in sorted(j.items())})
ent = [str(d)[:10] + " " + x[:95] for d, x in s.chronik if ("Hamas" in x and ("hält sich" in x or "Einsatz gegen" in x or "beginnt" in x)) or "setzt" in x and "durch" in x or "blockiert" in x]
print("   Entscheidungen:", len(ent)); [print("     ", e) for e in ent[:14]]
