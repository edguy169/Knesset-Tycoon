"""Folgeauftrag zu v65, Punkt 1 a und b. Tafel, welche Partei für welches Milieu verhasst ist, nach der Grenze der Pragmatischen
(ein Zielmilieu mit −2) und nach der Vorauswahl der Prinzipientreuen (332, kern/themen.py _verhasst), dazu Union und Likud im Zentrum."""
import sys, os
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W, themen as T, modell as MM
import kern.regierung as RG
s = spiel.neues_spiel(0); A = sys.modules["abgeleitet"]
P = [p for p in A.ZIEL if A.ZIEL[p]]
for m in W.MIL:
    alt = [p for p in P if any(A.REL[m].get(z, 0) <= -2 for z in A.ZIEL[p])]
    neu = [p for p in P if T._verhasst(m, p)]
    print(m, "| −2:", ", ".join(alt) or "keine", "| Prinzipientreue dazu:", ", ".join(p for p in neu if p not in alt) or "keine", "| weg:", ", ".join(p for p in alt if p not in neu) or "keine")
for p in ("Likud", "Awoda", "Hatnua", "Yesh Atid", "Kulanu", "Yisrael Beiteinu", "Shas"):
    print(p, "Zielmilieus", A.ZIEL[p])
m = "Säkulares Zentrum"
print("Zentrum REL", dict(A.REL[m])); print("Zentrum VERHAELTNIS", {z: MM.VERHAELTNIS.get((m, z)) for z in W.MIL})
