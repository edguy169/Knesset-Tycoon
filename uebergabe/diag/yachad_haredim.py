"""Woraus besteht Yachads Anteil bei den Ultraorthodoxen. Je Wahl Bindung (Gewicht der Paare Milieu und Partei), Stimmen des
Milieus je Partei, Abzug an der Hürde und Ausgangswert für Yachad, Shas, UTJ. Aufruf: PYTHONHASHSEED=0 python3 uebergabe/diag/yachad_haredim.py Startwert"""
import sys, os, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel, waehler as W
s = spiel.neues_spiel(int(sys.argv[1])); nw = 0
def stand(t):
    b = {p: round(float(W.VG[W.PAARE.index(("Ultraorthodoxe", p))]), 2) if ("Ultraorthodoxe", p) in W.PAARE else None for p in ("Yachad", "Shas", "UTJ")}
    wm = getattr(s, "wahl_milieu", {}) or {}; st = {}
    for L, d in wm.items():
        for p in ("Yachad", "Shas", "UTJ"):
            if p in (getattr(s, "listen", None) or {}).get(L, [L]) or L == p: st[p] = (L[:28], round(d.get("Ultraorthodoxe", 0) / 1000))
    print(t, s.datum, "Bindung", b, "| Stimmen der Ultraorthodoxen (Liste, Tausend)", st, "| Abzug", {p: round(W.WIRK.get(p, 0), 2) for p in ("Yachad", "Shas", "UTJ")}, "| Ausgangswert", {p: round(W.PARTEI_ASC.get(p, 0), 2) for p in ("Yachad", "Shas", "UTJ")})
stand("Start")
while s.datum < datetime.date(2022, 6, 1):
    spiel.woche(s)
    wz = sum(1 for x in s.chronik if x[1].startswith("Knessetwahl"))
    if wz > nw: nw = wz; stand("Wahl")
    elif s.datum.month in (6, 12) and s.datum.day <= 7 and s.datum.year in (2015, 2016, 2018): stand("     ")
