"""Nachtrag 2 zu v44, Punkt 2, Gegenproben 345. Lager für gesetzte Koalitionen mit einem Feld wie 2020 (Likud, Partei Gantz, Yesh Atid,
Awoda, Meretz, Kulanu, YB, JH-Lager). Aufruf (im Stand-Ordner) gk_probe.py"""
import os, sys
sys.path.insert(0, os.getcwd())
from kern import spiel, waehler as W
s = spiel.neues_spiel(0)
P = W.PARTEIEN
listen = {"Likud": ["Likud"], "Zionistische Union": ["Awoda", "Hatnua"], "Yesh Atid": ["Yesh Atid"], "Kulanu": ["Kulanu"], "Jüdisches Heim": ["Jüdisches Heim"],
          "Yisrael Beiteinu": ["Yisrael Beiteinu"], "Meretz": ["Meretz"], "Shas": ["Shas"], "UTJ": ["UTJ"], "Vereinte Liste": ["Hadash", "Ra'am", "Balad", "Ta'al"]}
sitze = {"Likud": 36, "Zionistische Union": 30, "Yesh Atid": 12, "Kulanu": 6, "Jüdisches Heim": 6, "Yisrael Beiteinu": 7, "Meretz": 4, "Shas": 9, "UTJ": 7, "Vereinte Liste": 15}
faelle = [("2015, Koalition Likud, Kulanu, JH, Shas, UTJ", ["Likud", "Kulanu", "Jüdisches Heim", "Shas", "UTJ"], ["Likud", "Awoda"]),
          ("große Koalition Likud mit Union (wie 2020 mit Gantz), Awoda mit beiden", ["Likud", "Awoda", "Hatnua", "Shas", "UTJ"], ["Likud", "Awoda"]),
          ("große Koalition, aber die Union führte bei der letzten Wahl nicht", ["Likud", "Awoda", "Hatnua", "Shas", "UTJ"], ["Likud", "Yesh Atid"]),
          ("Koalition Likud mit Yesh Atid, Union führte bei der Wahl", ["Likud", "Yesh Atid", "Kulanu"], ["Likud", "Awoda"])]
for name, koal, fw in faelle:
    W.AMT_KOAL[:] = koal; W.FUEHR_WAHL[:] = fw
    W.amt_setzen(dict(sitze), listen)
    print(name, "|", dict(W.AMT_LAGER), "| Führende", W.AMT_FUEHR)
