"""Prüffall Stufe 1: Listenbildung 2015 (JH mit Tkuma, Vereinte Liste, meist Awoda mit Hatnua)."""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kern import listen as LI

def test_listen_2015(n=300):
    t = time.time(); c = Counter()
    for s in range(n):
        listen, form = LI.bilden(s)
        for L in listen:
            if len(L) > 1: c["+".join(sorted(L))] += 1
    print(c.most_common(6), "Sekunden", round(time.time() - t, 1))
    assert c["Balad+Hadash+Ra'am+Ta'al"] == n and sum(v for k, v in c.items() if "Jüdisches Heim" in k.split("+") and "Tkuma" in k.split("+")) == n   # v338 mit Yachad als eigener Partei
    assert c["Awoda+Hatnua"] >= max((v for k, v in c.items() if "Hatnua" in k and k != "Awoda+Hatnua"), default=0)

if __name__ == "__main__":
    test_listen_2015(); print("ok")
