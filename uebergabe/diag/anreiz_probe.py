"""Folgeauftrag zu v56, Punkt 2. Neuwahlanreiz je Fraktion (koalition.neuwahlanreiz) und Sitze nach Umfrage gegen jetzige Sitze, an den
Montagen bis zum Datum ARGV[2]. Nur lesen. Aufruf (Stand-Ordner): PYTHONHASHSEED=0 python3 uebergabe/diag/anreiz_probe.py LAUF BIS"""
import os, sys, datetime; sys.path.insert(0, os.getcwd())
from kern import spiel, koalition as KO
s = spiel.neues_spiel(int(sys.argv[1]) + int(os.environ.get("KT_SAAT_VERSATZ") or 0)); bis = datetime.date.fromisoformat(sys.argv[2])
while s.datum < bis:
    spiel.woche(s)
    if s.datum >= datetime.date(2015, 6, 1) and s.datum.day <= 7:
        a = getattr(s, "anreiz", {}) or {}; sz = KO.sitze_f(s)
        u = {}
        for L, n in (s.umfragen[-1][1].items() if s.umfragen else []):
            f = KO.FRAKTION_DER_LISTE.get(L)
            if f: u[f] = u.get(f, 0) + n
        print("##", s.datum, "Koalition", "+".join(s.regierung.get("koalition") or []), "Anreiz", {f: round(v, 1) for f, v in a.items() if abs(v) > 3}, "Umfrage gegen Sitze", {f: f"{u.get(f, 0)}/{sz.get(f, 0)}" for f in ("Likud", "Kulanu", "JH", "Shas", "UTJ", "YB", "ZU", "YA")}, "Zufrieden", {f: round(v) for f, v in (getattr(s, "zufrieden", {}) or {}).items()}, flush=True)
