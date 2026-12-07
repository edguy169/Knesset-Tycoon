"""Folgeauftrag zu v21, Punkt 4 (BE). Gegenproben von AZ am Ergebnis, nicht an der Rangfolge der Wünsche. Wer hält welches Ressort,
wenn die Koalition gebildet wird. Fall 2016, Yisrael Beiteinu tritt in die Regierung von 2015 ein (echt Verteidigung, Finanzen bei
Kahlon). Fall 2021, Koalition ohne Likud und Ultraorthodoxe (echt Finanzen bei Yisrael Beiteinu, Religion bei Yamina).
Aufruf: PYTHONHASHSEED=0 [KT_AN=...] python3 uebergabe/diag/ressort_ergebnis.py"""
import sys, os; sys.path.insert(0, '.')
from kern import spiel
from kern.regierung import _V as V
s = spiel.neues_spiel(0)
def fall(titel, kopf, combo):
    try:
        r = V.standardangebot(kopf, combo)
        halter = r["halter"]
        je = {}
        for res, h in halter.items(): je.setdefault(h, []).append(res)
        print(titel); print("   " + " | ".join(f"{f}: {', '.join(sorted(je.get(f, [])))}" for f in combo))
    except Exception as e: print(titel, "Fehler", repr(e)[:200])
print("Schalter", os.environ.get("KT_AN", "keine"))
fall("2016, Likud mit Kulanu, Jüdischem Heim, Shas, UTJ und Yisrael Beiteinu", "Likud", ["Likud", "Kulanu", "JH", "Shas", "UTJ", "YB"])
fall("2021, Yesh Atid mit Union, Yisrael Beiteinu, Jüdischem Heim und Meretz (ohne Ultraorthodoxe, ohne Kulanu, das es 2021 nicht mehr gab)", "YA", ["YA", "ZU", "YB", "JH", "Meretz"])
