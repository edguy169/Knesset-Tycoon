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

def test_mitte_und_rand():
    """59 Wer in einem Feld in der Mitte liegt, geht mit keiner Partei vom Rand, außer in Not an der Hürde ohne gemeinsame Fraktion."""
    from kern.vt import block3 as B
    B = LI.B if hasattr(LI, "B") else B; alt = B.V.get("Kulanu"); B.V["Kulanu"] = 10.0
    try:
        for q in ("Jüdisches Heim", "Tkuma", "Otzma"): assert B.rand(["Kulanu", q]) and B.konflikt(["Kulanu", q]), q
        for L in (["Kulanu", "Yisrael Beiteinu"], ["Awoda", "Meretz"], ["Jüdisches Heim", "Tkuma", "Otzma"], ["Hadash", "Ra'am", "Balad", "Ta'al"]): assert not B.rand(L), L
        B.V["Kulanu"] = 3.0; assert B.rand(["Kulanu", "Tkuma"], True) and not B.rand(["Kulanu", "Tkuma"], False)
    finally: B.V["Kulanu"] = alt

if __name__ == "__main__":
    test_mitte_und_rand(); test_listen_2015(); print("ok")
