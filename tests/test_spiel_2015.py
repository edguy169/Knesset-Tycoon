"""Stufe 2, erster Schritt: Spiel ab Januar 2015 bis nach der Regierungsbildung, Wahl und Regierung über den Spielstand verbunden."""
import sys, os, time
from collections import Counter
# v338 Test ohne Zufall am Wahltag, er prüft das Startbild selbst. Mit Zufall siehe Befundliste
os.environ["KT_AUS"] = ",".join(filter(None, [os.environ.get("KT_AUS", ""), "wahltag"]))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import spiel

def test_spiel_2015(n=20):
    t = time.time(); c = Counter()
    for sw in range(n):
        s = spiel.neues_spiel(sw)
        while s.datum.year == 2015 and s.datum.month < 6: spiel.woche(s)
        c["+".join(s.regierung["koalition"] or ["keine"])] += 1
    print(c, s.chronik, "Sekunden", round(time.time() - t, 1))
    assert c.most_common(1)[0][0] == "Likud+Kulanu+JH+Shas+UTJ"

if __name__ == "__main__":
    test_spiel_2015(); print("ok")
