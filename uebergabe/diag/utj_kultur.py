"""FAM 2 (Folgeauftrag zu v36, Entscheidung 4). Woher der Wert von Kultur und Sport (und den anderen kleinen Ressorts) für UTJ und
weitere Parteien kommt, je Gesetz mit Ressort oder Zustimmung, mit Haltung und Gewicht. Aufruf aus dem Hauptordner:
PYTHONHASHSEED=0 KT_AN=kleine_ministerien python3 uebergabe/diag/utj_kultur.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from kern import spiel
s = spiel.neues_spiel(0)
A = sys.modules["abgeleitet"]
for p in ("UTJ", "Likud", "Jüdisches Heim", "Kulanu", "Shas"):
    wr, v = A.wunschressorts(p)
    mx = max(v.values()) or 1
    print(p, "Wunsch", wr, "Werte kleine", {r: round(v[r], 2) for r in A.KLEINE} if hasattr(A, "KLEINE") else "", "Höchstwert", round(mx, 2))
    for r in ("Kultur und Sport", "Wissenschaft und Technologie", "Landwirtschaft", "Energie"):
        teile = []
        for g, e in A.G.items():
            w = 0.0; wo = []
            if e["ressort"] == r: w += A.gewicht_gesetz(p, g); wo.append("Ressort")
            if g in A.ZUSTIMMUNG and A.ZUSTIMMUNG[g] == r: w += A.gewicht_gesetz(p, g); wo.append("Zustimmung")
            if w: teile.append((round(w, 2), g, A.haltung(p, g), "+".join(wo)))
        print("   ", r, round(v[r], 2), sorted(teile, reverse=True))
