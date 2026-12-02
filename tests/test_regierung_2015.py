"""Prüffall Stufe 1: Regierungsbildung 2015 ergibt Likud, Kulanu, JH, Shas, UTJ."""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import regierung as R

def test_regierung_2015(n=100):
    t = time.time(); c = Counter()
    for s in range(n):
        r = R.bilden(s); c["+".join(r["combo"]) if r["combo"] else "Neuwahl"] += 1
    top, k = c.most_common(1)[0]
    print(c.most_common(3), "Sekunden", round(time.time() - t, 1))
    assert top == "Likud+Kulanu+JH+Shas+UTJ" and k >= 0.9 * n

if __name__ == "__main__":
    test_regierung_2015(); print("ok")
