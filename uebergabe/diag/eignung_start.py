"""Nachtrag 2 zu v44, Punkt 1 a. Kreis der Wähler je Partei an der Startwahl (Anteil, für den die Partei in Frage kommt) und Eignung der
Chefs nach 147. Aufruf (im Stand-Ordner) eignung_start.py"""
import os, sys, json
sys.path.insert(0, os.getcwd())
import numpy as np
from kern import spiel, waehler as W
s = spiel.neues_spiel(0)
reg = W.M.D["regionen"]
gw = np.array([sum(r["wb"] * r["anteile"][m] for r in reg.values()) * W.M.D["anteile"][m].get(a, 0.0) * W.M.D["beteiligung"][m].get(a, 1.0) for m, a in W.GRUPPEN])
gw = gw / gw.sum(); out = {}
for j, p in enumerate(W.PARTEIEN):
    geht = (W.V["rel"][:, j] >= 0) & W.V["ok_any"][:, j]
    out[p] = round(float((gw * geht).sum()), 3)
print(json.dumps(out, ensure_ascii=False))
