"""Stufe 2, erster Schritt: Spiel ab Januar 2015 bis nach der Regierungsbildung, Wahl und Regierung über den Spielstand verbunden.
v338 (Befund 123) jeder Startwert in einem eigenen Prozess, weil mehrere Spiele in einem Prozess ineinander nachwirken. So ergibt ein
Startwert immer dasselbe Spiel, unabhängig davon, welche Spiele vorher liefen."""
import sys, os, time, subprocess, json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EIN = """
import sys, os, json
sys.path.insert(0, %r)
from kern import spiel
s = spiel.neues_spiel(%d)
while s.datum.year == 2015 and s.datum.month < 6: spiel.woche(s)
w = next((x[1] for x in s.chronik if x[1].startswith("Knessetwahl")), "")
print(json.dumps(["+".join(s.regierung["koalition"] or ["keine"]), w]))
"""

def _lauf(sw):
    env = dict(os.environ, PYTHONHASHSEED="0")
    # v338 Test ohne Zufall am Wahltag, er prüft das Startbild selbst. Mit Zufall siehe Befundliste
    env["KT_AUS"] = ",".join(filter(None, [os.environ.get("KT_AUS", ""), "wahltag"]))
    r = subprocess.run([sys.executable, "-c", EIN % (HIER, sw)], capture_output=True, text=True, env=env, cwd=HIER)
    return json.loads(r.stdout.strip().splitlines()[-1])

def test_spiel_2015(n=20):
    t = time.time()
    with ThreadPoolExecutor(max_workers=2) as ex: erg = list(ex.map(_lauf, range(n)))
    c = Counter(k for k, w in erg)
    print(c, "Sekunden", round(time.time() - t, 1))
    for sw, (k, w) in enumerate(erg): print(sw, k, "|", w[:110])
    assert c.most_common(1)[0][0] == "Likud+Kulanu+JH+Shas+UTJ"

if __name__ == "__main__":
    test_spiel_2015(); print("ok")
